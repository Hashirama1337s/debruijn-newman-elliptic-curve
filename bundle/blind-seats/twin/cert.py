# Certificate run at the REPORTED X0 (rounded up from the bisection value) for every case. Blind twin seat 2026-11-29.
# Prints the full error budget, side conditions, and log10 of the main term. Run via memcap.
import math, json, sys
import numpy as np
from tail_bound import divisor_counts
import tail_bound2 as tb, tail_bound_H as th
import tail_bound_H2  # noqa: F401  (installs the fast binned minF used for the Variant H numbers)

A = int(2e6); dc = divisor_counts(A)

def roundup(x, sig=3):
    e = 10 ** (int(math.floor(math.log10(x))) - sig + 1)
    return math.ceil(x / e) * e

def side_conditions(C, T, y):
    t = C.t; QT = C.Q * T
    s1, s0 = (1 + y) / 2, (1 - y) / 2
    # beta <= 0.03 - 1.125 t/T^2 on the evaluated range: largest |L| on the tail grid and largest |c|
    Lmax = abs(math.log(QT) - (math.log(A) + 90.0))
    cmax_r = (Lmax + math.sqrt(Lmax**2 + 8 * C.d2)) / (4 * C.d2)
    a_max = max(s1, s0) + cmax_r + C.kap
    beta_max = 1.5 * abs(a_max - 0.5) / T + 0.75 * t * Lmax / T
    # far B tail n > (QT)^2 evaluated at the strip top y2 (y-monotonicity of B terms fails only there)
    y2 = math.sqrt(1 - 2 * t)
    lM1 = tb.logM1_low(C, (1 + y) / 2, T)
    A2 = (QT) ** 2
    far = tb.tail_part(C, (1 - y2) / 2, T, A2, (1 + y2) / 2)[0]
    return dict(A_over_QT=A / QT, beta_max=beta_max, beta_ok=bool(beta_max <= 0.03 - 1.125 * t / T**2),
                farB_tail_at_y2=math.exp(far - lM1))

def log10_main(C, T, y):
    # log10 of R0 * M1_low = |main term| lower bound (absolute size of H_t's leading term)
    lR0 = 0.5 * math.log(2 * math.pi) + (C.kap - 0.5) * math.log(T) - math.pi * T / 2
    return (lR0 + tb.logM1_low(C, (1 + y) / 2, T)) / math.log(10)

res = []
base = [json.loads(l) for l in open("x0_y0374.jsonl") if l.startswith("{")]
for r in base:
    C = tb.Case(r["k"], r["N"], r["t"], 0.3)
    X0r = roundup(1.02 * r["X0"]); T = X0r / 2
    d = tb.margin(C, T, 0.374, dc, A, detail=True)
    out = dict(variant="Deligne", k=r["k"], N=r["N"], t=r["t"], y1=0.374, X0_bisect=r["X0"], X0_reported=X0r,
               log10_main=log10_main(C, T, 0.374),
               budget={k: (float(v) if not isinstance(v, (bool, tuple)) else v) for k, v in d.items()},
               side=side_conditions(C, T, 0.374))
    print(json.dumps(out), flush=True); res.append(out)
try:
    hlines = [json.loads(l) for l in open("x0H_y0374.jsonl") if l.startswith("{")]
except FileNotFoundError:
    hlines = []
for r in hlines:
    C = tb.Case(r["k"], r["N"], r["t"], 0.3)
    X0r = roundup(1.02 * r["X0"]); T = X0r / 2
    d = th.margin_H(C, T, 0.374, dc, A, detail=True, hcut=0.5)
    out = dict(variant="H(p=2)", k=r["k"], N=r["N"], t=r["t"], y1=0.374, X0_bisect=r["X0"], X0_reported=X0r,
               budget={k: (float(v) if not isinstance(v, (bool, tuple, int)) else v) for k, v in d.items()},
               side=side_conditions(C, T, 0.374))
    print(json.dumps(out), flush=True); res.append(out)
json.dump(res, open("cert_results.json", "w"), indent=1)
