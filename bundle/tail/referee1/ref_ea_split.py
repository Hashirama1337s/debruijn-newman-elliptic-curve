"""Referee: split the code's E_A (n > N1) at the point box into exact terms (N1 < n <= N) and the Step-6 tail (n > N),
and compare the tail with a direct float sum over N < n <= 2e6 of the exact truncated Gaussians."""
import sys, math
sys.path.insert(0, r"<LAB>/tail")
import numpy as np
import tail_ec as te
from flint import arb

T, y = 2500.3, 0.3771
t = arb(19) / 50
eps = arb(1) / 5
Ta, ya = arb(T), arb(y)
c = ((1 / Ta ** 2 + te.PI / Ta) / 8).upper()
a = 1 / (4 * t) - c
x2 = (1 + ya) / 2 + te.MU
re2, im2 = te.psi_re_im(x2, Ta)
re_alpha = -(te.LOGQ + re2) / 2
vA = ya - 1 - 2 * eps
cfg = te.Cfg(N1=768, P=(2, 3, 5), kind="deformed", mid="afe", glue=True, A=3.0, X=1.0, Tmin=1500.0)
EA_all = te._EA_rest(cfg, a, re_alpha, vA, ya, t, eps, 769)
cfgN = te.Cfg(N=20000, N1=768, P=(2, 3, 5), kind="deformed", mid="afe", glue=True, A=3.0, X=1.0, Tmin=1500.0)
# exact-terms part only: re-run the loop part of _EA_rest
EAex = arb(0)
for n in range(769, 20001):
    an = int(te.A_N[n])
    if not an:
        continue
    ln = arb(n).log()
    bn = re_alpha + ln / 2
    full = te.Fm(a, bn, t)
    tg = te.ltan(a, bn, vA, t)
    val = full.upper() if tg is None else (full.upper() if full.upper() < tg.upper() else tg.upper())
    EAex += arb(abs(an)) * (-(te.HALF + (1 + ya) / 2) * ln).exp() * val
sig_dn = math.nextafter(1.2, -math.inf)
B1e = te.B_upper(sig_dn)
part = te.partial(sig_dn, 20000)
print("E_A total (code) %s ; exact terms 769..20000 %s ; tail %s" % (EA_all.str(8), EAex.str(8), (EA_all - EAex).str(8)))
print("B_upper(1.2-) %s  partial(1.2-, 20000) %s  rest %s" % (B1e.str(10), part.str(10), (B1e - part).str(10)))
# direct float: sum_{20000 < n <= 2e6} |lambda_n| n^{-1.2}  and the exact truncated-Gaussian tail
an = te.A_N.astype(np.float64)
n = np.arange(1, len(an), dtype=np.float64)
absl = np.abs(an[1:]) / np.sqrt(n)
mask = n > 20000
print("float sum_{20000<n<=2e6} |lambda_n| n^-1.2 = %.6f" % float(np.sum(absl[mask] * n[mask] ** -1.2)))
af, raf, vAf = float(a.mid()), float(re_alpha.mid()), float(vA.mid())
W = 1 / math.sqrt(4 * math.pi * 0.38)
b = raf + np.log(n) / 2
from math import erfc, sqrt, pi, exp
sa = sqrt(af)
tailexact = 0.0
for i in np.nonzero(mask & (an[1:] != 0))[0]:
    bb = b[i]
    tailexact += absl[i] * n[i] ** (-(1 + y) / 2) * W * sqrt(pi / af) * exp(bb * bb / (4 * af)) * erfc(-sa * (vAf - bb / (2 * af))) / 2
print("float exact tail 20000<n<=2e6 = %.6f ; code tail = %s" % (tailexact, (EA_all - EAex).str(6)))
