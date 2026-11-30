"""sweep_probe.py -- design probe for the BAR-E1 sweep (NOT a certification; <= 10 min): margin vs T-box width and
seconds per box for the D2 (Table 3) and M (Lemma M + convexity) configurations, worst of the lowest y-subbox only.
Usage: python sweep_probe.py <cfg D2|M|port> <x> <r1,r2,...>   (T-box = [x/2, x/2 * r])"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tail_ec as te
v, x = sys.argv[1], float(sys.argv[2])
rs = [float(r) for r in sys.argv[3].split(",")]
if v == "D2":
    cfg = te.Cfg(N1=768, P=(2, 3, 5), kind="deformed", mid="afe", glue=True, A=3.0, X=1.0, Tmin=1500.0)
elif v == "M":
    cfg = te.Cfg(N1=256, P=(2, 3), kind="deformed", mid="conv")
else:
    cfg = te.Cfg(N1=1, P=(), mid="conv")
YL, YH = 0.374, 0.49
for r in rs:
    T = x / 2; Thi = T * r
    t0 = time.time()
    mw = te.mid_weights(cfg, te.ival(T, Thi)) if cfg.mid == "afe" else None
    tw = time.time() - t0
    t1 = time.time()
    m, d = te.box_margin(T, Thi, YL, YL + (YH - YL) / 16, cfg, mw=mw, detail=True)
    tb = time.time() - t1
    rel = float(d["rel"].mid()) if (m is not None and d["rel"] is not None) else float("nan")
    print("%s x=%g r=%g  rel %+.4f   weights %.1fs  box %.1fs" % (v, x, r, rel, tw, tb), flush=True)
