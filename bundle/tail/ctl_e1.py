"""ctl_e1.py -- BAR-E1 instrument controls on the pinned code (writes ctl_e1_out.json with instrument hashes):
 C-6e : Lemma A weights built for T-box [2500, 2501] used on box [2600, 2601] must raise (fix 6(e) teeth); and the honest
        use (same T-box) must not raise.
 C-res: forced checkpoint/resume of sweep_e1.py on [2500, 2520] (ctl_sweep/a.jsonl uninterrupted, b.jsonl budget 5 s then
        resumed) must give identical boxes and margins.
 N-w2 : mollifier with lambda_2 := +sqrt2 (Mollifier kind "wrong2") at x = 5000, 10000, lowest y-subbox: the margin must be
        at least 0.05 below the honest one, or the bound must collapse (no bound).
"""
import sys, os, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tail_ec as te
sha = lambda p: hashlib.sha256(open(os.path.join(HERE, p), "rb").read()).hexdigest()
out = {"instrument_sha256": {p: sha(p) for p in ("tail_ec.py", "sweep_e1.py", "ctl_e1.py")}}
cfg = te.Cfg(N1=768, P=(2, 3, 5), kind="deformed", mid="afe", glue=True, A=3.0, X=1.0, Tmin=1500.0)
mw = te.mid_weights(cfg, te.ival(2500.0, 2501.0))
honest_ok = True
try:
    te.box_margin(2500.0, 2501.0, 0.374, 0.38125, cfg, mw=mw)
except ValueError:
    honest_ok = False
raised = False
try:
    te.box_margin(2600.0, 2601.0, 0.374, 0.38125, cfg, mw=mw)
except ValueError:
    raised = True
out["C6e_honest_no_raise"] = honest_ok
out["C6e_wrong_box_raises"] = raised
A = [json.loads(l) for l in open(os.path.join(HERE, "ctl_sweep", "a.jsonl"))]
B = [json.loads(l) for l in open(os.path.join(HERE, "ctl_sweep", "b.jsonl"))]
k = lambda r: (r["T_lo"], r["T_hi"], tuple(r["rel_lower"]))
out["resume_tested"] = bool(len(A) == len(B) > 0 and [k(r) for r in A] == [k(r) for r in B])
cw = te.Cfg(N1=768, P=(2, 3, 5), kind="wrong2", mid="afe", glue=True, A=3.0, X=1.0, Tmin=1500.0)
res = {}
for x in (5000.0, 10000.0):
    T, Th = x / 2, x / 2 * (1 + 1 / 4096)
    m1, d1 = te.box_margin(T, Th, 0.374, 0.38125, cfg, mw=te.mid_weights(cfg, te.ival(T, Th)), detail=True)
    m2, d2 = te.box_margin(T, Th, 0.374, 0.38125, cw, mw=te.mid_weights(cw, te.ival(T, Th)), detail=True)
    h = float(d1["rel"].lower().mid())
    wv = None if (m2 is None or d2["rel"] is None) else float(d2["rel"].lower().mid())
    res["x%g" % x] = {"honest": h, "wrong2": wv, "pass": (wv is None) or (wv <= h - 0.05)}
out["Nw2"] = res
out["Nw2_pass"] = all(v["pass"] for v in res.values())
out["all_controls_pass"] = bool(honest_ok and raised and out["resume_tested"] and out["Nw2_pass"])
json.dump(out, open(os.path.join(HERE, "ctl_e1_out.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
