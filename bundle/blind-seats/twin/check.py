import math, json
import numpy as np, mpmath as mp
from tail_bound import divisor_counts
import tail_bound2 as tb
mp.mp.dps = 30
out = {}
# (a) Lemma G validation by direct quadrature of E_n(c0) = (pi t)^-1/2 int e^{-(s-c0)^2/t} Q^{s+iT} Gamma(s+iT+kap) n^{-s-iT} ds
def check_G(k, N, t, y, T, ns=(1, 2, 3, 5, 50)):
    Q = mp.sqrt(N) / (2 * mp.pi); kap = mp.mpf(k - 1) / 2
    rows = []
    for c0 in [(1 + y) / 2, (1 - y) / 2]:
        c0 = mp.mpf(c0)
        w = c0 + kap + 1j * T
        for n in ns:
            Ln = mp.log(Q * w / n)
            logmain = (c0 + 1j * T) * mp.log(Q) + mp.loggamma(w) - (c0 + 1j * T) * mp.log(n) + t * Ln**2 / 4
            f = lambda s: mp.exp(-(s - c0)**2 / t + (s + 1j * T) * mp.log(Q) + mp.loggamma(s + 1j * T + kap) - (s + 1j * T) * mp.log(n) - logmain)
            mu = t * mp.re(Ln) / 2
            val = mp.quad(f, [c0 - 8, c0 + mu - 3, c0 + mu, c0 + mu + 3, c0 + mu + 8]) / mp.sqrt(mp.pi * t)
            ratio_err = abs(val - 1)                       # |E_n - main_n| / |main_n|
            C = tb.Case(k, N, t, 0.3)
            eta = float(tb.eta_bound(C, float(c0), T, np.array([math.log(n)]))[0])
            rows.append(dict(c0=float(c0), n=n, rel_err=float(ratio_err), eta_bound=eta, ok=bool(ratio_err <= eta)))
    return rows
out["lemmaG_2_11_t040"] = check_G(2, 11, 0.40, 0.374, 40685.0)
out["lemmaG_12_1_t040"] = check_G(12, 1, 0.40, 0.374, 134773.0)
print(json.dumps(out["lemmaG_2_11_t040"]), flush=True)
print(json.dumps(out["lemmaG_12_1_t040"]), flush=True)
# (b) monotonicity in T and y; (c) sanity check at x = 1.02 X0
A = int(2e6); dc = divisor_counts(A)
for (k, N, t, T0) in [(2, 11, 0.40, 40684.90367181226), (12, 1, 0.40, 134772.39586115937), (2, 11, 0.38, 60522.85997320364), (2, 11, 0.42, 28392.418069781557)]:
    C = tb.Case(k, N, t, 0.3)
    y1, y2 = 0.374, math.sqrt(1 - 2 * t)
    mT = [(round(f, 3), round(tb.margin(C, f * T0, y1, dc, A), 5)) for f in [1.0, 1.25, 1.5, 2.0, 3.0, 5.0, 10.0]]
    my = [(round(y, 4), round(tb.margin(C, T0, y, dc, A), 5)) for y in np.linspace(y1, y2, 4)]
    det = tb.margin(C, 1.02 * T0, y1, dc, A, detail=True)
    rec = dict(k=k, N=N, t=t, T0=T0, margin_vs_T=mT, margin_vs_y_at_T0=my,
               sanity_at_1p02X0={kk: (float(v) if not isinstance(v, (bool, tuple)) else v) for kk, v in det.items()})
    out[f"mono_{k}_{N}_{t}"] = rec
    print(json.dumps(rec), flush=True)
json.dump(out, open("check_results.json", "w"), indent=1)
