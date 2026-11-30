"""verdict_e2a.py -- sealed scorer of BAR-E2-MAIN-amend1. Reads e2/run/combine_a.json (cert_combine_e2a.py on the existing
main-run outputs) and e2/negtest_a.json (negtests_e2a.py)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(D, "run", "combine_a.json")))
N = json.load(open(os.path.join(D, "negtest_a.json")))
print("combiner (amend1) checks:", C["checks"], " ecdbn_form:", C["ecdbn_form"])
for f in C["fails"]:
    print("  FAIL-CHECK", f)
items = {"A1_combine_holds_with_paths_and_form": bool(C["holds"] and C["checks"]["paths"] and C["checks"]["form"]
                                                      and C["ecdbn_form"] == "11a" and C["pieces"] == 50),
         "A2_same_numbers_as_sealed_run": C["argsum_total"].startswith("1.50582207193188602251480403897471384860")
                                          and abs(C["argrad_total"] - 6.338764532343157e-07) < 1e-15 and C["points"] == 73995}
for k, v in N["tests"].items():
    print("  negtest %s: holds=%s target=%s target_failed=%s as_required=%s" % (k, v["holds"], v["target"], v["target_failed"], v["as_required"]))
items["A3_negtests_N0_to_N7"] = bool(N["all_as_required"] and set(N["tests"]) == {"N0", "N1", "N2", "N3", "N4", "N5", "N6", "N7"})
for k, v in items.items():
    print("  %-40s %s" % (k, "HOLDS" if v else "FAILED"))
verdict = "HOLDS" if all(items.values()) else "FAILED"
json.dump({"items": items, "verdict": verdict, "expected_false": []}, open(os.path.join(D, "verdict_e2a.json"), "w"), indent=1)
print("BAR-E2-amend1 =>", verdict)
