# assemble.py -- build RESULTS.json from part_main_*.json (+ convergence parts if present)
import json, os, math
from flint import arb, ctx
ctx.prec = 128
DIR = "<SEATS>/ec-dbn-boxblind/"
XS = [4000, 4500, 5000, 6000, 9000, 25000, 124000]

def low(s):          # lower endpoint of an arb string, rounded DOWN to 10 decimals
    v = arb(s).lower()
    return math.floor(float(v.mid()) * 1e10 - 1) / 1e10   # -1 ulp of the 10th decimal: safe side

def upp(s):          # upper endpoint, rounded UP to 4 significant digits
    v = float(arb(s).upper().mid())
    if v == 0:
        return 0.0
    e = math.floor(math.log10(abs(v))) - 5
    return math.ceil(v / 10 ** e + 1) * 10 ** e

res = {"object": "Theorem-T box margin MARGIN/main (rel) for 11.2.a.a, t0 = 19/50, unit x-boxes x in [x0, x0+1] "
                 "(T = x/2 in [x0/2, (x0+1)/2]), y in 16 equal sub-boxes of [374/1000, 49/100]",
       "rel_definition": "rel = 1 - ERR_upper / (e^{t Re alpha^2} LB_M)_lower, a certified lower bound of MARGIN/main",
       "rounding": "rel values rounded DOWN at the 10th decimal (string); error pieces rounded UP (6 significant digits)",
       "boxes": {}}
for x in XS:
    d = json.load(open(DIR + "part_main_%d.json" % x))
    subs = []
    for s in d["subboxes"]:
        subs.append({"j": s["j"], "y_lo": s["y_lo"], "y_hi": s["y_hi"], "rel_lower": "%.10f" % low(s["rel_lower"])})
    w = min(d["subboxes"], key=lambda s: float(arb(s["rel_lower"]).lower().mid()))
    res["boxes"][str(x)] = {"x_box": [str(x), str(x + 1)], "T_box": d["T_box"],
                            "worst": {"j": w["j"], "y_lo": w["y_lo"], "y_hi": w["y_hi"],
                                      "rel_lower": "%.10f" % low(w["rel_lower"])},
                            "subboxes": subs}
d = json.load(open(DIR + "part_main_5000.json"))
w = min(d["subboxes"], key=lambda s: float(arb(s["rel_lower"]).lower().mid()))
keys = ["ERR_M", "E_A", "MID_A", "MID_M", "rho_MID_B", "rho_E_B"]
res["error_pieces_x5000_worst"] = {
    "subbox": {"j": w["j"], "y_lo": w["y_lo"], "y_hi": w["y_hi"]},
    "normalisation": "absolute values are in units of |gamma(S0)| C_0 (i.e. relative to H_t/(C_0 gamma(S0))); "
                     "rel_* = piece / main_lower",
    "main_lower": "%.6f" % math.floor(float(arb(w["main_lower"]).lower().mid()) * 1e6) ,
    "exp_tRe_alpha2_lower": w["expmain_lower"], "LB_M_lower": w["LB_M"], "S_upper": w["S"], "sig": w["sig"],
    "rho_upper": w["rho_upper"],
    "abs": {k: "%.6g" % upp(w[k]) for k in keys + ["MID_B", "E_B", "ERR"]},
    "rel": {k: "%.6g" % upp(w["rel_pieces"][k]) for k in keys},
    "rel_lower": "%.10f" % low(w["rel_lower"]),
    "sub_tails": {"E_A_tail_n>2e6": w["EA_tail"], "E_B_tail_n>2e6": w["EB_tail"],
                  "Rankin_tail_MID_B(before rho)": w["rankin_tail_B"], "Rankin_tail_MID_A": w["rankin_tail_A"]},
}
res["error_pieces_x5000_worst"]["main_lower"] = "%.6f" % (math.floor(float(arb(w["main_lower"]).lower().mid()) * 1e6) / 1e6)
conv = {}
for f in sorted(os.listdir(DIR)):
    if f.startswith("part_") and not f.startswith("part_main_") and not f.startswith("part_probe"):
        c = json.load(open(DIR + f))
        conv[f] = {"x": c["x"], "prec": c["prec"], "du": c["du"], "R": c["R"], "cellw": c["cellw"],
                   "rel_lower": {str(s["j"]): "%.10f" % low(s["rel_lower"]) for s in c["subboxes"]}}
res["convergence_runs"] = conv
json.dump(res, open(DIR + "RESULTS.json", "w"), indent=1)
for x in XS:
    print(x, res["boxes"][str(x)]["worst"])
print(json.dumps(res["error_pieces_x5000_worst"], indent=1))
for f, c in conv.items():
    print(f, c["x"], c["prec"], c["du"], c["R"], c["cellw"], c["rel_lower"])
