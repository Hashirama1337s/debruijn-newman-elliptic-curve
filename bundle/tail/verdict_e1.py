"""verdict_e1.py -- sealed scorer of BAR-E1-TAIL (11.2.a.a, t = 19/50, y in [float(0.374), float(0.49)], z-scale).
Reads tail/e1/seg_XX.jsonl + .done.json (sweep_e1.py), tail/step10_ec_out.json, tail/e1/truth_out.txt (ctl_truth.py 5000,10000),
tail/e1/oracle_cmp.json (oracle_cmp_e1.py), tail/ctl_e1_out.json (ctl_e1.py). Prints every comparator and BAR-E1 => HOLDS/FAILED;
writes tail/e1/verdict_e1.json."""
import json, os, sys
D = os.path.dirname(os.path.abspath(__file__))
E = os.path.join(D, "e1")
SEGS = [(2500.0, 2750.0), (2750.0, 3125.0), (3125.0, 3750.0), (3750.0, 5000.0), (5000.0, 1e4), (1e4, 3e4), (3e4, 1e5),
        (1e5, 1e6), (1e6, 1e8), (1e8, 1e10), (1e10, 1e12)]
YE = [0.374 + (0.49 - 0.374) * j / 16 for j in range(17)]
YE[-1] = 0.49
PIN = {"tail_ec.py": "7885c596201bdff75b4672a5a59f1ad930f9a892886ac21049201d4d1dcae09c",
       "sweep_e1.py": "ed5c227b34c163eed718c0cfc88374ccdaaa9b5e44d219a815ff19241dfe74d7"}
items, notes = {}, []
# P1 sweep
p1, nbox, minrel, worst = True, 0, 9.0, None
assert SEGS[0][0] == 2500.0 and SEGS[-1][1] == 1e12 and all(SEGS[i][1] == SEGS[i + 1][0] for i in range(len(SEGS) - 1))
for i, (lo, hi) in enumerate(SEGS):
    pre = os.path.join(E, "seg_%02d" % (i + 1))
    try:
        L = [json.loads(l) for l in open(pre + ".jsonl") if l.strip()]
        done = json.load(open(pre + ".done.json"))
    except Exception as e:
        notes.append("seg %d missing: %s" % (i + 1, e)); p1 = False; continue
    ok = done.get("done") is True and len(L) == done.get("boxes") and len(L) > 0
    ok = ok and L[0]["T_lo"] == lo and L[-1]["T_hi"] == hi
    ok = ok and all(L[j]["T_hi"] == L[j + 1]["T_lo"] and L[j]["T_lo"] < L[j]["T_hi"] for j in range(len(L) - 1))
    for r in L:
        rel = [float(v) for v in r["rel_lower"]]
        good = (r["seg"] == [lo, hi] and r["nsub"] == 16 and r["y_edges"] == YE and len(rel) == 16 and min(rel) > 0
                and r["instrument_sha256"] == PIN)
        if not good:
            ok = False
        if min(rel) < minrel:
            minrel, worst = min(rel), (r["T_lo"], r["T_hi"])
    nbox += len(L)
    print("segment %2d [%g, %g]: %d T-boxes, chain/margins/hashes %s" % (i + 1, lo, hi, len(L), "OK" if ok else "FAIL"))
    p1 = p1 and ok
items["P1_sweep_2500_to_1e12_all_margins_positive"] = p1
print("P1: %d T-boxes x 16 y-subboxes; smallest subbox margin (lower end) %.9f on T-box %s" % (nbox, minrel, worst))
# P2 Step 10
s10 = json.load(open(os.path.join(D, "step10_ec_out.json")))
p2 = bool(s10.get("RESULT") is True and float(s10["P3_to_P7_sum_upper"]) < float(s10["one_minus_P1_P2_lower"]))
print("P2: Step 10 at T1 = 1e12: 1 - P1 - P2 >= %s > %s >= P3..P7 : %s" % (s10["one_minus_P1_P2_lower"], s10["P3_to_P7_sum_upper"], p2))
items["P2_step10"] = p2
# P3 truth control
tx = open(os.path.join(E, "truth_out.txt")).read()
nok = tx.count(": OK") + tx.count("   OK   ")
p3 = ("VIOLATION" not in tx) and nok >= 8
print("P3: truth control OK lines %d (need 8), violations %d" % (nok, tx.count("VIOLATION")))
items["P3_truth"] = p3
# P4 oracle
oc = json.load(open(os.path.join(E, "oracle_cmp.json")))
p4 = bool(oc["all_pass"] and oc["n"] == 20)
print("P4: Lemma A bound >= PARI |L| at %d/%d points; min ratio U/|L| = %.3f" % (sum(r["pass"] for r in oc["rows"]), oc["n"], min(r["ratio"] for r in oc["rows"])))
items["P4_pari_oracle"] = p4
# P6 controls (P5 is the descriptive sanity null, not scored)
ce = json.load(open(os.path.join(D, "ctl_e1_out.json")))
p6 = bool(ce["all_controls_pass"] and ce["instrument_sha256"]["tail_ec.py"] == PIN["tail_ec.py"]
          and ce["instrument_sha256"]["sweep_e1.py"] == PIN["sweep_e1.py"])
print("P6: controls (6(e) teeth, forced resume identical, wrong-lambda_2 null) on the pinned hashes: %s" % p6)
items["P6_controls"] = p6
for k, v in items.items():
    print("  %-46s %s" % (k, "HOLDS" if v else "FAILED"))
for n in notes:
    print("  note:", n)
verdict = "HOLDS" if all(items.values()) else "FAILED"
json.dump({"items": items, "boxes": nbox, "min_subbox_margin": minrel, "worst_box": worst, "verdict": verdict,
           "notes": notes, "expected_false": []}, open(os.path.join(E, "verdict_e1.json"), "w"), indent=1)
print("BAR-E1 =>", verdict)
