import math, json, sys, time
from tail_bound import divisor_counts
import tail_bound2 as tb
A = int(2e6)
dc = divisor_counts(A)
res = []
ylist = [float(v) for v in sys.argv[1].split(",")]
for (k, N) in [(2, 11), (12, 1)]:
    for t in [0.38, 0.40, 0.42]:
        for y1 in ylist:
            C = tb.Case(k, N, t, 0.3)
            T0 = tb.find_T0(C, y1, dc, A, lo=4000.0, hi=2e7, tol=1.002)
            ell = None if T0 is None else math.log(C.Q * T0)
            print(json.dumps(dict(k=k, N=N, t=t, y1=y1, y2=round(math.sqrt(1-2*t),6), T0=T0, X0=None if T0 is None else 2*T0, ell=ell)), flush=True)
