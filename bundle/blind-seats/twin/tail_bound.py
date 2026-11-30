# Blind twin seat, ECDBN raid, 2026-11-29.  Explicit right-tail bound for H_t of a weight-k level-N newform.
# Every quantity below is the formula of the same name in TAIL-LEMMA-TWIN.md.
# Run only via: python <MEMCAP> 8 python tail_bound.py <mode>
import math, sys, json
import numpy as np

GAMMA_E = 0.5772156649015329

def divisor_counts(M):
    d = np.zeros(M + 1, dtype=np.int32)
    for i in range(1, M + 1):
        d[i::i] += 1
    return d

class Case:
    def __init__(s, k, N, t, delta2_frac=0.5):
        s.k, s.N, s.t = k, N, t
        s.Q = math.sqrt(N) / (2 * math.pi)
        s.kap = (k - 1) / 2.0
        s.d2 = delta2_frac / t          # delta^2 < 1/t is required (termwise convergence)
        s.dl = math.sqrt(s.d2)

def phi_up(a, T):
    # |Gamma(a+iT)| <= sqrt(2pi) T^(a-1/2) e^(-pi T/2) e^phi_up   (Lemma S1)
    return 1.0 / (6 * T) + 1.0 / T**2 + np.maximum(0.0, a - 0.5) * np.minimum(a * a / (2 * T * T), a / T)

def phi_low(a, T):
    # |Gamma(a+iT)| >= sqrt(2pi) T^(a-1/2) e^(-pi T/2) e^-phi_low, a >= 1/2  (Lemma S1)
    return a**3 / (3 * T * T) + 1.0 / (6 * T)

def eta_bound(C, c0, T, logn):
    # Lemma G: |E_n - main_n| <= eta_n * M_n, closed form valid for T >= 2000
    a = c0 + C.kap
    absw = math.hypot(a, T); argw = math.atan2(T, a)
    mu = (C.t / 2) * (math.log(C.Q * absw) - logn)
    P = 1.25 * (mu * mu + C.t / 2) + np.abs(mu) + math.sqrt(C.t / math.pi) + 0.5
    return math.exp(C.t * argw**2 / 4) * (1.12 * P / T + 1e-50)

def logM(C, c0, T, logn):
    # log of upper bound for M_n(c0)/R0, R0 = sqrt(2pi) T^(kap-1/2) e^(-pi T/2)
    a = c0 + C.kap
    absw = math.hypot(a, T); argw = math.atan2(T, a)
    ellw = math.log(C.Q * absw)
    L = math.log(C.Q * T) - logn
    return c0 * L + phi_up(a, T) + (C.t / 4) * ((ellw - logn)**2 - argw**2)

def logM1_low(C, s1, T):
    a = s1 + C.kap
    absw = math.hypot(a, T); argw = math.atan2(T, a)
    return s1 * math.log(C.Q * T) - phi_low(a, T) + (C.t / 4) * (math.log(C.Q * absw)**2 - argw**2)

def shift_factor(C, c0, c, L, T):
    # Lemma R core-box factor: B_core/G_n <= exp(eps_phi + c L + d2 c^2) * Ktil(c) * (1 + 1e-30)
    t = C.t
    S0 = (t / 2) * np.abs(L) + 6.0
    p0 = np.abs(c0 + c + C.kap - 0.5)
    epsphi = 1.0 / (3 * T) + 1.0 / T**2 + (2.0 / T) * (S0 + p0) * (S0 + p0 + 0.5)
    beta = 1.5 * (S0 + p0) / T
    Ktil = np.exp((math.pi / 2 + beta)**2 / (4 * C.d2)) / (math.sqrt(math.pi) * C.dl * np.abs(c))
    return epsphi + c * L + C.d2 * c * c + np.log(Ktil) + 1e-30

def per_n_log_bounds(C, c0, T, logn, s1):
    """log of upper bound for |A_n(c0)|/R0 (min of left/right options); also returns left remainder alone."""
    t = C.t
    L = math.log(C.Q * T) - logn
    logG = c0 * L + (t / 4) * L * L
    # left option: |E_n| + left remainder  (only sensible for L > 0)
    Lp = np.maximum(L, 1e-9)
    cp = (Lp + np.sqrt(Lp * Lp + 8 * C.d2)) / (4 * C.d2)
    logRleft = logG + shift_factor(C, c0, -cp, L, T)
    lM = logM(C, c0, T, logn)
    eta = eta_bound(C, c0, T, logn)
    left = np.logaddexp(lM + np.log1p(eta), logRleft)
    # right option: c restricted to (0, cmax], cmax = s1 - c0 + (t/2) log n  (monotonicity in T)
    copt = (-L + np.sqrt(L * L + 8 * C.d2)) / (4 * C.d2)
    cmax = s1 - c0 + (t / 2) * logn
    c = np.minimum(copt, cmax)
    ok = c > 1e-6
    cs = np.where(ok, c, 1.0)
    right = np.where(ok, logG + shift_factor(C, c0, cs, L, T), np.inf)
    return np.minimum(left, right), logRleft, left, right

def tail_integral(C, c0, T, A, s1, nodes=4000):
    """Sum_{n>A} d(n) F(n) <= A(log A + 1) F(A) + int_A^inf (log u + 2) F(u) du  (Dirichlet D(x) <= x(log x+1)),
    F = right-option bound (decreasing for n > QT).  Returns log of the bound relative to R0."""
    lA = math.log(A)
    us = lA + np.linspace(0.0, 80.0, nodes)          # log u grid
    lb = per_n_log_bounds(C, c0, T, us, s1)[0]
    # check F decreasing on the grid (needed for partial summation)
    dec = bool(np.all(np.diff(lb) <= 1e-12))
    integrand = np.log(us + 2.0) + lb + us           # (log u + 2) F(u) du, du = u dlogu
    h = us[1] - us[0]
    m = integrand.max()
    val = m + math.log(np.trapezoid(np.exp(integrand - m), dx=h) * 1.0 + 1e-300)
    # trapezoid on a log-concave-ish positive integrand: add 1% safety
    val += math.log(1.01)
    boundary = math.log(A * (lA + 1.0)) + lb[0]
    tail_end = integrand[-1]                         # must be negligible
    return np.logaddexp(val, boundary), dec, tail_end

def margin(C, T, y, dcount, A, detail=False):
    t = C.t
    s1, s0 = (1 + y) / 2, (1 - y) / 2
    n = np.arange(1, A + 1, dtype=np.float64)
    logn = np.log(n)
    dd = dcount[1:A + 1].astype(np.float64)
    lM1 = logM1_low(C, s1, T)
    eta1 = eta_bound(C, s1, T, 0.0)
    # A side
    bA, lRleftA, _, _ = per_n_log_bounds(C, s1, T, logn, s1)
    R1 = math.exp(lRleftA[0] - lM1)                  # left remainder of the n=1 main term
    SA = float(np.sum(dd[1:] * np.exp(np.clip(bA[1:] - lM1, -745, 700))))
    # B side
    bB = per_n_log_bounds(C, s0, T, logn, s1)[0]
    SB = float(np.sum(dd * np.exp(np.clip(bB - lM1, -745, 700))))
    # tails beyond A (worst case in y is handled by caller evaluating at y1 and y2)
    tA, decA, endA = tail_integral(C, s1, T, A, s1)
    tB, decB, endB = tail_integral(C, s0, T, A, s1)
    TA = math.exp(tA - lM1); TB = math.exp(tB - lM1)
    mg = 1 - eta1 - R1 - SA - SB - TA - TB
    if not detail:
        return mg
    # split S_A into small-n and cutoff zone (n > QT e^-3)
    QT = C.Q * T
    zone = n[1:] > QT * math.exp(-3)
    SA_zone = float(np.sum((dd[1:] * np.exp(np.clip(bA[1:] - lM1, -745, 700)))[zone]))
    return dict(margin=mg, eta1=eta1, R1=R1, SA=SA, SA_cutoffzone=SA_zone, SB=SB, tailA=TA, tailB=TB,
                tail_decreasing=(decA and decB), tail_end_log=(endA - lM1, endB - lM1), ell=math.log(QT))

def find_T0(C, y, dcount, A, lo=2000.0, hi=2e6):
    # margin is nonincreasing-error in T (Lemma M); bisection on log T
    if margin(C, hi, y, dcount, A) <= 0:
        return None
    for _ in range(60):
        mid = math.sqrt(lo * hi)
        if margin(C, mid, y, dcount, A) > 0:
            hi = mid
        else:
            lo = mid
        if hi / lo < 1.0005:
            break
    return hi

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "explore"
    A = int(float(sys.argv[2])) if len(sys.argv) > 2 else 4_000_000
    dcount = divisor_counts(A)
    out = {}
    if mode == "explore":
        for (k, N) in [(2, 11), (12, 1)]:
            for t in [0.38, 0.40, 0.42]:
                y1 = 0.374
                for f in [0.25, 0.35, 0.5, 0.65]:
                    C = Case(k, N, t, f)
                    T0 = find_T0(C, y1, dcount, A)
                    print(f"k={k} N={N} t={t} d2frac={f}: T0={T0}  X0={None if T0 is None else 2*T0:.6g}", flush=True)
