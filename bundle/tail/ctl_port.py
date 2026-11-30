"""ctl_port.py -- positive control: tail_ec.py in template configuration (N1 = 1, no mollifier, PZ convexity middle,
N = 4000) must reproduce the lead's ported template probe/design_scan.py -> probe/tail_gen.py numbers at t = 19/50,
y-box [0.374, 0.374 + (sqrt(1 - 2t) - 0.374)/16], T-box [x/2, x/2 (1 + 1/4096)]:
  lead (LOG 11:05, design_scan, normalised by Mlow): x = 9000: plain -1.174 [EA 0.890, EB 0.161, EM 1.123];
                                                    x = 12500: plain -0.744 [EA 0.802, EB 0.134, EM 0.807].
tail_ec normalises by e^{t Re alpha^2} (not by Mlow = e^{t Re alpha^2} - TM - TAY): the two agree after multiplying the
lead's ratios by Mlow/e^{t Re alpha^2} = 1 - errM (printed)."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tail_ec as te

lead = {9000: (-1.174, 0.890, 0.161, 1.123), 12500: (-0.744, 0.802, 0.134, 0.807)}
cfg = te.Cfg(N=4000, N1=1, P=(), mid="conv", glue=False)
edge = math.sqrt(1 - 2 * 0.38)
for x, (pl, ea, eb, em) in lead.items():
    T = x / 2
    m, d = te.box_margin(T, T * (1 + 1 / 4096), 0.374, 0.374 + (edge - 0.374) / 16, cfg, detail=True)
    M = d["main"]
    r = lambda v: float((v / M).upper().mid())
    k = 1 - r(d["errM"])                      # Mlow / e^{t Re alpha^2}
    mine = (float((m / M).lower().mid()) / k, r(d["EA"]) / k, r(d["EB"]) / k, r(d["MID"]) / k)
    agree = all(abs(a - b) <= 0.005 * max(1, abs(b)) + 0.004 for a, b in zip(mine, (pl, ea, eb, em)))
    print("x=%g  tail_ec (Mlow-normalised): margin %+.4f EA %.4f EB %.4f EM %.4f | lead %+.3f %.3f %.3f %.3f  -> %s" % (
        x, *mine, pl, ea, eb, em, "AGREE" if agree else "DISAGREE"), flush=True)
