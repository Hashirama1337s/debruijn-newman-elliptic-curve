# Variant H, fast minF: exact for odd m <= 199, binned (J_m fixed, rho within ~2%) beyond, with explicit
# Lipschitz-in-rho allowance. Same criterion as tail_bound_H.margin_H. Blind twin seat 2026-11-29. Run via memcap.
import math, sys, json
import numpy as np
from tail_bound import divisor_counts
import tail_bound2 as tb
import tail_bound_H as th

def minF_fast(C, T, y, dc, nH, nx=401, nth=720, m_exact=199, q=1.15):
    t = C.t
    s1 = (1 + y) / 2
    a1 = s1 + C.kap
    astar = s1 + (t / 2) * math.log(C.Q * math.hypot(a1, T))
    r = 2.0 ** (-astar)
    c2 = (t / 2) * math.log(2)
    J = int(math.floor(math.log2(nH)))
    x = np.linspace(-1.0, 1.0, nx)[:, None]
    th_ = np.linspace(0.0, 2 * math.pi, nth, endpoint=False)[None, :]
    U = th.U_table(J, x)
    b2 = [math.exp((t / 4) * (j * math.log(2))**2) for j in range(J + 1)]
    M = [U[j] * np.exp(1j * j * th_) * b2[j] for j in range(J + 1)]   # M_j = b_{2^j} U_j(x) e^{ij theta}
    def Pabs(rho, Jm):
        acc = np.zeros((nx, nth), dtype=complex)
        for j in range(Jm + 1):
            acc += M[j] * rho**j
        return np.abs(acc)
    def lips(rho, Jm):
        lt = sum(j * (j + 1) * b2[j] * rho**j for j in range(Jm + 1))
        lx = sum((j * (j + 1) * (j + 2) / 3.0) * b2[j] * rho**j for j in range(Jm + 1))
        return lt, lx
    F = Pabs(r, J)
    lip_th, lip_x = lips(r, J)
    w = lambda m: dc[m] * math.exp((t / 4) * math.log(m)**2) * m ** (-astar)
    for m in range(3, min(m_exact, nH) + 1, 2):
        Jm = int(math.floor(math.log2(nH / m)))
        rho = r * m**c2
        F -= w(m) * Pabs(rho, Jm)
        a, b = lips(rho, Jm); lip_th += w(m) * a; lip_x += w(m) * b
    nbins = 0
    m = m_exact + 2 if m_exact % 2 == 1 else m_exact + 1
    while m <= nH:
        Jm = int(math.floor(math.log2(nH / m)))
        m_hi_J = int(nH // (2**Jm))                    # largest m with the same J_m
        m_hi = min(m_hi_J, max(m, int(m * q)))
        ms = np.arange(m, m_hi + 1, 2)
        lm = np.log(ms)
        W = float(np.sum(dc[ms] * np.exp((t / 4) * lm**2 - astar * lm)))
        rlo, rhi = r * m**c2, r * m_hi**c2
        rmid = 0.5 * (rlo + rhi)
        Lrho = sum(j * (j + 1) * b2[j] * rhi**(j - 1) for j in range(1, Jm + 1)) * (rhi - rlo) / 2
        F -= W * (Pabs(rmid, Jm) + Lrho)
        a, b = lips(rhi, Jm); lip_th += W * a; lip_x += W * b
        nbins += 1
        m = m_hi + 2 if m_hi % 2 == 1 else m_hi + 1
    i, k = np.unravel_index(np.argmin(F), F.shape)
    safety = lip_th * (math.pi / nth) + lip_x * (1.0 / (nx - 1))
    return float(F.min() - safety), float(x[i, 0]), float(th_[0, k]), safety, r

th.minF = minF_fast   # margin_H looks up minF in its module namespace

def margin_H2(C, T, y, dc, A, detail=False, hcut=0.5):
    return th.margin_H(C, T, y, dc, A, detail=detail, hcut=hcut)

if __name__ == "__main__":
    A = int(2e6); dc = divisor_counts(A)
    mode = sys.argv[1]
    if mode == "compare":
        C = tb.Case(2, 11, 0.40, 0.3)
        import time
        for T in [16000.0]:
            t0 = time.time(); r2 = margin_H2(C, T, 0.374, dc, A, detail=True, hcut=0.5); t1 = time.time()
            print("fast", round(t1 - t0, 1), "s", json.dumps({k: (float(v) if not isinstance(v, (bool, tuple, int)) else v) for k, v in r2.items()}), flush=True)
    if mode == "x0":
        hc = float(sys.argv[2])
        for (k, N) in [(2, 11), (12, 1)]:
            for t in [0.38, 0.40, 0.42]:
                C = tb.Case(k, N, t, 0.3)
                lo, hi = 4000.0, 2e6
                assert margin_H2(C, hi, 0.374, dc, A, hcut=hc) > 0
                while hi / lo > 1.003:
                    mid = math.sqrt(lo * hi)
                    if margin_H2(C, mid, 0.374, dc, A, hcut=hc) > 0: hi = mid
                    else: lo = mid
                print(json.dumps(dict(k=k, N=N, t=t, y1=0.374, hcut=hc, T0=hi, X0=2 * hi, ell=math.log(C.Q * hi))), flush=True)
