"""verdict_e5.py -- sealed scorer of BAR-E5-BOXBLIND. Reads e5/compare.json."""
import json, os, statistics
D = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(D, "compare.json")))
PIN = "7885c596201bdff75b4672a5a59f1ad930f9a892886ac21049201d4d1dcae09c"
rows = C["rows"]
items = {"P0_frozen_code": C["instrument_sha256"]["tail_ec.py"] == PIN, "P0_at_least_10_boxes": len(rows) >= 10}
diffs, sign_ok, share_ok, null_catch = [], True, True, 0
for r in rows:
    o, b = r["ours"], float(r["blind_rel"])
    if o is None:
        sign_ok = False; print("box %s: ours gives no bound, blind %.5f" % (r["box"], b)); continue
    d = abs(o - b); diffs.append(d)
    if (abs(o) >= 0.02 or abs(b) >= 0.02) and ((o > 0) != (b > 0)):
        sign_ok = False
    if "blind_shares" in r:
        for k, v in r["blind_shares"].items():
            ov = r["ours_shares"].get(k)
            if ov is not None and abs(ov - float(v)) > max(0.05 * abs(float(v)), 0.005):
                share_ok = False
    n = r["null_wrong2"]
    if n is None or abs(n - b) > 0.02:
        null_catch += 1
    print("box %s: ours %+.5f blind %+.5f |diff| %.2e  null %s" % (r["box"], o, b, d, n))
items["P1_margin_agreement_le_0.02"] = bool(diffs) and max(diffs) <= 0.02 and len(diffs) == len(rows)
items["P2_sign_agreement"] = sign_ok
items["P3_shares_agreement"] = share_ok
items["P4_null_caught"] = null_catch >= 1
print("median |diff| %.3e, max %.3e (descriptive)" % (statistics.median(diffs) if diffs else -1, max(diffs) if diffs else -1))
for k, v in items.items():
    print("  %-30s %s" % (k, "HOLDS" if v else "FAILED"))
verdict = "HOLDS" if all(items.values()) else "FAILED"
json.dump({"items": items, "max_diff": max(diffs) if diffs else None, "verdict": verdict, "expected_false": []},
          open(os.path.join(D, "verdict_e5.json"), "w"), indent=1)
print("BAR-E5 =>", verdict)
