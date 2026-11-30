"""verdict_e4.py -- sealed scorer of BAR-E4-XCHECK. Reads (all paths relative to xcheck/):
  results/xcheck_honest.json, results/xcheck_null.json      (xcheck_eval.py outputs)
  results/wind_low.json, results/wind_high.json             (cert_wind_ec.py outputs)
  results/blind_norm.json   (blind RESULTS.json mapped by the pinned blind_adapter.py to the sealed schema:
      {"points": [{"t": "19/50", "x": "10", "y": "0.2", "re": "<mid>", "im": "<mid>",
                   and either "rad" (complex disk radius) or "re_rad" and "im_rad" (Arb rectangle)}, ...],
       "count_low": <int, sign changes on [5,15]>, "count_high": <int, sign changes on [8996,9000]>})
Prints every comparator, one line per item, then BAR-E4 => HOLDS / FAILED, and writes results/verdict_e4.json."""
import json, math, os, sys
import mpmath as mp
mp.mp.dps = 80
D = os.path.dirname(os.path.abspath(__file__))
R = lambda f: json.load(open(os.path.join(D, "results", f)))

FLOOR = mp.mpf("1e-16")          # P2 relative-agreement floor (sealed)
PRED_LOW = 1                      # P3 lead's sealed prediction
PRED_HIGH = int(open(os.path.join(D, "PRED_HIGH.txt")).read().split()[0])   # sealed with the bar
TIME_CAP = 600.0

def key(p):
    return (p["t"], str(mp.mpf(p["x"])), str(mp.mpf(p["y"])))

def overlap(mine, bl):
    dre = abs(mp.mpf(mine["re"]) - mp.mpf(bl["re"]))
    dim = abs(mp.mpf(mine["im"]) - mp.mpf(bl["im"]))
    r = mp.mpf(mine["rad"])
    if "rad" in bl:
        ok = mp.sqrt(dre ** 2 + dim ** 2) <= r + mp.mpf(bl["rad"])
    else:
        dx = max(mp.mpf(0), dre - mp.mpf(bl["re_rad"]))
        dy = max(mp.mpf(0), dim - mp.mpf(bl["im_rad"]))
        ok = mp.sqrt(dx ** 2 + dy ** 2) <= r
    gap = mp.sqrt(dre ** 2 + dim ** 2) / mp.sqrt(mp.mpf(bl["re"]) ** 2 + mp.mpf(bl["im"]) ** 2)
    return bool(ok), gap

def winding(w):
    a = mp.mpf(w["argsum"]) / (2 * mp.pi)
    n = int(mp.nint(a))
    return n, float(abs(a - n)), float(w["argrad"] / (2 * math.pi)), float(w["secs"])

honest, null, blind = R("xcheck_honest.json"), R("xcheck_null.json"), R("blind_norm.json")
bmap = {key(p): p for p in blind["points"]}
items = {}
out = {"points": []}
p1 = True; worst = mp.mpf(0); missing = []
nmap = {key(p): p for p in null["points"]}
null_fail = 0
for p in honest["points"]:
    k = key(p)
    if k not in bmap:
        missing.append(k); p1 = False; continue
    ok, gap = overlap(p, bmap[k])
    nok, ngap = overlap(nmap[k], bmap[k])
    null_fail += (not nok)
    worst = max(worst, gap)
    p1 = p1 and ok
    line = "t=%s z=%s+%si  overlap=%s  rel.gap=%s  own rel_rad=%s | NULL overlap=%s rel.gap=%s" % (
        p["t"], p["x"], p["y"], ok, mp.nstr(gap, 4), p["rel_rad"], nok, mp.nstr(ngap, 4))
    print(line); out["points"].append(line)
if missing:
    print("MISSING blind points:", missing)
items["P1_overlap_all_points"] = p1 and len(honest["points"]) == 10
items["P2_worst_rel_gap_le_1e-16"] = bool(worst <= FLOOR)
print("worst relative gap %s (floor %s)" % (mp.nstr(worst, 4), mp.nstr(FLOOR, 2)))
nl, fl, rl, sl = winding(R("wind_low.json"))
nh, fh, rh, sh = winding(R("wind_high.json"))
print("low box winding %d (frac %.2e, radius/2pi %.2e, %.0fs); blind count %d; lead prediction %d" % (nl, fl, rl, sl, blind["count_low"], PRED_LOW))
print("high box winding %d (frac %.2e, radius/2pi %.2e, %.0fs); blind count %d; lead prediction %d" % (nh, fh, rh, sh, blind["count_high"], PRED_HIGH))
items["P3_low_winding_eq_blind"] = (nl == blind["count_low"]) and fl < 0.1 and rl < 0.1
items["P3b_low_winding_eq_lead_prediction"] = (nl == PRED_LOW)
items["P4_high_winding_eq_blind"] = (nh == blind["count_high"]) and fh < 0.1 and rh < 0.1
items["P4b_high_winding_eq_lead_prediction"] = (nh == PRED_HIGH)
items["P5_null_crosscheck_fails"] = null_fail >= 1
print("NULL (a_2 -> -1): points failing overlap %d / %d (must be >= 1)" % (null_fail, len(honest["points"])))
items["P6_time_cap"] = all(s <= TIME_CAP for s in [honest["secs"], null["secs"], sl, sh])
print("times: honest %.0fs null %.0fs low %.0fs high %.0fs (cap %.0f each)" % (honest["secs"], null["secs"], sl, sh, TIME_CAP))
for k, v in items.items():
    print("  %-40s %s" % (k, "HOLDS" if v else "FAILED"))
verdict = "HOLDS" if all(items.values()) else "FAILED"
out.update({"items": items, "worst_rel_gap": mp.nstr(worst, 6), "null_fail_points": null_fail,
            "winding_low": nl, "winding_high": nh, "verdict": verdict,
            "expected_false": []})
json.dump(out, open(os.path.join(D, "results", "verdict_e4.json"), "w"), indent=1)
print("BAR-E4 =>", verdict)
