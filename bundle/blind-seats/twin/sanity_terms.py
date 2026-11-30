# Sanity check at x = 83,000 (k=2, N=11, t=0.40, y=0.374): direct quadrature of |E_n(sigma1)|/|E_1(sigma1)| for small n
# versus the per-term bound b_n/M1_low used in the margin; and the actual size of the leading term.
import math, json
import numpy as np, mpmath as mp
import tail_bound2 as tb
mp.mp.dps = 30
k, N, t, y, x = 2, 11, 0.40, 0.374, 83000.0
T = x / 2; Q = mp.sqrt(N) / (2 * mp.pi); kap = mp.mpf(k - 1) / 2; s1 = mp.mpf(1 + y) / 2
C = tb.Case(k, N, t, 0.3)
w = s1 + kap + 1j * T
def E(n):
    ref = (s1 + 1j * T) * mp.log(Q) + mp.loggamma(w)
    f = lambda s: mp.exp(-(s - s1)**2 / t + (s + 1j * T) * mp.log(Q) + mp.loggamma(s + 1j * T + kap) - (s + 1j * T) * mp.log(n) - ref)
    mu = t * mp.re(mp.log(Q * w / n)) / 2
    return mp.quad(f, [s1 - 8, s1 + mu - 3, s1 + mu, s1 + mu + 3, s1 + mu + 8]) / mp.sqrt(mp.pi * t)
E1 = E(1)
lM1 = tb.logM1_low(C, float(s1), T)
logn = np.log(np.arange(1, 11, dtype=float))
bA = tb.per_n(C, float(s1), T, logn, float(s1))[0]
rows = []
for n in range(2, 11):
    En = E(n)
    rows.append(dict(n=n, true_ratio=float(abs(En) / abs(E1)), bound_ratio=float(math.exp(bA[n - 1] - lM1))))
lead_log10 = float((mp.log(abs(E1)) + mp.re(ref := (s1 + 1j * T) * mp.log(Q) + mp.loggamma(w))) / mp.log(10))
print(json.dumps(dict(x=x, log10_abs_E1=lead_log10, rows=rows)))
