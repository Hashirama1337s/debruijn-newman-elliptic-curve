# Blind twin seat, ECDBN raid, 2026-11-29.  v2: refined remainder bound (Lemma R'), numeric K table, eta table.
# Formulas = TAIL-LEMMA-TWIN.md.  Run only via memcap:  python <MEMCAP> 8 python tail_bound2.py ...
import math, sys, json
import numpy as np
from scipy import integrate
from tail_bound import divisor_counts, phi_up, phi_low

class Case:
    def __init__(s, k, N, t, f):
        s.k, s.N, s.t, s.f = k, N, t, f
        s.Q = math.sqrt(N) / (2 * math.pi)
        s.kap = (k - 1) / 2.0
        s.d2 = f / t                     # delta^2, need delta^2 < 1/t
        s.d2e = s.d2 - 0.03              # conservative delta^2 for K (absorbs beta and 1.125 t/T^2), see Lemma R'
        cs = np.exp(np.linspace(math.log(0.02), math.log(60.0), 700))
        s.Kc = cs
        s.Kv = np.array([K0(c, s.d2e) for c in cs])
        mus = np.linspace(0.0, 40.0, 801)
        s.eta_mu = mus
        s.eta_tab = None

def K0(c, d):
    # (1/2pi) int exp(-d v^2 - pi v/2)/sqrt(c^2+v^2) dv ; integrand decreasing in |c|
    v0 = -math.pi / (4 * d); w = 12.0 / math.sqrt(d)
    f = lambda v: math.exp(-d * v * v - math.pi * v / 2) / math.sqrt(c * c + v * v)
    pts = sorted(set([v0 - w, -abs(c), 0.0, abs(c), v0, v0 + w]))
    val = 0.0
    for a, b in zip(pts[:-1], pts[1:]):
        val += integrate.quad(f, a, b, epsabs=0, epsrel=1e-11, limit=400)[0]
    val += integrate.quad(f, -np.inf, pts[0], limit=200)[0] + integrate.quad(f, pts[-1], np.inf, limit=200)[0]
    return val / (2 * math.pi) * 1.000001

def K_up(C, c):
    # upper bound: value at the largest grid point <= |c|
    ac = np.abs(c)
    idx = np.searchsorted(C.Kc, ac, side="right") - 1
    idx = np.clip(idx, 0, len(C.Kc) - 1)
    return np.where(ac >= C.Kc[0], C.Kv[idx], np.inf)

def eta_exact(t, b, mu):
    # Lemma G: E[|e^D - 1|] <= E[Dbar e^Dbar] on |tau|<=b/2 (+ tail), tau ~ N(mu, t/2); Dbar from Lemma G
    s = math.sqrt(t / 2)
    def Db(tau):
        x = abs(tau)
        return x * x / (2 * b) + x / b + 1.5 * x**3 / b**2 + 0.5 / b
    f = lambda tau: Db(tau) * math.exp(Db(tau)) * math.exp(-(tau - mu)**2 / t) / math.sqrt(math.pi * t)
    lo, hi = mu - 14 * s, mu + 14 * s
    val = integrate.quad(f, lo, hi, epsrel=1e-10, limit=200)[0]
    # outside |tau-mu|>14 s: mass <= erfc(14/sqrt2) ~ 1e-44; integrand factor Dbar e^Dbar <= e^{0.4 b} there; b<=1e13 ok
    return val * 1.0001 + 1e-40

def eta_bound(C, c0p, b, logn):
    # eta_n for center c0p and height b (b >= 1000), vectorized over logn via table in |mu| (eta increasing in |mu|)
    a = c0p + C.kap
    absw = np.hypot(a, b); argw = np.arctan2(b, a)
    mu = (C.t / 2) * (np.log(C.Q * absw) - logn)
    key = (round(b, 6),)
    if C.eta_tab is None or C.eta_tab[0] != key:
        C.eta_tab = (key, np.array([eta_exact(C.t, b, m) for m in C.eta_mu]))
    tab = C.eta_tab[1]
    idx = np.clip(np.searchsorted(C.eta_mu, np.abs(mu), side="left"), 0, len(tab) - 1)
    return np.exp(C.t * argw**2 / 4) * tab[idx]

def logM(C, c0, T, logn):
    a = c0 + C.kap
    absw = math.hypot(a, T); argw = math.atan2(T, a)
    ellw = math.log(C.Q * absw)
    L = math.log(C.Q * T) - logn
    return c0 * L + phi_up(a, T) + (C.t / 4) * ((ellw - logn)**2 - argw**2)

def logM1_low(C, s1, T):
    a = s1 + C.kap
    absw = math.hypot(a, T); argw = math.atan2(T, a)
    return s1 * math.log(C.Q * T) - phi_low(a, T) + (C.t / 4) * (math.log(C.Q * absw)**2 - argw**2)

def rem_log(C, c0, c, L, T, logn):
    """Lemma R': log of bound for |(1/2pi i) int_{Re w=c, |Im w|<=T/2} E_n(c0+c;T+v) W(w) dw/w| / R0."""
    t = C.t
    a = c0 + c + C.kap
    phib = 1.0 / (3 * T) + 1.0 / T**2 + np.maximum(0.0, a - 0.5) * np.minimum(2 * a * a / T**2, 2 * a / T)
    Xi = phib + (t * math.pi / 2) * np.maximum(a, 0.0) / T + (t / 2) * np.abs(L) * 2 * a * a / T**2 + 2 * t * a**4 / T**4
    beta = 1.5 * np.abs(a - 0.5) / T + 0.75 * t * np.abs(L) / T
    # eta at worst height b = T/2 and center c0+c (eta increasing in 1/b)
    eta = eta_bound(C, 0.0, T / 2, logn - (c0 + c) * 0.0) if False else None
    mu_bar = (t / 2) * (np.abs(L) + 0.75 + 2 * a * a / T**2)
    if C.eta_tab is None or C.eta_tab[0] != (round(T / 2, 6),):
        C.eta_tab = ((round(T / 2, 6),), np.array([eta_exact(t, T / 2, m) for m in C.eta_mu]))
    tab = C.eta_tab[1]
    idx = np.clip(np.searchsorted(C.eta_mu, mu_bar, side="left"), 0, len(tab) - 1)
    etab = math.exp(t * (math.pi / 2 + 0.01)**2 / 4) * tab[idx]
    Kb = K_up(C, c) * np.exp(beta / 4)
    logG = c0 * L + (t / 4) * L * L
    return logG + c * L + C.d2 * c * c - t * math.pi**2 / 16 + Xi + np.log1p(etab) + np.log(Kb)

def per_n(C, c0, T, logn, s1):
    t = C.t
    L = math.log(C.Q * T) - logn
    # left option
    Lp = np.maximum(L, 1e-9)
    cp = (Lp + np.sqrt(Lp * Lp + 8 * C.d2)) / (4 * C.d2)
    lRl = rem_log(C, c0, -cp, L, T, logn)
    lM = logM(C, c0, T, logn)
    # eta_n at height T, center c0
    a = c0 + C.kap
    mu = (t / 2) * (math.log(C.Q * math.hypot(a, T)) - logn)
    tabT = np.array([eta_exact(t, T, m) for m in C.eta_mu]) if not hasattr(C, "_tabT") or C._tabT[0] != T else C._tabT[1]
    C._tabT = (T, tabT)
    idx = np.clip(np.searchsorted(C.eta_mu, np.abs(mu), side="left"), 0, len(tabT) - 1)
    eta = math.exp(t * math.atan2(T, a)**2 / 4) * tabT[idx]
    left = np.logaddexp(lM + np.log1p(eta), lRl)
    # right option, c in (0, cmax]
    copt = (-L + np.sqrt(L * L + 8 * C.d2)) / (4 * C.d2)
    cmax = s1 - c0 + (t / 2) * logn
    c = np.minimum(copt, cmax)
    ok = c > 1e-3
    cs = np.where(ok, c, 1.0)
    right = np.where(ok, rem_log(C, c0, cs, L, T, logn), np.inf)
    return np.minimum(left, right), lRl, eta, lM

def tail_part(C, c0, T, A, s1, nodes=3000):
    lA = math.log(A)
    us = lA + np.linspace(0.0, 90.0, nodes)
    lb = per_n(C, c0, T, us, s1)[0]
    dec = bool(np.all(np.diff(lb) <= 1e-12))
    integ = np.log(us + 2.0) + lb + us
    h = us[1] - us[0]
    m = integ.max()
    val = m + math.log(np.trapezoid(np.exp(integ - m), dx=h) * 1.01 + 1e-300)
    boundary = math.log(A * (lA + 1.0)) + lb[0]
    return float(np.logaddexp(val, boundary)), dec, float(integ[-1])

def margin(C, T, y, dc, A, detail=False):
    s1, s0 = (1 + y) / 2, (1 - y) / 2
    n = np.arange(1, A + 1, dtype=np.float64); logn = np.log(n)
    dd = dc[1:A + 1].astype(np.float64)
    lM1 = logM1_low(C, s1, T)
    bA, lRlA, etaA, lMA = per_n(C, s1, T, logn, s1)
    eta1 = float(etaA[0]); R1 = math.exp(lRlA[0] - lM1)
    termsA = dd[1:] * np.exp(np.clip(bA[1:] - lM1, -745, 700))
    bB = per_n(C, s0, T, logn, s1)[0]
    termsB = dd * np.exp(np.clip(bB - lM1, -745, 700))
    tA, decA, eA = tail_part(C, s1, T, A, s1)
    tB, decB, eB = tail_part(C, s0, T, A, s1)
    TA, TB = math.exp(tA - lM1), math.exp(tB - lM1)
    SA, SB = float(termsA.sum()), float(termsB.sum())
    mg = 1 - eta1 - R1 - SA - SB - TA - TB
    if not detail:
        return mg
    QT = C.Q * T
    zA = n[1:] > QT * math.exp(-3); zB = n > QT * math.exp(-3)
    return dict(margin=mg, ell=math.log(QT), eta1=eta1, R1=R1, SA=SA, SA_zone=float(termsA[zA].sum()),
                SB=SB, SB_zone=float(termsB[zB].sum()), tailA=TA, tailB=TB, tail_dec=(decA and decB),
                tail_end=(eA - lM1, eB - lM1), A_over_QT=A / QT)

def find_T0(C, y, dc, A, lo=4000.0, hi=4e6, tol=1.001):
    if margin(C, hi, y, dc, A) <= 0:
        return None
    if margin(C, lo, y, dc, A) > 0:
        return lo
    while hi / lo > tol:
        mid = math.sqrt(lo * hi)
        if margin(C, mid, y, dc, A) > 0:
            hi = mid
        else:
            lo = mid
    return hi

if __name__ == "__main__":
    mode = sys.argv[1]
    A = int(float(sys.argv[2]))
    dc = divisor_counts(A)
    if mode == "probe":
        for (k, N) in [(2, 11), (12, 1)]:
            for f in [0.2, 0.3, 0.4]:
                C = Case(k, N, 0.40, f)
                T = 4e4 if N == 11 else 1.3e5
                r = margin(C, T, 0.374, dc, A, detail=True)
                print(k, N, f, T, {kk: (round(float(v), 5) if not isinstance(v, (bool, tuple)) else v) for kk, v in r.items()}, flush=True)
    if mode == "opt":
        k, N, t, y = int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6])
        res = {}
        for f in [0.15, 0.2, 0.25, 0.3, 0.35, 0.45]:
            C = Case(k, N, t, f)
            T0 = find_T0(C, y, dc, A)
            res[f] = T0
            print(f"k={k} N={N} t={t} y1={y} f={f}: T0={T0} X0={None if T0 is None else round(2*T0)}", flush=True)
