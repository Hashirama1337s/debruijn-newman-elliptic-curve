"""xcheck_eval.py -- BAR-E4-XCHECK instrument: lab ball enclosures of H_t(z) for 11.2.a.a at the REPLICATOR-SPEC points,
from cert/cert_core_ec.py (pinned), in the readout normalisation of REPLICATOR-SPEC.md:
    Hrep_t(z) = int e^{t u^2} Phi(u) e^{izu} du,  Phi(u) = 2 e^{2u} f(i e^{2u}/sqrt11),  f = eta(z)^2 eta(11z)^2,
which is exactly what Block.evaluate returns times e^{x theta_mid} (Hrep_0(z) = Lambda_PARI(1+iz/2)/2, checked 11-29).
Block choice as the walker: xb = first of [25, 50, 100, 150, ...] >= x, ymax = 1/2, c = 30.
Usage: python xcheck_eval.py <out.json> [--null]
  --null : NULL arm of BAR-E4: f(tau) is replaced by f(tau) + q^2 (q = e^{2 pi i tau}), i.e. a_2 = -2 -> -1.
"""
import sys, os, json, time, hashlib, math
HERE = os.path.dirname(os.path.abspath(__file__))
CERT = os.path.join(HERE, "..", "cert")
sys.path.insert(0, CERT)
os.environ["ECDBN_FORM"] = "11a"
import cert_core_ec as cc
from cert_core_ec import *

out_path = sys.argv[1]
NULL = "--null" in sys.argv
if NULL:
    _f = cc.f23
    def f_null(tau):
        q2 = bexp(bmul(bmul(TWO_PI_I, ball(2)), tau))
        return badd(_f(tau), q2)
    cc.f23 = f_null          # Phi looks f23 up in the module namespace at call time

POINTS = [  # (tnum, tden, x, y) -- REPLICATOR-SPEC.md "Required outputs" item 1, in its order
    (19, 50, "10", "0.2"), (19, 50, "100", "0.374"), (19, 50, "800", "0.5"), (19, 50, "3000", "0.374"),
    (19, 50, "6000", "0.49"), (19, 50, "9000", "0.374"), (19, 50, "9000", "0.5"),
    (0, 1, "12.7", "0.1"), (0, 1, "50", "0.3"), (21, 50, "100", "0.374")]
XB = [25, 50] + list(range(100, 200001, 50))

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

res = {"instrument_sha256": {"cert_core_ec.py": sha(os.path.join(CERT, "cert_core_ec.py")),
                             "xcheck_eval.py": sha(os.path.abspath(__file__))},
       "null_a2": NULL, "points": []}
blocks = {}
t0 = time.time()
for (tn, td, xs, ys) in POINTS:
    x = float(xs)
    xb = next(b for b in XB if b >= x)
    key = (tn, td, xb)
    if key not in blocks:
        blocks.clear()
        tb = time.time()
        blocks[key] = Block(tn, td, xb, 0.5, c=30.0)
        print("BUILD t=%d/%d xb=%d nodes=%d %.1fs" % (tn, td, xb, blocks[key].n_nodes, time.time() - tb), flush=True)
    b = blocks[key]
    zx, zy = mpfr(xs), mpfr(ys)
    z = (mpc(zx, zy), EPS * 4 * (1 + abs(x) + abs(float(ys))))
    o = b.evaluate(z)[0]
    scale = gmpy2.exp(zx * b.theta[0].real)
    H = o[0] / scale
    rad = mpfr(o[1]) / scale
    rad = rad * (1 + mpfr(2) ** -40) + 16 * mpfr(EPS) * abs(H)      # division / scale rounding, generous
    rel = rad / abs(H)
    res["points"].append({"t": "%d/%d" % (tn, td), "x": xs, "y": ys,
                          "re": str(H.real), "im": str(H.imag),
                          "rad": str(rad), "rel_rad": "%.3e" % float(rel)})
    print("t=%d/%d z=%s+%si  rel_rad %.3e  (%.0fs)" % (tn, td, xs, ys, float(rel), time.time() - t0), flush=True)
res["secs"] = time.time() - t0
json.dump(res, open(out_path, "w"), indent=1)
print("DONE xcheck_eval", "NULL" if NULL else "HONEST", out_path)
