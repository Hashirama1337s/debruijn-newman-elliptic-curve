"""blind_adapter.py -- BAR-E4 piece E4-e (written after the seal, under the sealed adapter rule): copy the blind seat's
RESULTS.json into the schema of verdict_e4.py. Key mapping and string parsing only:
  t, x, y: exact rationals ("1/5", "374/1000") -> terminating decimal strings;
  value_re / value_im: Arb strings "[mid +/- rad]" -> mid string and rad string (re_rad / im_rad, rectangle);
  count_low / count_high: zeros["[5,15]"]["count_sign_changes"], zeros["[8996,9000]"]["count_sign_changes"].
No arithmetic on values."""
import json, re, sys
from fractions import Fraction
src, dst = sys.argv[1], sys.argv[2]
d = json.load(open(src))

def dec(s):
    f = Fraction(s.strip())
    # exact terminating decimal (all spec values terminate)
    for digits in range(0, 41):
        g = f * 10 ** digits
        if g.denominator == 1:
            n = g.numerator
            s = str(abs(n)).rjust(digits + 1, "0")
            out = s[:len(s) - digits] + ("." + s[len(s) - digits:] if digits else "")
            return ("-" if n < 0 else "") + out
    raise ValueError("non-terminating " + s)

ARB = re.compile(r"^\[\s*([-+0-9.eE]+)\s*\+/-\s*([0-9.eE+-]+)\s*\]$")
pts = []
for p in d["points"]:
    mr, mi = ARB.match(p["value_re"].strip()), ARB.match(p["value_im"].strip())
    pts.append({"t": dec(p["t"]) if p["t"] in ("0",) else p["t"], "x": dec(p["x"]), "y": dec(p["y"]),
                "re": mr.group(1), "re_rad": mr.group(2), "im": mi.group(1), "im_rad": mi.group(2)})
for p in pts:            # t labels in the sealed schema: "19/50", "21/50", "0/1"
    if p["t"] == "0":
        p["t"] = "0/1"
z = d["zeros"]
out = {"source": src, "points": pts,
       "count_low": z["[5,15]"]["count_sign_changes"], "count_high": z["[8996,9000]"]["count_sign_changes"]}
json.dump(out, open(dst, "w"), indent=1)
print("adapted %d points; count_low %d count_high %d" % (len(pts), out["count_low"], out["count_high"]))
