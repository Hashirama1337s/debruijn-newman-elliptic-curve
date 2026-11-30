# Variant H (Deligne + Hecke relations at p=2, valid when 2 does not divide N). Blind twin seat, 2026-11-29.
# Main sum over n <= nH is main_1 * sum lambda(n) b_n n^{-s*}; worst case over lambda(2)=2x2 in [-2,2] and phase theta.
# Run via memcap only.
import math, sys, json
import numpy as np
from tail_bound import divisor_counts
import tail_bound2 as tb

def U_table(J, x):
    U = [np.ones_like(x), 2 * x]
    for j in range(2, J + 1):
        U.append(2 * x * U[-1] - U[-2])
    return U[:J + 1]

def minF(C, T, y, dc, nH, nx=401, nth=720):
    t = C.t
    s1 = (1 + y) / 2
    a1 = s1 + C.kap
    ellw = math.log(C.Q * math.hypot(a1, T))
    astar = s1 + (t / 2) * ellw
    r = 2.0 ** (-astar)
    J = int(math.floor(math.log2(nH)))
    x = np.linspace(-1.0, 1.0, nx)[:, None]
    th = np.linspace(0.0, 2 * math.pi, nth, endpoint=False)[None, :]
    U = U_table(J, x)
    E = [np.exp(1j * j * th) for j in range(J + 1)]
    b2 = [math.exp((t / 4) * (j * math.log(2))**2) for j in range(J + 1)]
    def P(m):
        Jm = int(math.floor(math.log2(nH / m)))
        rho = r * math.exp((t / 2) * math.log(2) * math.log(m))
        acc = np.zeros((nx, nth), dtype=complex)
        for j in range(Jm + 1):
            acc += (U[j] * (b2[j] * rho**j)) * E[j]
        return acc, rho, Jm
    P1, _, _ = P(1)
    F = np.abs(P1)
    lip_th = sum(j * (j + 1) * b2[j] * r**j for j in range(J + 1))
    lip_x = sum((j * (j + 1) * (j + 2) / 3.0) * b2[j] * r**j for j in range(J + 1))
    for m in range(3, nH + 1, 2):
        wm = dc[m] * math.exp((t / 4) * math.log(m)**2) * m ** (-astar)
        Pm, rho, Jm = P(m)
        F -= wm * np.abs(Pm)
        lip_th += wm * sum(j * (j + 1) * b2[j] * rho**j for j in range(Jm + 1))
        lip_x += wm * sum((j * (j + 1) * (j + 2) / 3.0) * b2[j] * rho**j for j in range(Jm + 1))
    i, k = np.unravel_index(np.argmin(F), F.shape)
    safety = lip_th * (math.pi / nth) + lip_x * (1.0 / (nx - 1))
    return float(F.min() - safety), float(x[i, 0]), float(th[0, k]), safety, r

def margin_H(C, T, y, dc, A, detail=False, hcut=4.0):
    s1, s0 = (1 + y) / 2, (1 - y) / 2
    QT = C.Q * T
    nH = max(3, int(QT * math.exp(-hcut)))
    n = np.arange(1, A + 1, dtype=np.float64); logn = np.log(n)
    dd = dc[1:A + 1].astype(np.float64)
    lM1 = tb.logM1_low(C, s1, T)
    bA, lRlA, etaA, lMA = tb.per_n(C, s1, T, logn, s1)
    small = n <= nH
    # n <= nH: |E_n - main_n| + |A_n - E_n| <= eta_n M_n + Rleft_n
    errs_small = dd[small] * (etaA[small] * np.exp(lMA[small] - lM1) + np.exp(lRlA[small] - lM1))
    termsA = dd[~small] * np.exp(np.clip(bA[~small] - lM1, -745, 700))
    bB = tb.per_n(C, s0, T, logn, s1)[0]
    termsB = dd * np.exp(np.clip(bB - lM1, -745, 700))
    tA, decA, _ = tb.tail_part(C, s1, T, A, s1)
    tB, decB, _ = tb.tail_part(C, s0, T, A, s1)
    TA, TB = math.exp(tA - lM1), math.exp(tB - lM1)
    mF, xw, thw, saf, r = minF(C, T, y, dc, nH)
    # |main_1| = M_1 >= M1_low; the bracket below is relative to M1_low, main sum lower bound mF (needs mF > 0)
    mg = mF - float(errs_small.sum()) - float(termsA.sum()) - float(termsB.sum()) - TA - TB
    if not detail:
        return mg
    return dict(margin=mg, ell=math.log(QT), nH=nH, minF=mF, worst_x2=xw, worst_theta=thw, grid_safety=saf, r2=r,
                small_errs=float(errs_small.sum()), SA_rest=float(termsA.sum()), SB=float(termsB.sum()),
                tailA=TA, tailB=TB, tail_dec=(decA and decB))

def find_T0_H(C, y, dc, A, lo=4000.0, hi=4e6, tol=1.002):
    if margin_H(C, hi, y, dc, A) <= 0:
        return None
    if margin_H(C, lo, y, dc, A) > 0:
        return lo
    while hi / lo > tol:
        mid = math.sqrt(lo * hi)
        if margin_H(C, mid, y, dc, A) > 0:
            hi = mid
        else:
            lo = mid
    return hi

if __name__ == "__main__":
    A = int(2e6); dc = divisor_counts(A)
    mode = sys.argv[1]
    if mode == "probe":
        C = tb.Case(2, 11, 0.40, 0.3)
        for T in [6000, 10000, 15000, 25000]:
            r = margin_H(C, T, 0.374, dc, A, detail=True)
            print(json.dumps({k: (float(v) if not isinstance(v, (bool, tuple, int)) else v) for k, v in r.items()}), flush=True)
    if mode == "x0":
        for (k, N) in [(2, 11), (12, 1)]:
            for t in [0.38, 0.40, 0.42]:
                C = tb.Case(k, N, t, 0.3)
                T0 = find_T0_H(C, 0.374, dc, A)
                print(json.dumps(dict(k=k, N=N, t=t, y1=0.374, T0=T0, X0=None if T0 is None else 2 * T0,
                                      ell=None if T0 is None else math.log(C.Q * T0))), flush=True)
