# Referee script (cross-derivation). Runs B's own library tail_bound2.py (read-only import).
# Margin budget at the common box and per-n bounds for small n, plus replication of B's headline at x = 124000.
import sys, json, math
sys.path.insert(0, "<SEATS>/ec-dbn-twin")
import numpy as np
from tail_bound import divisor_counts
import tail_bound2 as tb

A = int(2e6)
dc = divisor_counts(A)
C = tb.Case(2, 11, 0.38, 0.3)
out = {}
for x in [float(v) for v in sys.argv[1].split(",")]:
    T = x / 2
    y = 0.374
    s1, s0 = (1 + y) / 2, (1 - y) / 2
    det = tb.margin(C, T, y, dc, A, detail=True)
    rec = {k: (float(v) if not isinstance(v, (bool, tuple)) else v) for k, v in det.items()}
    lM1 = tb.logM1_low(C, s1, T)
    ns = np.arange(1, 13, dtype=float)
    logn = np.log(ns)
    bA, lRlA, etaA, lMA = tb.per_n(C, s1, T, logn, s1)
    bB, lRlB, etaB, lMB = tb.per_n(C, s0, T, logn, s1)
    rec["lM1_low"] = lM1
    rec["perA"] = [dict(n=int(n), b_over_M1=float(math.exp(bA[i] - lM1)), Mbar_over_M1=float(math.exp(lMA[i] - lM1)),
                        eta=float(etaA[i]) if np.ndim(etaA) else float(etaA), rem_left_over_M1=float(math.exp(lRlA[i] - lM1)))
                   for i, n in enumerate(ns)]
    rec["perB"] = [dict(n=int(n), b_over_M1=float(math.exp(bB[i] - lM1)), Mbar_over_M1=float(math.exp(lMB[i] - lM1)))
                   for i, n in enumerate(ns)]
    # Deligne-weighted partial sums split by n range (where the budget is spent)
    nn = np.arange(1, A + 1, dtype=float)
    bAll = tb.per_n(C, s1, T, np.log(nn), s1)[0]
    bBll = tb.per_n(C, s0, T, np.log(nn), s1)[0]
    tA = dc[1:A + 1] * np.exp(np.clip(bAll - lM1, -745, 700))
    tB = dc[1:A + 1] * np.exp(np.clip(bBll - lM1, -745, 700))
    cuts = [1, 2, 10, 100, 1000, 10000, 100000, A]
    rec["SA_by_range"] = {f"{cuts[i]+1}-{cuts[i+1]}": float(tA[cuts[i]:cuts[i + 1]].sum()) for i in range(len(cuts) - 1)}
    rec["SB_by_range"] = {f"{cuts[i]}-{cuts[i+1]}": float(tB[(cuts[i] - 1 if i == 0 else cuts[i]):cuts[i + 1]].sum()) for i in range(len(cuts) - 1)}
    out[str(x)] = rec
    print(json.dumps({str(x): rec}), flush=True)
