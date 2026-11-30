"""tail_ec.py -- TAIL-LEMMA-EC.md in rigorous ball arithmetic (python-flint 0.9 / Arb). ECDBN proof seat, 2026-11-29.
NOT SEALED, NOT REFEREED. Every formula cites the step of TAIL-LEMMA-EC.md it implements.

Object: f = 11.2.a.a = eta(z)^2 eta(11z)^2 (k = 2, N = 11), lambda_n = a_n/sqrt(n), mu = 1/2, q = sqrt(11)/(2 pi),
gamma(s) = q^s Gamma(s + 1/2), xi(s) = gamma(s) L(s) = xi(1 - s).  z-scale: H_0(z) = xi((1+iz)/2) (positive constant
irrelevant).  H_t(x+iy) = int w(v) xi(s0 + v/2) dv,  s0 = (1-y)/2 + iT,  T = x/2,  w(v) = (4 pi t)^{-1/2} e^{-v^2/(4t)}.

box_margin(T_lo, T_hi, y_lo, y_hi, cfg) returns an Arb ball whose LOWER end bounds the normalised margin of Theorem T:
    MARGIN = e^{t Re(alpha^2)} LB_M - ERR_M - E_A(n > N1) - MID_A - rho MID_B - rho E_B           (all / |gamma(S0)|)
MARGIN > 0 on the box  =>  H_t(x + iy) != 0 for all x/2 in [T_lo, T_hi], y in [y_lo, y_hi].
  cfg.glue = False : variant D1 (Lemma M on v <= v_A; middle strip by Lemma A, all n in MID_A).
  cfg.glue = True  : variant D2 (Lemma MA: the mollified polynomial is continued through the middle strip by the AFE).
  cfg.mid = 'conv' : middle strip by the Palojarvi-Zhao convexity bound (template Step 8) instead of Lemma A.
  cfg.N1 = 1, cfg.P = (), cfg.mid = 'conv', cfg.glue = False reproduces the ported template (probe/tail_gen.py).

Rigour: every quantity is an Arb ball (outward rounded, ctx.prec = 128). Monotone functions of wide balls (erf, erfc,
Gamma) are evaluated at exact endpoints. Floats only steer choices (cut-offs, X, c, block edges); every choice is valid.
"""
import math, os, hashlib
import numpy as np
from flint import arb, ctx

ctx.prec = 128
HERE = os.path.dirname(os.path.abspath(__file__))
PROBE = os.path.normpath(os.path.join(HERE, "..", "probe"))

PI = arb.pi()
HALF = arb(1) / 2
MU = HALF                                   # (k - 1)/2 with k = 2
NLEV = 11
Q = arb(NLEV).sqrt() / (2 * PI)
LOGQ = Q.log()


def ival(lo, hi):
    """Arb ball containing the real interval [lo, hi] (lo, hi floats, ints or arbs)."""
    return arb(lo).union(arb(hi))


def sym(r):
    """Arb ball containing [-r, r] for an exact arb r >= 0."""
    return r.union(-r)


# ----------------------------------------------------------------------------------------------- form data (Step 0)
def _load_an():
    a = np.load(os.path.join(PROBE, "an_11a_eta.npy"))
    h = hashlib.sha256(a.tobytes()).hexdigest()
    if not h.startswith("95c49f10"):
        raise RuntimeError("an_11a_eta.npy content hash mismatch: " + h)
    if [int(v) for v in a[1:13]] != [1, -2, -1, 2, 1, 2, -2, 0, -2, -2, 1, -2] or int(a[11]) != 1:
        raise RuntimeError("an_11a_eta.npy: first coefficients wrong")
    return a


A_N = _load_an()                            # exact a_n, n <= 2e6 (eta expansion; AGREES with PARI ellan, ap_big.py)
NDATA = len(A_N) - 1
ABS_PREFIX = np.concatenate(([0], np.cumsum(np.abs(A_N[1:]).astype(np.int64))))   # sum_{m <= n} |a_m|, exact


def asum(n1, n2):
    """exact sum_{n1 <= n <= n2} |a_n| as an Arb integer."""
    return arb(int(ABS_PREFIX[n2] - ABS_PREFIX[n1 - 1]))


def lam(n):
    return arb(int(A_N[n])) / arb(n).sqrt()


def _primes(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    for p in range(2, int(n ** 0.5) + 1):
        if s[p]:
            s[p * p::p] = False
    return np.nonzero(s)[0]


PRIMES = _primes(NDATA)

# ------------------------------------------------------------------------------- Step 9: B(sigma) = sum |lambda_n| n^-sigma
_BC = {}


def B_upper(sigma):
    """Exact-arb upper bound of B(sigma) (Step 9). sigma: float > 1; callers round DOWN (B is decreasing).
    Local factors: p = 11: sum_j 11^{-j/2} u^j = 1/(1 - u/sqrt11) (a_11 = 1);  p != 11, p <= 2e6: exact Hecke values
    |lambda(p^j)| for j <= J (J = 40 if p < 1000, else 2) plus the Deligne tail sum_{j>J} (j+1) u^j;  p > 2e6:
    (1-u)^{-2}, and sum_{p > P} -log(1 - p^-s) <= (P-1)^{1-s} / (2 (s-1) (1 - P^-s))."""
    key = float(sigma)
    if key in _BC:
        return _BC[key]
    sg = arb(key)
    lsum = arb(0)
    s11 = arb(11).sqrt()
    for p in PRIMES:
        p = int(p)
        u = (-sg * arb(p).log()).exp()
        if p == 11:
            e = 1 / (1 - u / s11)
        else:
            lp = arb(int(A_N[p])) / arb(p).sqrt()
            J = 40 if p < 1000 else 2
            prev, cur = arb(1), lp
            e = arb(1)
            upw = arb(1)
            for _ in range(J):
                upw = upw * u
                e += abs(cur) * upw
                prev, cur = cur, lp * cur - prev
            e += upw * u * ((J + 2) - (J + 1) * u) / (1 - u) ** 2
        lsum += e.log()
    P = arb(NDATA)
    tail = (P - 1) ** (1 - sg) / (2 * (sg - 1)) / (1 - P ** (-sg))
    v = (lsum + 2 * tail).exp().upper()
    _BC[key] = v
    return v


_PC = {}


def partial(sigma, N):
    """sum_{n <= N} |lambda_n| n^{-sigma} (Arb ball), sigma a float."""
    key = (float(sigma), N)
    if key not in _PC:
        sg = arb(float(sigma))
        s = arb(0)
        for n in range(1, N + 1):
            an = int(A_N[n])
            if an:
                s += arb(abs(an)) * (-(sg + HALF) * arb(n).log()).exp()
        _PC[key] = s
    return _PC[key]


# --------------------------------------------------------------------------- Step 3: Stirling (DLMF 5.11.1, 5.11.2, 5.11(ii))
def zinfo(x, T):
    """z = x + iT, T > 0, x real (balls): |z|^2, log|z|, arg z = pi/2 - atan(x/T), sec(arg z / 2)."""
    m2 = x * x + T * T
    lz = m2.log() / 2
    ar = PI / 2 - (x / T).atan()
    sec = 1 / (ar / 2).cos()
    return m2, lz, ar, sec


def psi_re_im(x, T):
    """Re, Im of psi(x + iT): psi(z) = log z - 1/(2z) + R, |R| <= sec^3(ph z/2)/(12 |z|^2) (DLMF 5.11(ii), n = 1)."""
    m2, lz, ar, sec = zinfo(x, T)
    R = sym((sec ** 3 / (12 * m2)).upper())
    return lz - x / (2 * m2) + R, ar + T / (2 * m2) + R


def log_rho(y, T):
    """log rho, rho = |gamma(s0)|/|gamma(S0)| = q^{-y} |Gamma(x1 + iT)| / |Gamma(x2 + iT)|, x1 = (1-y)/2 + mu,
    x2 = (1+y)/2 + mu; log|Gamma(z)| = (x - 1/2) log|z| - T arg z - x + log(2 pi)/2 + E, |E| <= sec^2(ph z/2)/(12|z|)
    (DLMF 5.11.1 + 5.11(ii)). Written without the large T pi/2 terms:  T (arg z2 - arg z1) = T atan(-y T/(T^2 + x1 x2))."""
    x1 = (1 - y) / 2 + MU
    x2 = (1 + y) / 2 + MU
    m21, lz1, ar1, sec1 = zinfo(x1, T)
    m22, lz2, ar2, sec2 = zinfo(x2, T)
    E = (sec1 ** 2 / (12 * m21.sqrt()) + sec2 ** 2 / (12 * m22.sqrt())).upper()
    return (-y * LOGQ + (m21 / m22).log() / 4 - y * (lz1 + lz2) / 2 + T * (-y * T / (T * T + x1 * x2)).atan() + y
            + sym(E))


def log_gamma_ratio_R(sig, T):
    """log R(sigma, T), R = |gamma(1-s)/gamma(s)| = q^{1-2 sigma} |Gamma(3/2 - sigma + iT)| / |Gamma(1/2 + sigma + iT)|."""
    xa = arb(3) / 2 - sig
    xb = HALF + sig
    ma, la, ara, seca = zinfo(xa, T)
    mb, lb, arb_, secb = zinfo(xb, T)
    E = (seca ** 2 / (12 * ma.sqrt()) + secb ** 2 / (12 * mb.sqrt())).upper()
    # (xa - 1/2) la - (xb - 1/2) lb - T (ara - arb) - (xa - xb);  ara - arb = atan(xb/T) - atan(xa/T)
    return ((1 - 2 * sig) * LOGQ + (xa - HALF) * la - (xb - HALF) * lb + T * ((xa - xb) * T / (T * T + xa * xb)).atan()
            - (xa - xb) + sym(E))


# ---------------------------------------------------------------------------------------------- Step 4: Gaussian facts
def Fm(a, b, t):
    """(G2): (4 pi t)^{-1/2} int_R e^{-a v^2 + b v} dv."""
    return (PI / a).sqrt() * (b * b / (4 * a)).exp() / (4 * PI * t).sqrt()


def ltan(a, b, u, t):
    """(G3): (4 pi t)^{-1/2} int_{-inf}^{u} e^{-a v^2 + b v} dv <= e^{-a u^2 + b u}/((b - 2 a u) sqrt(4 pi t)) if b > 2au."""
    d = b - 2 * a * u
    if not d > 0:
        return None
    return (-a * u * u + b * u).exp() / (d * (4 * PI * t).sqrt())


def rtan(a, b, u, t):
    """(G3): (4 pi t)^{-1/2} int_{u}^{inf} e^{-a v^2 + b v} dv <= e^{-a u^2 + b u}/((2 a u - b) sqrt(4 pi t)) if 2au > b."""
    d = 2 * a * u - b
    if not d > 0:
        return None
    return (-a * u * u + b * u).exp() / (d * (4 * PI * t).sqrt())


def gint(a, b, v1, v2, t):
    """(G4): exact-arb upper bound of (4 pi t)^{-1/2} int_{v1}^{v2} e^{-a v^2 + b v} dv
    = (4 pi t)^{-1/2} sqrt(pi/a) e^{b^2/4a} (erf(sqrt a (v2 - p)) - erf(sqrt a (v1 - p)))/2, p = b/(2a).
    erf, erfc are monotone, so they are evaluated at the exact endpoints of the argument balls."""
    sa = a.sqrt()
    p = b / (2 * a)
    pref = (PI / a).sqrt() * (b * b / (4 * a)).exp() / (4 * PI * t).sqrt() / 2
    x1 = sa * (v1 - p)
    x2 = sa * (v2 - p)
    x1l, x2u = x1.lower(), x2.upper()
    if x1l >= 0:
        val = x1l.erfc() - x2u.erfc()
    elif x2u <= 0:
        val = (-x2u).erfc() - (-x1l).erfc()
    else:
        val = x2u.erf() - x1l.erf()
    r = (pref * val).upper()
    return r if r > 0 else arb(0)


# ------------------------------------------------------------------------------------- Lemma M: the Euler mollifier
class Mollifier:
    """Lemma M. d_n = lambda_n e^{t (log n)^2 / 4} (n <= N1); m = prod_{p in P} (1 + m_p X_p + m_{p^2} X_p^2), X_p = p^{-s};
    c = (d 1_{n <= N1}) * m.  For every s'' with Re s'' >= sig:
        |sum_{n <= N1} d_n n^{-s''}| >= (1 - sum_{j >= 2} |c_j| j^{-sig}) / sum_k |m_k| k^{-sig}      (if the numerator > 0).
    kind 'plain'   : m_p = -lambda_p, m_{p^2} = 1   (inverse Euler factor of L at p, p != 11);
    kind 'deformed': m_p = -d_p, m_{p^2} = d_p^2 - d_{p^2}  (Polymath15-style: kills c_p and c_{p^2});
    kind 'wrong2'  : 'plain' with lambda_2 replaced by +sqrt2 (BAR-E1 P6 null; still a valid, weaker bound)."""

    def __init__(self, t, N1, P=(), kind="plain"):
        self.N1, self.P, self.kind = N1, tuple(P), kind
        d = {}
        for n in range(1, N1 + 1):
            an = int(A_N[n])
            if an:
                ln = arb(n).log()
                d[n] = lam(n) * (t * ln * ln / 4).exp()
        self.local = []                      # per p: (p, [|m_1|, |m_p|, |m_{p^2}|]) as exact uppers
        m = {1: arb(1)}
        for p in self.P:
            if p == 11:
                raise ValueError("p = 11 not supported in the mollifier")
            lp = lam(p)
            if kind == "plain":
                mp, mp2 = -lp, arb(1)
            elif kind == "wrong2":
                mp, mp2 = (-arb(2).sqrt() if p == 2 else -lp), arb(1)
            elif kind == "deformed":
                lnp = arb(p).log()
                dp = lp * (t * lnp * lnp / 4).exp()
                dp2 = (arb(int(A_N[p * p])) / arb(p)) * (t * 4 * lnp * lnp / 4).exp()
                mp, mp2 = -dp, dp * dp - dp2
            else:
                raise ValueError(kind)
            self.local.append((p, [arb(1), abs(mp).upper(), abs(mp2).upper()]))
            new = {}
            for k, v in m.items():
                for e, cf in ((0, arb(1)), (1, mp), (2, mp2)):
                    kk = k * p ** e
                    new[kk] = new.get(kk, arb(0)) + v * cf
            m = new
        self.m = m
        c = {}
        for k, mk in m.items():
            for n, dn in d.items():
                j = k * n
                c[j] = c.get(j, arb(0)) + mk * dn
        self.c1 = c[1]
        self.cabs = sorted((j, abs(v).upper(), arb(j).log()) for j, v in c.items() if j >= 2)
        self.Jmax = max(c)

    def lower_bound(self, sig):
        """sig: exact arb, a lower bound of Re s''. Returns an exact-arb lower bound of |D(s'')|, or None."""
        S = arb(0)
        for j, cj, lj in self.cabs:
            S += cj * (-sig * lj).exp()
        num = (self.c1 - S).lower()
        if not num > 0:
            return None
        den = arb(1)
        for p, ms in self.local:
            lp = arb(p).log()
            den *= ms[0] + ms[1] * (-sig * lp).exp() + ms[2] * (-2 * sig * lp).exp()
        return (num / den.upper()).lower()


# ------------------------------------------------------------------------------- Lemma A: smoothed AFE, weight bounds
CSET = [-1.5, -1.25, -1.0, -0.8, -0.65, -0.5, -0.4, -0.3, -0.25, -0.2, -0.15, -0.1,
        0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.65, 0.8, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0, 6.0, 8.0, 10.0, 12.0, 16.0]


def J_upper(c, A, Tmin):
    """J_c = (1/pi) int_0^inf e^{-(1/A^2 - eta) u^2 + delta u} / sqrt(c^2 + u^2) du (upper Riemann sum on interval cells
    + analytic tail), eta = (|c| + 1.7)/Tmin^2, delta = (|c| + 1.7)/Tmin  (Lemma A, Step A3)."""
    ca = arb(abs(c))
    eta = (ca + arb(17) / 10) / arb(Tmin) ** 2
    dl = (ca + arb(17) / 10) / arb(Tmin)
    astar = 1 / arb(A) ** 2 - eta
    U = 12.0 * A
    tot = arb(0)
    u = 0.0
    h0 = min(abs(c) / 40.0, 0.01)
    c2 = arb(c) ** 2
    while u < U:
        h = min(h0 + 0.004 * u, 0.02)
        u2 = min(u + h, U)
        uu = ival(u, u2)
        f = (-astar * uu * uu + dl * uu).exp() / (c2 + uu * uu).sqrt()
        tot += f.upper() * (arb(u2) - arb(u))
        u = u2
    Ua = arb(U)
    tail = (-astar * Ua * Ua + dl * Ua).exp() / ((2 * astar * Ua - dl) * Ua)
    return ((tot + tail) / PI).upper()


class AFE:
    """Lemma A. Weight G(w) = exp(w^2/A^2 - i pi w/2) (entire, G(0) = 1). For s = sigma + iT, T >= Tmin, and real c with
    x1 = sigma + 1/2 + c > 0:  |V_s(y)| <= [c < 0] + K_c(sigma, T) y^{-c},  where
    K_c <= (qT)^c exp(E_I + c^2/A^2) J_c + K_c^II   (Steps A2-A4).  The dual weight V*_{1-s} (built with G(-w)) obeys the
    same bound with sigma -> 1 - sigma."""

    def __init__(self, A=2.0, Tmin=2000.0, cset=CSET, x1min=0.02):
        self.A, self.Tmin, self.x1min = A, Tmin, x1min
        self.A2 = arb(A) ** 2
        self.cset = list(cset)
        self.J = {c: J_upper(c, A, Tmin) for c in self.cset}

    def K(self, c, sig, T):
        """exact-arb upper bound of K_c over sigma in the ball sig and T in the ball T (T >= Tmin); None if x1 <= x1min."""
        cc = arb(c)
        x0 = sig + HALF
        x1 = x0 + cc
        if not x1.lower() >= self.x1min:
            return None
        if not T.lower() >= self.Tmin:
            raise ValueError("Lemma A used below Tmin")
        if not abs(sig).upper() <= arb(6) / 5 + arb(1) / 10 ** 9:
            raise ValueError("Lemma A: J_c was built for |sigma| <= 6/5 (|sigma + c| <= |c| + 1.7)")
        sc = abs(sig + cc).upper()
        t1, t2 = (2 * x1 * x1).upper(), (x0 * x0 / 2).upper()
        mx = t1 if t1 >= t2 else t2
        EI = arb(max(c, 0.0)) * x0 * x0 / (2 * T * T) + sc * mx / (T * T) + x0 ** 3 / (3 * T * T) + 1 / (2 * T)
        KI = (Q * T) ** cc * (EI + cc * cc / self.A2).exp() * self.J[c]
        g1, g2 = x1.lower().gamma().upper(), x1.upper().gamma().upper()      # Gamma log-convex: sup at the ends
        Gm = g1 if g1 >= g2 else g2
        E0 = x0 ** 3 / (3 * T * T) + 1 / (6 * T) + abs(sig) * x0 * x0 / (2 * T * T)
        logKII = (cc * LOGQ + Gm.log() + cc * cc / self.A2 + PI * T / 2 + E0 - sig * T.log() - 3 * (2 * PI).log() / 2
                  + (4 / T).log() - T * T / (4 * self.A2) + PI * T / 4 - (T / self.A2 - PI / 2).log())
        return (KI + logKII.exp()).upper()

    def Ktable(self, sig, T):
        out = {}
        for c in self.cset:
            k = self.K(c, sig, T)
            if k is not None:
                out[c] = k
        return out

    @staticmethod
    def weight(Kt, ylo, yhi, mode="V"):
        """sup over y in [ylo, yhi] of the bound on |V| (mode 'V') or on |V - 1| (mode 'Vm1'), minimised over c in Kt.
        ylo, yhi: exact arbs > 0. The c is chosen in floats; the returned value is a rigorous exact-arb upper bound."""
        best_c, best_f = None, math.inf
        lyl, lyh = float(ylo.log().mid()), float(yhi.log().mid())
        for c, k in Kt.items():
            kf = float(k.mid())
            if kf <= 0 or not math.isfinite(kf):
                continue
            ly = lyl if c > 0 else lyh
            val = kf * math.exp(-c * ly) if -c * ly < 700 else math.inf
            if mode == "V":
                f = val + (1.0 if c < 0 else 0.0)
            else:
                f = val if c < 0 else val + 1.0
            if f < best_f:
                best_f, best_c = f, c
        if best_c is None:
            return arb(1) * 10 ** 300
        c = best_c
        yy = ylo if c > 0 else yhi
        v = Kt[c] * (-arb(c) * yy.log()).exp()
        if mode == "V":
            v = v + (1 if c < 0 else 0)
        else:
            v = v + (0 if c < 0 else 1)
        return v.upper()


def make_blocks(nmax, singles=256, r1=1.0 / 256):
    """Blocks [n1, n2] covering 1..nmax: singletons up to `singles`, then geometric ratio 1 + r1."""
    bl = [(n, n) for n in range(1, min(singles, nmax) + 1)]
    n1 = singles + 1
    while n1 <= nmax:
        n2 = min(nmax, max(n1, int(math.floor(n1 * (1 + r1)))))
        bl.append((n1, n2))
        n1 = n2 + 1
    return bl


_BLOCKS = {}


def blocks_upto(nmax, singles=256):
    nmax = min(nmax, NDATA)
    key = (nmax, singles)
    if key not in _BLOCKS:
        bl = make_blocks(nmax, singles=singles)
        out = []
        for (n1, n2) in bl:
            A_ = asum(n1, n2)
            if A_ == 0:
                continue
            out.append((n1, n2, A_, arb(n1).log().union(arb(n2).log())))
        _BLOCKS[key] = out
    return _BLOCKS[key]


def U_pointwise(afe, sig, T, X=1.0, KA=200.0, sigB=1.2):
    """Lemma A (pointwise): exact-arb upper bound of |L(sig + iT)| for sig, T balls (narrow):
       sum_n |lambda_n| n^{-sig} |V_s(n/X)| + R(sig, T) sum_n |lambda_n| n^{sig-1} |V*_{1-s}(nX)| + Rankin tails."""
    Xa = arb(X)
    qT = float((Q * T).upper().mid())
    nA = int(min(NDATA, math.ceil(KA * max(X, 1.0 / X) * qT)))
    blk = blocks_upto(nA)
    KtB = afe.Ktable(sig, T)
    KtA = afe.Ktable(1 - sig, T)
    S1 = arb(0)
    S2 = arb(0)
    for (n1, n2, A_, L) in blk:
        wB = afe.weight(KtB, arb(n1) / Xa, arb(n2) / Xa, "V")
        wA = afe.weight(KtA, arb(n1) * Xa, arb(n2) * Xa, "V")
        S1 += A_ * ((-(sig + HALF) * L).exp() * wB).upper()
        S2 += A_ * ((-(1 - sig + HALF) * L).exp() * wA).upper()
    # Rankin tails n > nA:  sum_{n > nA} |lambda_n| n^{-s-c} <= nA^{-(s + c - sigB)} B(sigB)   (s + c >= sigB)
    Bb = B_upper(math.nextafter(sigB, -math.inf))
    tB = tA = arb(10) ** 300
    for c, k in KtB.items():
        if c > 0 and (sig + c - sigB).lower() >= 0:
            v = (k * Xa ** c * (-(sig + c - sigB) * arb(nA).log()).exp() * Bb).upper()
            tB = v if v < tB else tB
    for c, k in KtA.items():
        if c > 0 and (1 - sig + c - sigB).lower() >= 0:
            v = (k * Xa ** (-c) * (-(1 - sig + c - sigB) * arb(nA).log()).exp() * Bb).upper()
            tA = v if v < tA else tA
    R = log_gamma_ratio_R(sig, T).exp()
    return ((S1 + tB) + R * (S2 + tA)).upper(), dict(S1=S1, S2=S2, R=R, tailB=tB, tailA=tA, nA=nA)


# ----------------------------------------------------------------------------------- configuration and the box margin
class Cfg:
    def __init__(self, tn=19, td=50, en=1, ed=5, N=20000, N1=1, P=(), kind="plain", glue=False, mid="afe",
                 A=2.0, X=1.0, Tmin=2000.0, sranges=(-0.2, 0.0, 0.15, 0.3, 0.45, 0.6, 0.8, 1.0, 1.2), KA=200.0):
        self.tn, self.td, self.en, self.ed = tn, td, en, ed
        self.N, self.N1, self.P, self.kind, self.glue, self.mid = N, N1, tuple(P), kind, glue, mid
        self.A, self.X, self.Tmin, self.KA = A, X, Tmin, KA
        self.sranges = tuple(sranges)
        if abs(self.sranges[0] + en / ed) > 1e-12 or abs(self.sranges[-1] - 1 - en / ed) > 1e-12:
            raise ValueError("sranges must cover [-eps, 1 + eps]")
        # exact rational endpoints (floats such as 1.2 = 1.19999999999999995559... would leave a 9e-17 sliver of the
        # middle strip uncovered next to v_B; found while writing TAIL-LEMMA-EC section 7, fixed here)
        from fractions import Fraction
        fr = [Fraction(str(v)).limit_denominator(10 ** 6) for v in self.sranges]
        fr[0], fr[-1] = Fraction(-en, ed), 1 + Fraction(en, ed)
        self.srx = [arb(f.numerator) / f.denominator for f in fr]
        self.singles = max(256, N1)                  # glue mode: every n <= N1 is its own block
        self.t = arb(tn) / td
        self.moll = Mollifier(self.t, N1, P, kind) if N1 >= 1 else None
        self.afe = AFE(A=A, Tmin=Tmin) if mid == "afe" else None


def _EA_rest(cfg, a, re_alpha, vA, y, t, eps, n_from):
    """Step 6 (template E_A) for n >= n_from: sum |lambda_n| n^{-(1+y)/2} min(F(a, b_n), left tangent) + tail n > N."""
    N = cfg.N
    EA = arb(0)
    for n in range(n_from, N + 1):
        an = int(A_N[n])
        if not an:
            continue
        ln = arb(n).log()
        bn = re_alpha + ln / 2
        full = Fm(a, bn, t)
        tg = ltan(a, bn, vA, t)
        val = full.upper() if tg is None else (full.upper() if full.upper() < tg.upper() else tg.upper())
        EA += arb(abs(an)) * (-(HALF + (1 + y) / 2) * ln).exp() * val
    bN = re_alpha + arb(N + 1).log() / 2
    sig_dn = math.nextafter(float((1 + eps).lower().mid()), -math.inf)
    B1e = B_upper(sig_dn)
    rest = B1e - partial(sig_dn, N)
    W = 1 / (4 * PI * t).sqrt()
    if (bN - 2 * a * vA) > 0:
        EA += (-a * vA * vA + re_alpha * vA).exp() / (bN - 2 * a * vA) * W * rest
    else:
        nc = int(math.exp(2 * float((2 * a * vA - re_alpha).upper().mid()) + 0.5)) + 1
        bnc = re_alpha + arb(nc + 1).log() / 2
        if not (bnc - 2 * a * vA) > 0:
            return None
        b_at_nc = re_alpha + arb(nc).log() / 2
        if not (bN < 0 and (b_at_nc + bN) <= 0):
            return None
        sg = (1 + y) / 2
        EA += Fm(a, bN, t) * ((1 + eps - sg) * arb(nc).log()).exp() * B1e
        EA += (-a * vA * vA + re_alpha * vA).exp() / (bnc - 2 * a * vA) * W * rest
    return EA


def _EB(cfg, a, re_beta, vB, y, t, eps):
    """Step 7 (template E_B), without the factor rho."""
    N = cfg.N
    EB = arb(0)
    for n in range(1, N + 1):
        an = int(A_N[n])
        if not an:
            continue
        ln = arb(n).log()
        bn = re_beta - ln / 2
        full = Fm(a, bn, t)
        tg = rtan(a, bn, vB, t)
        val = full.upper() if tg is None else (full.upper() if full.upper() < tg.upper() else tg.upper())
        EB += arb(abs(an)) * (-(HALF + (1 - y) / 2) * ln).exp() * val
    bN2 = re_beta - arb(N + 1).log() / 2
    sig_dn = math.nextafter(float((1 + eps).lower().mid()), -math.inf)
    B1e = B_upper(sig_dn)
    rest = B1e - partial(sig_dn, N)
    W = 1 / (4 * PI * t).sqrt()
    if (2 * a * vB - bN2) > 0:
        EB += (-a * vB * vB + re_beta * vB).exp() / (2 * a * vB - bN2) * W * rest
    else:
        ncp = int(math.exp(2 * float((re_beta - 2 * a * vB).upper().mid()) + 0.5)) + 1
        bnc2 = re_beta - arb(ncp + 1).log() / 2
        if not (2 * a * vB - bnc2) > 0 or not bN2 > 0:
            return None
        bp_at_nc = re_beta - arb(ncp).log() / 2
        if not (bp_at_nc + bN2) >= 0:
            return None
        sg = (1 - y) / 2
        EB += Fm(a, bN2, t) * ((1 + eps - sg) * arb(ncp).log()).exp() * B1e
        EB += (-a * vB * vB + re_beta * vB).exp() / (2 * a * vB - bnc2) * W * rest
    return EB


def _EM_conv(cfg, a, re_beta, y, T, t, eps, mcells=200):
    """Step 8 (template): middle strip by Palojarvi-Zhao Lemma 3.3 (v2), Q(2+s) = 11 (s+5/2)(s+7/2)/(2 pi)^2; no rho."""
    EM = arb(0)
    lo_s, hi_s = -eps, 1 + eps                     # exact (balls around -1/5, 6/5): no uncovered sliver at v_B
    W = 1 / (4 * PI * t).sqrt()
    for kk in range(mcells):
        sa = lo_s + (hi_s - lo_s) * kk / mcells
        sb = lo_s + (hi_s - lo_s) * (kk + 1) / mcells
        sg = sa.union(sb)
        v = 2 * sg - 1 + y
        Qabs = NLEV * (((sg + arb(5) / 2) ** 2 + T * T) * ((sg + arb(7) / 2) ** 2 + T * T)).sqrt() / (4 * PI * PI)
        f = (-a * v * v + re_beta * v).exp() * W * ((1 + eps - sg) / 2 * Qabs.log()).exp() * 2
        EM += f.upper() * (sb - sa)
    sig_dn = math.nextafter(float((1 + eps).lower().mid()), -math.inf)
    return EM * B_upper(sig_dn)


def mid_weights(cfg, T):
    """Lemma A weights for the T-box (independent of y): per sigma sub-range k and block: W_B (|V_{s_v}(n/X)|),
    W_A (|V*_{S_v}(nX)|), and for n <= N1 also W_M (|V*_{S_v}(nX) - 1|, variant D2)."""
    afe = cfg.afe
    Xa = arb(cfg.X)
    qT = float((Q * T).upper().mid())
    nA = int(min(NDATA, math.ceil(cfg.KA * max(cfg.X, 1.0 / cfg.X) * qT)))
    blk = blocks_upto(nA, cfg.singles)
    out = []
    for k in range(len(cfg.sranges) - 1):
        sg = cfg.srx[k].union(cfg.srx[k + 1])
        KtB = afe.Ktable(sg, T)
        KtA = afe.Ktable(1 - sg, T)
        WB, WA = [], []
        for (n1, n2, A_, L) in blk:
            WB.append(afe.weight(KtB, arb(n1) / Xa, arb(n2) / Xa, "V"))
            WA.append(afe.weight(KtA, arb(n1) * Xa, arb(n2) * Xa, "V"))
        WM = {}
        if cfg.glue:
            for n in range(1, cfg.N1 + 1):
                WM[n] = afe.weight(KtA, arb(n) * Xa, arb(n) * Xa, "Vm1")
        # Rankin tails n > nA (sup over the sub-range; s + c >= sigB)
        Bb = B_upper(math.nextafter(1.2, -math.inf))
        tB = tA = arb(10) ** 300
        for c, kc in KtB.items():
            if c > 0 and (sg + c - arb(1.2)).lower() >= 0:
                v = (kc * Xa ** c * (-(sg + c - arb(1.2)) * arb(nA).log()).exp() * Bb).upper()
                tB = v if v < tB else tB
        for c, kc in KtA.items():
            if c > 0 and (1 - sg + c - arb(1.2)).lower() >= 0:
                v = (kc * Xa ** (-c) * (-(1 - sg + c - arb(1.2)) * arb(nA).log()).exp() * Bb).upper()
                tA = v if v < tA else tA
        out.append(dict(sg=sg, WB=WB, WA=WA, WM=WM, tB=tB, tA=tA))
    # REFEREE-TAIL-1 fix 6(e): store the T-box the weights were built for; box_margin asserts it covers its own box
    return dict(blocks=blk, k=out, nA=nA, T_lo=arb(T.lower()), T_hi=arb(T.upper()), cfg_id=id(cfg))


def _mid_afe(cfg, mw, a, re_alpha, re_beta, y, t):
    """Lemma A (integrated, Step 8'):  MID_A = sum_n |lambda_n| n^{-(1+y)/2} int_{mid} W e^{-a v^2 + (Re alpha + l_n/2) v} |V*|,
    MID_B = sum_n |lambda_n| n^{-(1-y)/2} int_{mid} W e^{-a v^2 + (Re beta - l_n/2) v} |V|  (MID_B is multiplied by rho
    by the caller). In D2 the terms n <= N1 of MID_A are replaced by the |V* - 1| terms (returned separately)."""
    blk = mw["blocks"]
    MA = arb(0)
    MB = arb(0)
    MM = arb(0)
    N1 = cfg.N1 if cfg.glue else 0
    for kd in mw["k"]:
        s_lo, s_hi = kd["sg"].lower(), kd["sg"].upper()
        v1 = 2 * s_lo - 1 + y
        v2 = 2 * s_hi - 1 + y
        for i, (n1, n2, A_, L) in enumerate(blk):
            bA = re_alpha + L / 2
            bB = re_beta - L / 2
            if n2 > N1:
                gA = gint(a, bA, v1, v2, t)
                MA += A_ * ((-(HALF + (1 + y) / 2) * L).exp() * gA * kd["WA"][i]).upper()
            gB = gint(a, bB, v1, v2, t)
            MB += A_ * ((-(HALF + (1 - y) / 2) * L).exp() * gB * kd["WB"][i]).upper()
        if N1:
            for n, wm in kd["WM"].items():
                an = int(A_N[n])
                if not an:
                    continue
                ln = arb(n).log()
                gA = gint(a, re_alpha + ln / 2, v1, v2, t)
                MM += arb(abs(an)) * ((-(HALF + (1 + y) / 2) * ln).exp() * gA * wm).upper()
        # Rankin tails n > nA: pointwise sum_{n > nA} |lambda_n| n^{-Re S_v} |V*| <= t_A on the sub-range, and
        # |gamma(S_v)| <= |gamma(S0)| e^{Re alpha v + c v^2}; same on the B side with Re beta (rho applied by the caller)
        MA += (kd["tA"] * gint(a, re_alpha, v1, v2, t)).upper()
        MB += (kd["tB"] * gint(a, re_beta, v1, v2, t)).upper()
    return MA, MB, MM


def box_margin(T_lo, T_hi, y_lo, y_hi, cfg, mw=None, detail=False):
    """Theorem T (TAIL-LEMMA-EC.md): lower bound of the normalised margin on the box."""
    t = cfg.t
    eps = arb(cfg.en) / cfg.ed
    T = ival(T_lo, T_hi)
    y = ival(y_lo, y_hi)
    c = ((1 / arb(T_lo) ** 2 + PI / arb(T_lo)) / 8).upper()          # Step 3: |r(v)| <= c v^2, c(T) decreasing
    a0 = 1 / (4 * t)
    a = a0 - c
    x2 = (1 + y) / 2 + MU
    re2, im2 = psi_re_im(x2, T)
    re_alpha = -(LOGQ + re2) / 2
    im_alpha = im2 / 2
    x1 = (1 - y) / 2 + MU
    re1, im1 = psi_re_im(x1, T)
    re_beta = (LOGQ + re1) / 2
    rho = log_rho(y, T).exp()
    vA = y - 1 - 2 * eps
    vB = 1 + y + 2 * eps
    W = 1 / (4 * PI * t).sqrt()
    # ---- Lemma M / MA: mollified main term ----
    m_full = (t * (re_alpha * re_alpha - im_alpha * im_alpha)).exp()
    sig2 = ((1 + y) / 2 - t * re_alpha).lower()                         # Re s'' >= sig2
    LB = cfg.moll.lower_bound(sig2)
    if LB is None:
        return None, "mollifier numerator <= 0"
    errM = arb(0)
    vcut = vB if cfg.glue else vA                                       # D2 truncates at v_B, D1 at v_A
    for n in range(1, cfg.N1 + 1):
        an = int(A_N[n])
        if not an:
            continue
        ln = arb(n).log()
        bn = re_alpha + ln / 2
        tm = rtan(a0, bn, vcut, t)
        if tm is None:
            tm = Fm(a0, bn, t)
        tay = Fm(a, bn, t) - Fm(a0, bn, t)
        errM += arb(abs(an)) * (-(HALF + (1 + y) / 2) * ln).exp() * (tm + tay).upper()
    main = (m_full.lower() * LB)
    # ---- E_A for n > N1 (v <= v_A) ----
    EA = _EA_rest(cfg, a, re_alpha, vA, y, t, eps, cfg.N1 + 1)
    if EA is None:
        return None, "EA split"
    # ---- E_B ----
    EB = _EB(cfg, a, re_beta, vB, y, t, eps)
    if EB is None:
        return None, "EB split"
    # ---- middle strip ----
    if cfg.mid == "conv":
        EMc = _EM_conv(cfg, a, re_beta, y, T, t, eps)
        MID = rho * EMc
        MA = MB = MM = arb(0)
        if cfg.glue:
            raise ValueError("glue needs the AFE middle strip")
    else:
        if mw is None:
            mw = mid_weights(cfg, T)
        # fix 6(e): weights built for a T-box must contain this box (they bound sup over that T-box), same cfg
        if not (mw["T_lo"] <= arb(T_lo) and arb(T_hi) <= mw["T_hi"] and mw["cfg_id"] == id(cfg)):
            raise ValueError("mid weights were built for another T-box or cfg")
        MA, MB, MM = _mid_afe(cfg, mw, a, re_alpha, re_beta, y, t)
        MID = MA + MM + rho * MB
    margin = main - errM - EA - MID - rho * EB
    if detail:
        mlow = main.lower()
        return margin, dict(main=main, LB=LB, m_full=m_full, errM=errM, EA=EA, EB=rho * EB, MID=MID,
                            MA=MA, MM=MM, MB=rho * MB, rho=rho, sig2=sig2, re_alpha=re_alpha, re_beta=re_beta,
                            rel=(margin / main).lower() if mlow > 0 else None)
    return margin, None
