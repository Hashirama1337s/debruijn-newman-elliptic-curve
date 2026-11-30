"""ctl_nulls.py -- nulls and an independent constant check for TAIL-LEMMA-EC (instrument checks, NOT the certificate).

N1 (BAR-E1 P5, strict catch): locate a real zero of H_{19/50} near x = 5000 with the independent eta evaluator
    (sign change of the real function H_t(x), x real), then the lemma on the box [x_a/2, x_b/2] x [0, 0.01] must
    return MARGIN <= 0 (or no bound). A positive margin there would certify a box that contains a zero: FAIL.
N2 (BAR-E1 P6, mollifier null): with the plain mollifier, replacing lambda_2 = -sqrt2 by +sqrt2 in the p = 2 factor
    (kind 'wrong2') must LOWER the margin by >= 0.05 at x in {5000, 10000}, y in [0.374, 0.381] (any mollifier is
    valid, so this only shows that the gain really comes from the Euler factor at 2).
N3 (J_c cross-check): the rigorous upper Riemann sums J_c of tail_ec.J_upper against an independent mpmath quadrature
    of the same integral: J_upper >= quad and within 2%.
"""
import sys, os, time, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "cert")))
import tail_ec as te
import mpmath as mp

ok = True
# ---- N3 ----
mp.mp.dps = 30
A, Tmin = 3.0, 1500.0
worst = 0.0
for c in [-1.0, -0.25, 0.1, 0.5, 2.0, 8.0]:
    J = float(te.J_upper(c, A, Tmin).mid())
    eta = (abs(c) + 1.7) / Tmin ** 2
    dl = (abs(c) + 1.7) / Tmin
    f = lambda u: mp.exp(-(1 / A ** 2 - eta) * u * u + dl * u) / mp.sqrt(c * c + u * u)
    Q = float(mp.quad(f, [0, abs(c), 1, 5, 40, mp.inf]) / mp.pi)
    rel = J / Q - 1
    worst = max(worst, rel)
    print("N3 c=%+.2f  J_upper %.6f  quad %.6f  J/quad - 1 = %+.4f %s" % (c, J, Q, rel, "OK" if 0 <= rel < 0.02 else "CHECK"),
          flush=True)
    ok &= 0 <= rel < 0.02
# ---- N2 ----
for x in (5000.0, 10000.0):
    T = x / 2
    Thi = T * (1 + 1 / 4096)
    out = {}
    for kind in ("plain", "wrong2"):
        cfg = te.Cfg(N1=768, P=(2, 3, 5), kind=kind, mid="afe", glue=True, A=3.0, X=1.0, Tmin=1500.0)
        mw = te.mid_weights(cfg, te.ival(T, Thi))
        m, d = te.box_margin(T, Thi, 0.374, 0.374 + 0.116 / 16, cfg, mw=mw, detail=True)
        out[kind] = float(d["rel"].mid()) if m is not None else -9.0
    drop = out["plain"] - out["wrong2"]
    print("N2 x=%g  margin plain %+.4f  wrong lambda_2 %+.4f  drop %.4f  %s" % (
        x, out["plain"], out["wrong2"], drop, "OK (>= 0.05)" if drop >= 0.05 else "FAIL"), flush=True)
    ok &= drop >= 0.05
# ---- N1 ----
import gmpy2
from gmpy2 import mpc, mpfr
import cert_core_ec as cc
x0 = 5000.0
blk = cc.Block(19, 50, int(x0) + 6, 0.5, c=30.0)
prev = None
bracket = None
for k in range(0, 25):
    x = x0 + 0.25 * k
    z = (mpc(mpfr(str(x)), mpfr(0)), cc.EPS * 8 * (1 + x))
    o = blk.evaluate(z)
    H = o[0][0]
    rad = mpfr(o[0][1])
    re = H.real
    certain = abs(re) > rad
    if prev is not None and certain and prev[2] and (re > 0) != (prev[1] > 0):
        bracket = (prev[0], x)
        break
    prev = (x, re, certain)
if bracket is None:
    print("N1: no sign change found on [5000, 5006]  -> null not run", flush=True)
    ok = False
else:
    xa, xb = bracket
    cfg = te.Cfg(N1=768, P=(2, 3, 5), kind="deformed", mid="afe", glue=True, A=3.0, X=1.0, Tmin=1500.0)
    mw = te.mid_weights(cfg, te.ival(xa / 2, xb / 2))
    m, d = te.box_margin(xa / 2, xb / 2, 0.0, 0.01, cfg, mw=mw, detail=True)
    if m is None:
        verdict, val = "OK (no bound)", float("nan")
    else:
        val = float(m.upper().mid())
        verdict = "OK (margin <= 0)" if m.upper() <= 0 else "FAIL (certified a box containing a zero)"
    print("N1: certified sign change of H_t(x) in [%.2f, %.2f]; lemma on [x_a/2, x_b/2] x [0, 0.01]: margin upper end "
          "%.4g -> %s" % (xa, xb, val, verdict), flush=True)
    ok &= verdict.startswith("OK")
print("ALL PASS" if ok else "SOME FAIL")
