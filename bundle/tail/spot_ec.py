"""spot_ec.py -- short spot evaluations of TAIL-LEMMA-EC margins (NOT a certification sweep; <= 10 min by design).

For each x: 16 y-subboxes of [0.374, 0.49] (float endpoints), T-box [x/2, x/2 (1 + 1/4096)] (BAR-E0 geometry); prints
the minimum over the 16 subboxes of the normalised margin MARGIN / MAIN (MAIN = e^{t Re alpha^2} LB_M) and the worst
subbox's error shares. Variants:
  port  : template port (N1 = 1, no mollifier, convexity middle)        -- must reproduce probe/tail_gen.py
  M     : Lemma M only (P, N1), convexity middle (PZ Lemma 3.3)         -- fallback rung 1
  D1    : Lemma M + Lemma A (straight split at v_A)
  D2    : Lemma MA (mollified polynomial continued through the middle strip by the AFE)   -- the lemma's Table 3 choice
Usage: python spot_ec.py <variant> <x1,x2,...> [N1] [P e.g. 2.3] [kind] [A] [X] [nsub]
"""
import sys, os, time, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tail_ec as te

variant = sys.argv[1]
xs = [float(v) for v in sys.argv[2].split(",")]
N1 = int(sys.argv[3]) if len(sys.argv) > 3 else 256
P = tuple(int(p) for p in sys.argv[4].split(".")) if len(sys.argv) > 4 and sys.argv[4] != "-" else ((2, 3) if variant != "port" else ())
kind = sys.argv[5] if len(sys.argv) > 5 else "plain"
A = float(sys.argv[6]) if len(sys.argv) > 6 else 3.0
X = float(sys.argv[7]) if len(sys.argv) > 7 else 1.0
nsub = int(sys.argv[8]) if len(sys.argv) > 8 else 16

if variant == "port":
    cfg = te.Cfg(N1=1, P=(), mid="conv")
elif variant == "M":
    cfg = te.Cfg(N1=N1, P=P, kind=kind, mid="conv")
elif variant == "D1":
    cfg = te.Cfg(N1=N1, P=P, kind=kind, mid="afe", glue=False, A=A, X=X)
elif variant == "D2":
    cfg = te.Cfg(N1=N1, P=P, kind=kind, mid="afe", glue=True, A=A, X=X, Tmin=1500.0)
else:
    raise SystemExit("variant?")
print("variant %s N1=%d P=%s kind=%s A=%g X=%g  t=19/50 eps=1/5 y=[0.374,0.49] in %d subboxes" % (
    variant, cfg.N1, cfg.P, kind, A, X, nsub), flush=True)
YL, YH = 0.374, 0.49
RES = {"variant": variant, "N1": cfg.N1, "P": list(cfg.P), "kind": kind, "A": A, "X": X}
OUTJ = os.environ.get("SPOT_JSON", "spot_%s_out.json" % variant)
for x in xs:
    tb = time.time()
    T = x / 2
    Thi = T * (1 + 1 / 4096)
    mw = te.mid_weights(cfg, te.ival(T, Thi)) if cfg.mid == "afe" else None
    worst = None
    for j in range(nsub):
        ylo = YL + (YH - YL) * j / nsub
        yhi = YL + (YH - YL) * (j + 1) / nsub
        m, d = te.box_margin(T, Thi, ylo, yhi, cfg, mw=mw, detail=True)
        if m is None:
            print("  x=%g y=[%.4f,%.4f] NO BOUND (%s)" % (x, ylo, yhi, d), flush=True)
            worst = ("none", ylo, d)
            break
        rel = float(d["rel"].mid()) if d["rel"] is not None else -9.99
        if worst is None or (worst[0] != "none" and rel < worst[0]):
            worst = (rel, ylo, d)
    if worst[0] == "none":
        continue
    rel, ylo, d = worst
    M = d["main"]
    # REFEREE-TAIL-1 fix 6(a): lower bounds printed rounded DOWN, upper bounds (error shares) rounded UP
    dn = lambda v: math.floor(v * 1e4) / 1e4
    up = lambda v: math.ceil(v * 1e4) / 1e4
    relv = float(worst[2]["rel"].lower().mid()) * (1 - 2 ** -40) if worst[2]["rel"] > 0 else float(worst[2]["rel"].lower().mid()) * (1 + 2 ** -40)
    f = lambda v: up(float((v / M).upper().mid()) * (1 + 2 ** -40))
    lbv = dn(float(d["LB"].lower().mid()) * (1 - 2 ** -40))
    print("x=%-8g min rel margin %+.4f at y=%.4f | LB %.4f errM %.4f EA %.4f MA %.4f MM %.4f MB %.4f EB %.4f  (%.1fs)" % (
        x, dn(relv), ylo, lbv, f(d["errM"]), f(d["EA"]), f(d["MA"]), f(d["MM"]), f(d["MB"]), f(d["EB"]),
        time.time() - tb), flush=True)
    RES["%s_x%g" % (variant, x)] = {"rel_margin_lower": "%.4f" % dn(relv), "y_worst": ylo, "LB_lower": "%.4f" % lbv,
        "shares_upper": {k: "%.4f" % f(d[k]) for k in ("errM", "EA", "MA", "MM", "MB", "EB")}}
    json.dump(RES, open(OUTJ, "w"), indent=1)
