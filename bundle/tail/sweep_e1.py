"""sweep_e1.py -- BAR-E1-TAIL instrument: contiguous Theorem T sweep of one T-segment with the Table 3 configuration (D2).

Usage: python sweep_e1.py <seg_lo> <seg_hi> <out_prefix> [budget_seconds=540]
  T-boxes [T_lo, T_hi] chain exactly from seg_lo to seg_hi (T = x/2; floats, next T_lo = previous T_hi, last T_hi = seg_hi).
  Each T-box: Lemma A weights for that T-box (mid_weights), then box_margin on the 16 y-subboxes of
  [float(0.374), float(0.49)] (edges y_j = 0.374 + 0.116 j/16 in floats, last edge forced to 0.49 exactly).
  Accepted iff every subbox margin > 0. Width rule (efficiency only; correctness needs only margin > 0):
    start r - 1 = 2^-8; min over subboxes m: m >= 0.2 -> next width x2 (cap r - 1 <= 2^-5); 0.05 < m < 0.2 -> keep;
    m <= 0.05 or no bound -> retry the same T_lo at half width; r - 1 < 2^-24 -> FAILED (exit 2).
  Checkpoint: one JSON line per accepted T-box in <out_prefix>.jsonl (append); a rerun resumes at the last T_hi.
  Exit codes (lab convention): 0 segment finished (writes <out_prefix>.done.json), 3 budget used (rerun to resume),
  2 FAILED (margin not reached at minimum width), 1 error.
"""
import sys, os, json, time, math, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import tail_ec as te

seg_lo, seg_hi, pref = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
budget = float(sys.argv[4]) if len(sys.argv) > 4 else 540.0
CFG = te.Cfg(N1=768, P=(2, 3, 5), kind="deformed", mid="afe", glue=True, A=3.0, X=1.0, Tmin=1500.0)
YL, YH, NSUB = 0.374, 0.49, 16
YE = [YL + (YH - YL) * j / NSUB for j in range(NSUB + 1)]
YE[-1] = 0.49
assert YE[0] == 0.374 and YE[-1] == 0.49 and all(YE[j] < YE[j + 1] for j in range(NSUB))
assert seg_lo >= CFG.Tmin and seg_lo < seg_hi

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()
HASH = {"tail_ec.py": sha(os.path.join(HERE, "tail_ec.py")), "sweep_e1.py": sha(os.path.abspath(__file__))}

ck = pref + ".jsonl"
T_lo, w = seg_lo, 2.0 ** -8
nbox = 0
if os.path.exists(ck):
    lines = [json.loads(l) for l in open(ck) if l.strip()]
    if lines:
        last = lines[-1]
        assert last["seg"] == [seg_lo, seg_hi], "checkpoint belongs to another segment"
        T_lo, w, nbox = last["T_hi"], last["next_w"], len(lines)
        print("resuming at T = %r after %d boxes" % (T_lo, nbox), flush=True)
t0 = time.time()
while T_lo < seg_hi:
    if time.time() - t0 > budget:
        print("budget used: %d boxes, at T = %r; rerun to resume" % (nbox, T_lo), flush=True)
        sys.exit(3)
    T_hi = min(T_lo * (1 + w), seg_hi)
    if seg_hi - T_hi < 1e-9 * seg_hi:
        T_hi = seg_hi
    tb = time.time()
    mw = te.mid_weights(CFG, te.ival(T_lo, T_hi))
    rels, ok = [], True
    for j in range(NSUB):
        m, d = te.box_margin(T_lo, T_hi, YE[j], YE[j + 1], CFG, mw=mw, detail=True)
        if m is None or d["rel"] is None or not (d["rel"] > 0):
            ok = False
            rels.append(None)
            break
        rels.append(d["rel"])
    mmin = min(float(r.lower().mid()) for r in rels) if ok else None
    if (not ok) or mmin <= 0.05:
        w = w / 2
        if w < 2.0 ** -24:
            if ok:          # positive margin at the minimum width: accept
                w = w * 2
            else:
                print("FAILED at T = %r: no positive margin at width 2^-24" % T_lo, flush=True)
                sys.exit(2)
        else:
            continue
    nw = min(2 * w, 2.0 ** -5) if mmin >= 0.2 else w
    rec = {"seg": [seg_lo, seg_hi], "T_lo": T_lo, "T_hi": T_hi, "nsub": NSUB, "y_edges": YE,
           "rel_lower": ["%.9f" % (math.floor(float(r.lower().mid()) * 1e9) / 1e9) for r in rels],
           "min_rel": "%.6f" % (math.floor(mmin * 1e6) / 1e6), "w": w, "next_w": nw, "secs": round(time.time() - tb, 2),
           "instrument_sha256": HASH}
    with open(ck, "a") as fh:
        fh.write(json.dumps(rec) + "\n")
    nbox += 1
    T_lo, w = T_hi, nw
json.dump({"seg": [seg_lo, seg_hi], "done": True, "boxes": nbox, "instrument_sha256": HASH,
           "secs_this_run": time.time() - t0}, open(pref + ".done.json", "w"), indent=1)
print("DONE segment [%r, %r]: %d boxes" % (seg_lo, seg_hi, nbox), flush=True)
sys.exit(0)
