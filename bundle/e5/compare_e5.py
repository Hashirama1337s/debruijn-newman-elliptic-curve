"""compare_e5.py -- BAR-E5-BOXBLIND instrument: our frozen box_margin (tail/tail_ec.py, Table 3) on every box the blind
box_margin seat reports. Input: e5/blind_norm.json written by the pinned adapter (schema: {"boxes": [{"T_lo", "T_hi", "y_lo",
"y_hi" (decimal strings, T = x/2), "rel" (blind normalised margin, string), optional "shares": {"errM", "EA", "MA", "MM", "MB",
"EB"} (fractions of the main term)}]}). Output: e5/compare.json with ours (Table 3) and the wrong-lambda_2 null per box."""
import sys, os, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
TAIL = os.path.normpath(os.path.join(HERE, "..", "tail"))
sys.path.insert(0, TAIL)
import tail_ec as te
cfg = te.Cfg(N1=768, P=(2, 3, 5), kind="deformed", mid="afe", glue=True, A=3.0, X=1.0, Tmin=1500.0)
cw = te.Cfg(N1=768, P=(2, 3, 5), kind="wrong2", mid="afe", glue=True, A=3.0, X=1.0, Tmin=1500.0)
B = json.load(open(os.path.join(HERE, "blind_norm.json")))["boxes"]
rows = []
for b in B:
    Tl, Th, yl, yh = (float(b[k]) for k in ("T_lo", "T_hi", "y_lo", "y_hi"))
    r = {"box": [b["T_lo"], b["T_hi"], b["y_lo"], b["y_hi"]], "blind_rel": b["rel"]}
    for name, c in (("ours", cfg), ("null_wrong2", cw)):
        m, d = te.box_margin(Tl, Th, yl, yh, c, mw=te.mid_weights(c, te.ival(Tl, Th)), detail=True)
        if m is None or d["rel"] is None:
            r[name] = None
        else:
            r[name] = float(d["rel"].lower().mid())
            if name == "ours":
                M = d["main"]
                r["ours_shares"] = {k: float((d[k] / M).upper().mid()) for k in ("errM", "EA", "MA", "MM", "MB", "EB")}
    if "shares" in b:
        r["blind_shares"] = b["shares"]
    rows.append(r)
    print(r, flush=True)
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
json.dump({"rows": rows, "instrument_sha256": {"tail_ec.py": sha(os.path.join(TAIL, "tail_ec.py")), "compare_e5.py": sha(os.path.abspath(__file__))}},
          open(os.path.join(HERE, "compare.json"), "w"), indent=1)
