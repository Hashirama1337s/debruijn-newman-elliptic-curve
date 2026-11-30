"""verdict_e0.py -- sealed scorer of BAR-E0-PROBE (X_T = 5000 for 11.2.a.a at t = 19/50, z-scale).
Reads e0/spot_e0.json (spot_ec.py D2 at 5000,5500,6250,7500,10000) and e0/rate_bot.json, e0/rate_top.json (cert_wind_ec.py)."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
S = json.load(open(os.path.join(D, "spot_e0.json")))
items = {}
xs = [5000, 5500, 6250, 7500, 10000]
vals = [float(S["D2_x%g" % x]["rel_margin_lower"]) for x in xs]
for x, v in zip(xs, vals):
    print("P1 x=%-6g worst-subbox margin (lower, rounded down) %+.4f  (rule >= 0.15)" % (x, v))
items["P1_rule_0.15_at_X5000"] = all(v >= 0.15 for v in vals) and S["N1"] == 768 and S["P"] == [2, 3, 5] and S["kind"] == "deformed"
rates = {}
for k, L in (("bot", 25), ("top", 25)):
    W = json.load(open(os.path.join(D, "rate_%s.json" % k)))
    ppu, spp = W["points"] / L, W["secs"] / W["points"]
    rates[k] = (ppu, spp)
    print("P2 %s edge: %.2f points per unit (band [5, 12]), %.3f s per point (band [0.5, 2.5])" % (k, ppu, spp))
items["P2_rate_band"] = all(5 <= p <= 12 and 0.5 <= s <= 2.5 for p, s in rates.values())
spp = sum(s for _, s in rates.values()) / 2
proj = 2.05e-3 * 5000 ** 2 * (spp / 1.55) / 3600
print("P3 (descriptive) projected finite-region cost: %.1f core-hours (model 2.05e-3 X^2 s scaled by measured s/pt / 1.55)" % proj)
for k, v in items.items():
    print("  %-30s %s" % (k, "HOLDS" if v else "FAILED"))
verdict = "HOLDS" if all(items.values()) else "FAILED"
json.dump({"items": items, "margins": dict(zip(map(str, xs), vals)), "rates": rates, "projected_core_hours": proj,
           "verdict": verdict}, open(os.path.join(D, "verdict_e0.json"), "w"), indent=1)
print("BAR-E0 =>", verdict)
