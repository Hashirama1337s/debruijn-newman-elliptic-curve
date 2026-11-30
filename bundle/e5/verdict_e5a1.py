"""verdict_e5a1.py -- sealed scorer of BAR-E5-BOXBLIND-amend1 (replaces P0-P3 of BAR-E5; P4 kept). Reads e5/compare.json."""
import json, os, statistics
D = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(D, "compare.json")))
PIN = "7885c596201bdff75b4672a5a59f1ad930f9a892886ac21049201d4d1dcae09c"
rows = C["rows"]
x_of = lambda r: 2 * float(r["box"][0])
big = [r for r in rows if x_of(r) >= 5000 - 1e-9]
items = {"P0a_frozen_code": C["instrument_sha256"]["tail_ec.py"] == PIN, "P0a_at_least_5_boxes_x_ge_5000": len(big) >= 5}
# (a) sign agreement on x >= 5000
sa = True
for r in big:
    o, b = r["ours"], float(r["blind_rel"])
    ok = (o is not None) and o > 0 and b > 0
    sa = sa and ok
    print("(a) x=%-8g ours %s blind %+.5f -> %s" % (x_of(r), "none" if o is None else "%+.5f" % o, b, "both > 0" if ok else "NOT BOTH > 0"))
items["A_both_certify_x_ge_5000"] = sa and len(big) > 0
for r in rows:
    if x_of(r) < 5000 - 1e-9:
        print("(descriptive) x=%-8g ours %s blind %s" % (x_of(r), r["ours"], r["blind_rel"]))
# (b) shared-derivation pieces, (c) E_A, E_B ordering
SHARED = ("errM", "MA", "MM", "MB")
bok, cok, nb, nc = True, True, 0, 0
for r in rows:
    if "blind_shares" not in r or r.get("ours_shares") is None:
        continue
    bs, os_ = r["blind_shares"], r["ours_shares"]
    for k in SHARED:
        if k in bs:
            v, o = float(bs[k]), os_[k]
            good = abs(o - v) <= max(0.05 * abs(v), 0.005)
            bok = bok and good; nb += 1
            print("(b) x=%g %-4s ours %.6f blind %.6f %s" % (x_of(r), k, o, v, "OK" if good else "OUT OF TOLERANCE"))
    for k in ("EA", "EB"):
        if k in bs:
            v, o = float(bs[k]), os_[k]
            good = o >= v * (1 - 1e-9)
            cok = cok and good; nc += 1
            print("(c) x=%g %-4s ours %.6f >= blind %.6f : %s" % (x_of(r), k, o, v, "OK" if good else "FAIL (ours tighter than an independent bound)"))
items["B_shared_pieces_within_tol"] = bok and nb >= 4
items["C_EA_EB_ours_ge_blind"] = cok and nc >= 2
null_catch = sum(1 for r in rows if r["null_wrong2"] is None or abs(r["null_wrong2"] - float(r["blind_rel"])) > 0.02)
items["P4_null_caught"] = null_catch >= 1
d = [abs(r["ours"] - float(r["blind_rel"])) for r in rows if r["ours"] is not None]
print("descriptive: |margin difference| median %.3e max %.3e over %d boxes" % (statistics.median(d), max(d), len(d)))
for k, v in items.items():
    print("  %-34s %s" % (k, "HOLDS" if v else "FAILED"))
verdict = "HOLDS" if all(items.values()) else "FAILED"
json.dump({"items": items, "verdict": verdict, "expected_false": []}, open(os.path.join(D, "verdict_e5a1.json"), "w"), indent=1)
print("BAR-E5 (amend1) =>", verdict)
