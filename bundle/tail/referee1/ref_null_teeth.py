"""Referee: is the N1 null (box y in [0, 0.01] around a zero) a strict catch?  Evaluate the same lemma on y in [0, 0.01]
boxes at several x (zero or no zero) and print rho*E_B / main: if it exceeds 1 everywhere, the null fails by construction."""
import sys
sys.path.insert(0, r"<LAB>/tail")
import tail_ec as te

cfg = te.Cfg(N1=768, P=(2, 3, 5), kind="deformed", mid="afe", glue=True, A=3.0, X=1.0, Tmin=1500.0)
for (xa, xb) in ((5000.50, 5000.75), (5001.75, 5002.0), (5003.0, 5003.25), (7001.0, 7001.25)):
    mw = te.mid_weights(cfg, te.ival(xa / 2, xb / 2))
    for (ylo, yhi) in ((0.0, 0.01), (0.10, 0.11), (0.25, 0.26)):
        m, d = te.box_margin(xa / 2, xb / 2, ylo, yhi, cfg, mw=mw, detail=True)
        if m is None:
            print("x=[%g,%g] y=[%g,%g]: no bound (%s)" % (xa, xb, ylo, yhi, d))
            continue
        M = d["main"]
        print("x=[%g,%g] y=[%g,%g]: rel %s  rhoEB/main %s  rhoMB/main %s  rho %s" % (
            xa, xb, ylo, yhi, d["rel"].str(6), (d["EB"] / M).upper().str(6), (d["MB"] / M).upper().str(6),
            d["rho"].str(6)), flush=True)
