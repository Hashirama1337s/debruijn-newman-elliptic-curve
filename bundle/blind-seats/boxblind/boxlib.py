# boxlib.py -- blind second implementation of the Theorem-T box margin for 11.2.a.a at t = 19/50
# (ec-dbn-boxblind seat). Spec: TAIL-LEMMA-EC.md sections 1, 3, 4. Own formulation of every bound:
#  * AFE weight constants K_c: rigorous cell quadrature of the exact integrand
#      (1/2pi) int |gamma(s+c+iu)/gamma(s)| |G(c+iu)| / |c+iu| du
#    with arb loggamma at cell centres + mean-value (digamma-ball) gradient over (sigma, T, u),
#    analytic Gaussian/asinh integration of the |G|/|w| factor, and my own derived tail bounds
#    (no Stirling E1-E6 / J_c as in the spec).
#  * rho, alpha, beta: arb loggamma / digamma (no Stirling expansion), with monotonicity proved by
#    gradient balls.
#  * sum_{n>N} |lambda_n| n^{-6/5} tails: B(6/5) Euler-product upper bound (own wheel-210 prime-tail bound)
#    minus a rigorous lower bound of the exact partial sum.
# All quantities are arb balls (python-flint); every bound uses upper()/lower() endpoints.
import math, json
import numpy as np
from flint import arb, acb, ctx, fmpq

ctx.prec = 128
DIR = "<SEATS>/ec-dbn-boxblind/"
AN = np.load(DIR + "an_eta.npy")           # AN[n] = a_n (n <= 2e6), checked = PARI ellan
NMAX = len(AN) - 1
CUM = np.cumsum(np.abs(AN))                # CUM[n] = sum_{m<=n} |a_m|

PI = arb.pi()
t = arb(fmpq(19, 50))
W = 1 / (4 * PI * t).sqrt()
a0 = arb(fmpq(25, 38))                     # 1/(4t)
q = arb(11).sqrt() / (2 * PI)
logq = q.log()
A = arb(3); A2 = A * A
N1 = 768
EPS = fmpq(1, 5)
SIG_R = fmpq(6, 5)                         # Rankin exponent 1 + eps


def iv(lo, hi):
    lo = arb(lo); hi = arb(hi)
    return arb((lo + hi) / 2, (hi - lo) / 2)


def up(x):
    return x.upper()


def lo(x):
    return x.lower()


def fl(x):
    return float(x.mid())


# ---------------------------------------------------------------- blocks of n
def make_blocks(nend, nsing=768, R=256):
    """singletons 1..nsing, then [n1, floor(n1(1+1/R))]; returns list of (nlo, nhi, Asum)"""
    out = []
    n = 1
    while n <= min(nsing, nend):
        out.append((n, n, int(abs(AN[n]))))
        n += 1
    while n <= nend:
        n2 = min(nend, max(n, (n * (R + 1)) // R))
        out.append((n, n2, int(CUM[n2] - CUM[n - 1])))
        n = n2 + 1
    return out


# ---------------------------------------------------------------- B(6/5) and tails
def primes_upto(N):
    s = np.ones(N + 1, dtype=bool); s[:2] = False
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]:
            s[i * i :: i] = False
    return np.nonzero(s)[0]


def B_upper(sigma=SIG_R, P=NMAX):
    """upper bound of B(sigma) = sum |lambda_n| n^{-sigma} = prod_p e_p (Hecke multiplicativity, Deligne)."""
    sg = arb(sigma)
    logB = arb(0)
    for p in primes_upto(P):
        p = int(p)
        u = arb(p) ** (-sg)
        if p == 11:
            ep = 1 / (1 - u / arb(11).sqrt())
        else:
            J = 40 if p < 1000 else 2
            lp = arb(int(AN[p])) / arb(p).sqrt()
            lam_prev, lam = arb(1), lp
            ep = 1 + abs(lp) * u
            uj = u
            for j in range(2, J + 1):
                lam_prev, lam = lam, lp * lam - lam_prev
                uj = uj * u
                ep += abs(lam) * uj
            uJ1 = uj * u
            ep += uJ1 * ((J + 2) - (J + 1) * u) / (1 - u) ** 2
        logB += up(ep.log())
    # primes > P: e_p <= (1-u)^-2, log e_p <= 2u/(1-u) <= 2u/(1-P^-sigma)
    Pa = arb(P)
    sum_u = 48 * (Pa ** (-sg) + Pa ** (1 - sg) / (210 * (sg - 1)))   # wheel-210 bound, 48 classes
    logB += 2 * sum_u / (1 - Pa ** (-sg))
    return up(up(logB).exp())


def partial_lower(N, sigma=SIG_R, nsing=20000, R=4096):
    """rigorous lower bound of sum_{n<=N} |lambda_n| n^{-sigma}"""
    sg = arb(sigma) + fmpq(1, 2)
    s = arb(0)
    for (a, b, As) in make_blocks(N, nsing, R):
        if As:
            s += As * (arb(b) ** (-sg))
    return lo(s)


# ---------------------------------------------------------------- AFE weight constants
_I2cache = {}


def I2(c, ua, ub):
    """upper bound of int_ua^ub e^{(c^2-u^2)/A^2} / sqrt(c^2+u^2) du on a cell not containing 0 inside"""
    key = (str(c), str(ua), str(ub))
    if key in _I2cache:
        return _I2cache[key]
    c = arb(c); ua = arb(ua); ub = arb(ub)
    if float(ub.mid()) <= 0:
        ua, ub = -ub, -ua
    ac = abs(c)
    e1 = ((c * c - ua * ua) / A2).exp() * ((ub / ac).asinh() - (ua / ac).asinh())
    e2 = (c * c / A2).exp() / (c * c + ua * ua).sqrt() * (A * PI.sqrt() / 2) * ((ua / A).erfc() - (ub / A).erfc())
    r = up(e1) if fl(up(e1)) < fl(up(e2)) else up(e2)
    _I2cache[key] = r
    return r


def K_upper(c, s_lo, s_hi, Tlo, Thi, du=fmpq(1, 4), U=24):
    """upper bound, uniform over sigma in [s_lo,s_hi], T in [Tlo,Thi], of
       K_c(s) = (1/2pi) int_R |gamma(s+c+iu)/gamma(s)| |G(c+iu)| du/|c+iu|,  G(w)=exp(w^2/A^2 - i pi w/2)."""
    c = fmpq(c) if not isinstance(c, fmpq) else c
    ca = arb(c)
    sm = (arb(s_lo) + arb(s_hi)) / 2; rs = (arb(s_hi) - arb(s_lo)) / 2
    Tm = (arb(Tlo) + arb(Thi)) / 2; rT = (arb(Thi) - arb(Tlo)) / 2
    sb = iv(s_lo, s_hi); Tb = iv(Tlo, Thi)
    x0m = sm + fmpq(1, 2)
    lg0 = acb(x0m, Tm).lgamma().real
    psi0 = acb(sb + fmpq(1, 2), Tb).digamma()
    nU = int(U / du)
    total = arb(0)
    h1_first = h1_last = None
    for j in range(-nU, nU):
        ua = arb(du * j); ub = arb(du * (j + 1))
        um = (ua + ub) / 2; ru = arb(du) / 2
        lg1 = acb(x0m + ca, Tm + um).lgamma().real
        h1c = lg1 - lg0 + PI * um / 2
        psi1 = acb(sb + fmpq(1, 2) + ca, Tb + iv(du * j, du * (j + 1))).digamma()
        dsig = psi1.real - psi0.real
        dT = -psi1.imag + psi0.imag
        du_ = PI / 2 - psi1.imag
        h1 = h1c + dsig * arb(0, rs) + dT * arb(0, rT) + du_ * arb(0, ru)
        h1s = up(h1)
        if j == -nU:
            h1_first = h1s
        if j == nU - 1:
            h1_last = h1s
        total += h1s.exp() * I2(c, du * j, du * (j + 1))
    Ua = arb(U)
    h2U = (ca * ca - Ua * Ua) / A2 - (ca * ca + Ua * Ua).log() / 2
    x1max = arb(s_hi) + fmpq(1, 2) + ca
    Tl = arb(Tlo)
    den_r = 2 * Ua / A2 - x1max / Tl
    den_l = 2 * Ua / A2 - 2 / Tl
    assert fl(den_r) > 0 and fl(den_l) > 0
    tail_r = (h1_last + h2U).exp() / den_r
    tail_l = (h1_first + h2U).exp() * (1 / den_l + (1 - (Tl * Tl / 4 - Ua * Ua) / A2).exp() * 2 * A2 / Tl)
    K = q ** ca / (2 * PI) * (total + tail_r + tail_l)
    return up(K)


# ---------------------------------------------------------------- sigma cells, c set
CELLW = fmpq(1, 20)
NCELL = 28
CELLS = [(fmpq(-1, 5) + k * CELLW, fmpq(-1, 5) + (k + 1) * CELLW) for k in range(NCELL)]
assert CELLS[0][0] == fmpq(-1, 5) and CELLS[-1][1] == fmpq(6, 5)
CSET = [fmpq(v) for v in ["-2", "-8/5", "-13/10", "-1", "-4/5", "-13/20", "-1/2", "-2/5", "-3/10", "-11/50",
                         "-3/20", "-1/10", "1/10", "3/20", "11/50", "3/10", "2/5", "1/2", "13/20", "4/5", "1",
                         "13/10", "8/5", "2", "5/2", "3", "4", "5", "13/2", "8", "10", "13", "16", "20"]]


def mirror(k):
    return NCELL - 1 - k


def valid(c, k):
    return CELLS[k][0] + fmpq(1, 2) + c >= fmpq(1, 50)


def K_table(Tlo, Thi, cells=None, cset=None, du=fmpq(1, 4), U=24):
    cells = cells or CELLS; cset = cset or CSET
    KT = {}
    for k, (s0, s1) in enumerate(cells):
        for c in cset:
            if s0 + fmpq(1, 2) + c >= fmpq(1, 50):
                KT[(k, c)] = K_upper(c, s0, s1, Tlo, Thi, du, U)
    return KT


# ---------------------------------------------------------------- weights per (cell, block)
_LK = {}
def _logK(KT, k, c):
    key = (id(KT), k, c)
    if key not in _LK:
        _LK[key] = math.log(fl(KT[(k, c)]))
    return _LK[key]


def choose_c(KT, k, cset, llo, lhi, kind):
    """float choice of c (any valid c gives a rigorous bound); kind 'V' (|V| or |V*|) or 'M' (|V*-1|)."""
    best = None
    for c in cset:
        if (k, c) not in KT:
            continue
        lK = _logK(KT, k, c)
        cf = float(c)
        if cf > 0:
            e = lK - cf * llo
            val = (1.0 + math.exp(min(e, 700))) if kind == "M" else math.exp(min(e, 700))
        else:
            e = lK - cf * lhi
            val = math.exp(min(e, 700)) if kind == "M" else 1.0 + math.exp(min(e, 700))
        if best is None or val < best[0]:
            best = (val, c)
    return best[1]


def weight(KT, k, c, Llo, Lhi, kind):
    Kc = KT[(k, c)]
    ca = arb(c)
    if c > 0:
        v = Kc * (-ca * Llo).exp()
        return up(1 + v) if kind == "M" else up(v)
    else:
        v = Kc * (-ca * Lhi).exp()
        return up(v) if kind == "M" else up(1 + v)


def weight_tables(KT, blocksB, blocksM, cset=None):
    """WB[k][i]: sup |V_{s}(n)| for sigma in cell k, n in block i (primary);
       WA[k][i]: sup |V*_{1-s}(n)| for sigma_v in cell k (dual sigma' in mirror cell);
       WM[k][i]: sup |V*-1| likewise (n <= N1 singletons)."""
    cset = cset or CSET
    _LK.clear()
    WB, WA, WM = [], [], []
    for k in range(NCELL):
        km = mirror(k)
        rowB, rowA, rowM = [], [], []
        for (a, b, As) in blocksB:
            Llo = arb(a).log(); Lhi = arb(b).log()
            ll, lh = math.log(a), math.log(b)
            cB = choose_c(KT, k, cset, ll, lh, "V")
            rowB.append(weight(KT, k, cB, Llo, Lhi, "V"))
            cA = choose_c(KT, km, cset, ll, lh, "V")
            rowA.append(weight(KT, km, cA, Llo, Lhi, "V"))
        for (a, b, As) in blocksM:
            Llo = arb(a).log(); Lhi = arb(b).log()
            ll, lh = math.log(a), math.log(b)
            cM = choose_c(KT, km, cset, ll, lh, "M")
            rowM.append(weight(KT, km, cM, Llo, Lhi, "M"))
        WB.append(rowB); WA.append(rowA); WM.append(rowM)
    return WB, WA, WM


# ---------------------------------------------------------------- Gaussian integrals
def F(a, b):
    return W * (PI / a).sqrt() * (b * b / (4 * a)).exp()


def gint(a, sa, b, v1, v2):
    """upper bound of W int_{v1}^{v2} e^{-a v^2 + b v} dv; v1 may be None (-inf), v2 None (+inf); b exact point."""
    p = b / (2 * a)
    if v1 is None:
        z2 = sa * (v2 - p)
        d = (-z2).erfc()
    elif v2 is None:
        z1 = sa * (v1 - p)
        d = z1.erfc()
    else:
        z1 = sa * (v1 - p); z2 = sa * (v2 - p)
        if fl(z1) > 0:
            d = z1.erfc() - z2.erfc()
        elif fl(z2) < 0:
            d = (-z2).erfc() - (-z1).erfc()
        else:
            d = z2.erf() - z1.erf()
    return up(F(a, b) / 2 * d)


def gsup(a, sa, blo, bhi, v1, v2):
    """sup over b in [blo,bhi] of W int_{v1}^{v2} e^{-av^2+bv} dv (split at v = 0)."""
    s = arb(0)
    if fl(v1) < 0:
        s += gint(a, sa, blo, v1, v2 if fl(v2) < 0 else arb(0))
    if fl(v2) > 0:
        s += gint(a, sa, bhi, v1 if fl(v1) > 0 else arb(0), v2)
    return up(s)


# ---------------------------------------------------------------- Lemma M (mollifier)
class Mollifier:
    def __init__(self, primes=(2, 3, 5), N1=N1):
        lam = {n: arb(int(AN[n])) / arb(n).sqrt() for n in range(1, N1 + 1)}
        self.d = {n: lam[n] * (t * arb(n).log() ** 2 / 4).exp() for n in range(1, N1 + 1)}
        d = self.d
        # m = prod_p (1 + m_p p^-s + m_{p^2} p^-2s), deformed: m_p = -d_p, m_{p^2} = d_p^2 - d_{p^2}
        self.local = []
        m = {1: arb(1)}
        for p in primes:
            mp = -d[p]; mp2 = d[p] ** 2 - d[p * p]
            self.local.append((p, mp, mp2))
            new = {}
            for k, v in m.items():
                for (e, coef) in ((1, arb(1)), (p, mp), (p * p, mp2)):
                    new[k * e] = new.get(k * e, arb(0)) + v * coef
            m = new
        self.m = m
        cj = {}
        for k, mk in m.items():
            for n in range(1, N1 + 1):
                cj[k * n] = cj.get(k * n, arb(0)) + mk * d[n]
        self.c1 = cj[1]
        self.cj = [(j, abs(v).upper(), arb(j).log()) for j, v in sorted(cj.items()) if j >= 2]

    def LB(self, sig):
        """(1 - S)/sum|m_k|k^-sig at real sig (exact point); lower bound of |D(s'')| for Re s'' >= sig"""
        S = arb(0)
        for (j, cu, lj) in self.cj:
            S += cu * (-sig * lj).exp()
        den = arb(1)
        for (p, mp, mp2) in self.local:
            pa = arb(p)
            den *= 1 + abs(mp) * pa ** (-sig) + abs(mp2) * pa ** (-2 * sig)
        num = 1 - up(S)
        assert fl(num) > 0, "Lemma M: S >= 1"
        return lo(num / up(den)), up(S)

    def D(self, s):
        """exact D(s'') = sum_{n<=N1} d_n n^{-s''} (acb), for controls"""
        return sum((self.d[n] * (-s * arb(n).log()).exp() for n in range(1, N1 + 1)), acb(0))
