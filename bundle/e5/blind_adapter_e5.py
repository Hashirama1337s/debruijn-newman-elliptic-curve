"""blind_adapter_e5.py -- BAR-E5 adapter (written after the seals 44115d1905 / 88257d677c, under the sealed rule: key mapping and
string parsing only). ec-dbn-boxblind RESULTS.json -> e5/blind_norm.json. Box: x in [x0, x0+1] -> T in [x0/2, (x0+1)/2]; the
seat's worst y-subbox (exact rationals -> decimal strings); rel = its rel_lower string; shares at x = 5000 from
error_pieces_x5000_worst.rel with ERR_M->errM, MID_A->MA, MID_M->MM, rho_MID_B->MB, E_A->EA, rho_E_B->EB."""
import json, sys
from fractions import Fraction
src = sys.argv[1]
d = json.load(open(src))
def dec(s):
    f = Fraction(s)
    for k in range(0, 30):
        g = f * 10 ** k
        if g.denominator == 1:
            n = g.numerator; s2 = str(abs(n)).rjust(k + 1, "0")
            return ("-" if n < 0 else "") + (s2[:len(s2) - k] + ("." + s2[len(s2) - k:] if k else ""))
    raise ValueError(s)
MAP = {"ERR_M": "errM", "MID_A": "MA", "MID_M": "MM", "rho_MID_B": "MB", "E_A": "EA", "rho_E_B": "EB"}
out = []
for x0, b in d["boxes"].items():
    T0, T1 = b["T_box"]
    w = b["worst"]
    row = {"T_lo": dec(T0), "T_hi": dec(T1), "y_lo": dec(w["y_lo"]), "y_hi": dec(w["y_hi"]), "rel": w["rel_lower"], "x0": x0}
    ep = d["error_pieces_x5000_worst"]
    if x0 == "5000" and ep["subbox"]["j"] == w["j"]:
        row["shares"] = {MAP[k]: v for k, v in ep["rel"].items() if k in MAP}
    out.append(row)
json.dump({"source": src, "boxes": out}, open("blind_norm.json", "w"), indent=1)
print("adapted %d boxes" % len(out), [(r["x0"], r["T_lo"], r["T_hi"], r["y_lo"], r["y_hi"], r["rel"]) for r in out][:3])
