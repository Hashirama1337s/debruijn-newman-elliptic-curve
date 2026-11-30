"""verdict_e2.py -- sealed scorer of BAR-E2-MAIN (11.2.a.a, t = 19/50, rectangle [0, 5000] x [374/1000, 1/2], z-scale).
Reads: e2/run/combine.json (cert_combine_e2.py on the main run), e2/negtest_main.json (negtests_e2.py on copies of the main
run), e2/low/wind_low_e2.json (low positive control), e0/verdict_e0.json (projection for the descriptive P7)."""
import json, os, math
D = os.path.dirname(os.path.abspath(__file__))
R = lambda *p: json.load(open(os.path.join(D, *p)))
items = {}
C = R("run", "combine.json")
print("combiner checks:", C["checks"])
for f in C["fails"]:
    print("  FAIL-CHECK", f)
items["P1_walks_done"] = bool(C["checks"]["walks"] and C["checks"]["logs"] and C["pieces"] == 50)
items["P2_winding_zero"] = bool(C["checks"]["winding"])
items["P3_coverage_exact"] = bool(C["checks"]["coverage"])
items["P4_checkpoint_chains_and_params"] = bool(C["checks"]["chains"] and C["checks"]["params"])
print("P2: argsum total %s, radius %.3e, |A| + R < pi: %s" % (C["argsum_total"], C["argrad_total"], C["checks"]["winding"]))
W = R("low", "wind_low_e2.json")
a = float(W["argsum"]) / (2 * math.pi)
n = round(a)
items["P5_low_control_winding_1"] = (n == 1 and abs(a - n) < 0.1 and W["argrad"] / (2 * math.pi) < 0.1 and W["t"] == "19/50")
print("P5: low box winding %d (frac %.2e), blind count 1 (BAR-E4)" % (n, abs(a - n)))
N = R("negtest_main.json")
for k, v in N["tests"].items():
    print("  negtest %s: holds=%s target=%s target_failed=%s as_required=%s" % (k, v["holds"], v["target"], v["target_failed"], v["as_required"]))
items["P6_negative_tests"] = bool(N["all_as_required"] and set(N["tests"]) == {"N0", "N1", "N2", "N3", "N4", "N5", "N6"})
secs = 0.0
for l in open(os.path.join(D, "pieces_e2.txt")):
    if l.strip():
        secs += float(json.load(open(os.path.join(D, "run", l.split("\t")[0] + ".json")))["secs"])
proj = R("..", "e0", "verdict_e0.json")["projected_core_hours"]
ch = secs / 3600
p7 = 0.6 * proj <= ch <= 1.6 * proj
print("P7 (descriptive band, does not enter the verdict): %.2f core-hours vs projection %.2f -> %s" % (ch, proj, "IN BAND" if p7 else "MISS"))
for k, v in items.items():
    print("  %-36s %s" % (k, "HOLDS" if v else "FAILED"))
verdict = "HOLDS" if all(items.values()) else "FAILED"
json.dump({"items": items, "core_hours": ch, "projection": proj, "P7_in_band": p7, "verdict": verdict, "expected_false": []},
          open(os.path.join(D, "verdict_e2.json"), "w"), indent=1)
print("BAR-E2 =>", verdict)
