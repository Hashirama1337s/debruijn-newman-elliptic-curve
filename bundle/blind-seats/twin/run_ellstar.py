import math, json
from tail_bound import divisor_counts
import tail_bound2 as tb
A = int(2e6); dc = divisor_counts(A)
for t in [0.38, 0.40, 0.42]:
    for y1 in [0.2, 0.3, 0.35, 0.374]:
        if y1 > math.sqrt(1 - 2 * t): continue
        C = tb.Case(2, 11, t, 0.3)
        T0 = tb.find_T0(C, y1, dc, A, lo=4000.0, hi=2e8, tol=1.003)
        ell = None if T0 is None else math.log(C.Q * T0)
        print(json.dumps(dict(t=t, y1=y1, ellstar=ell, X0_N11=None if T0 is None else 2*T0,
              X0_N1=None if ell is None else 4*math.pi*math.exp(ell))), flush=True)
