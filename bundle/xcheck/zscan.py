"""zscan.py -- PRE-SEAL prediction for BAR-E4 (lead's own evaluator, NOT certified as a count): sign changes of
H_{19/50}(x) (real on the real axis) for 11.2.a.a on a grid. Usage: python zscan.py <x0> <x1> <step> <out.json>"""
import sys, os, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "cert"))
os.environ["ECDBN_FORM"] = "11a"
from cert_core_ec import *
from gmpy2 import mpq
x0, x1, st, outp = mpq(sys.argv[1]), mpq(sys.argv[2]), mpq(sys.argv[3]), sys.argv[4]
XB = [25, 50] + list(range(100, 200001, 50))
blocks = {}
vals = []
x = x0
t0 = time.time()
while x <= x1:
    xb = next(b for b in XB if b >= float(x))
    if xb not in blocks:
        blocks.clear(); blocks[xb] = Block(19, 50, xb, 0.5, c=30.0)
    b = blocks[xb]
    o = b.evaluate((mpc(mpfr(x), 0), EPS * 4 * (1 + float(x))))[0]
    re, im, r = o[0].real, o[0].imag, o[1]
    certain = abs(re) > r
    vals.append((float(x), 1 if re > 0 else -1, bool(certain), float(abs(im) / abs(o[0]))))
    x += st
ch = [(vals[i][0], vals[i + 1][0]) for i in range(len(vals) - 1) if vals[i][1] != vals[i + 1][1]]
res = {"range": [str(x0), str(x1)], "step": str(st), "sign_changes": len(ch), "brackets": ch,
       "all_signs_certain": all(v[2] for v in vals), "max_rel_imag": max(v[3] for v in vals),
       "min_edge_distance": min([min(a - float(x0), float(x1) - c) for a, c in ch] or [None]) if ch else None,
       "secs": time.time() - t0}
json.dump(res, open(outp, "w"), indent=1)
print(json.dumps(res))
