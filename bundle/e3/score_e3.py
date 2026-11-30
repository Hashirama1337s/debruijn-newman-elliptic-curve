"""score_e3.py -- sealed scorer of BAR-E3-HIGHX (11.2.a.a, t = 19/50, box [4996, 5000] x [-1/2, 1/2], z-scale).
Reads the PARI prediction pred_e3v3_1..14.txt and pred_e3v3_17.txt (sealed with the bar), lab_H_5000_half.json (lab value for the instrument check,
sealed), wind_high_e3.json (certified winding), refuse_e3.log and the absence of refuse_e3.json (refusal walk)."""
import json, os, math
from decimal import Decimal, getcontext
getcontext().prec = 60
D = os.path.dirname(os.path.abspath(__file__))
pts = []
for k in range(1, 15):
    for l in open(os.path.join(D, "pred_e3v3_%d.txt" % k)):
        if not l.strip():
            continue
        x, v = l.split(None, 1)
        num, den = (x.split("/") + ["1"])[:2]
        pts.append((Decimal(num) / Decimal(den), Decimal(v.replace(" ", "").strip())))
pts.sort()
xs = [p[0] for p in pts]
assert len(pts) == 41 and xs[0] == 4996 and xs[-1] == 5000, "PARI grid incomplete"
assert all(v != 0 for _, v in pts), "a PARI grid value is exactly zero (unresolved)"
br = [(pts[i][0], pts[i + 1][0]) for i in range(40) if (pts[i][1] > 0) != (pts[i + 1][1] > 0)]
n_pari = len(br)
print("PARI: %d sign changes on [4996, 5000], brackets %s" % (n_pari, [(str(a), str(b)) for a, b in br]))
items = {}
chk = [l for l in open(os.path.join(D, "pred_e3v3_17.txt")) if l.startswith("CHECK")][0].split(None, 3)[3]
lab = json.load(open(os.path.join(D, "lab_H_5000_half.json")))
# PARI prints "a + b*I"; parse real and imaginary parts
s = chk.replace(" ", "").replace("*I", "")
j = max(s.rfind("+", 1), s.rfind("-", 1))
while s[j - 1] in "Ee":
    j = max(s.rfind("+", 1, j), s.rfind("-", 1, j))
pre, pim = Decimal(s[:j]), Decimal(s[j:])
lre, lim = Decimal(lab["re"]), Decimal(lab["im"])
rel = ((pre - lre) ** 2 + (pim - lim) ** 2).sqrt() / (lre ** 2 + lim ** 2).sqrt()
print("P0 instrument check at 5000 + i/2: PARI %s %s, lab %s %s, relative difference %.3e (bar: <= 1e-15)" % (pre, pim, lre, lim, rel))
items["P0_instrument_check"] = rel <= Decimal("1e-15")
W = json.load(open(os.path.join(D, "wind_high_e3.json")))
a = float(Decimal(W["argsum"]) / Decimal(2 * math.pi))
n = round(a)
print("P1 certified winding %d (argsum/2pi = %.12f, radius/2pi %.2e), PARI count %d" % (n, a, W["argrad"] / (2 * math.pi), n_pari))
items["P1_winding_eq_PARI"] = (n == n_pari)
items["P2_resolved"] = abs(a - n) < 0.1 and W["argrad"] / (2 * math.pi) < 0.1
log = open(os.path.join(D, "refuse_e3.log")).read()
items["P3_refusal"] = ("cannot certify step" in log) and not os.path.exists(os.path.join(D, "refuse_e3.json"))
print("P3 refusal walk: 'cannot certify step' in log: %s; no JSON: %s" % ("cannot certify step" in log, not os.path.exists(os.path.join(D, "refuse_e3.json"))))
end_signs = (pts[0][1] > 0, pts[-1][1] > 0)
items["P4_parity"] = ((n_pari % 2 == 1) == (end_signs[0] != end_signs[1]))
for k, v in items.items():
    print("  %-24s %s" % (k, "HOLDS" if v else "FAILED"))
verdict = "HOLDS" if all(items.values()) else "FAILED"
json.dump({"items": {k: bool(v) for k, v in items.items()}, "n_pari": n_pari, "winding": n, "rel_check": float(rel),
           "verdict": verdict, "expected_false": []}, open(os.path.join(D, "score_e3.json"), "w"), indent=1)
print("BAR-E3 =>", verdict)
