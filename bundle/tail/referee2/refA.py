# Referee script (cross-derivation). Runs A's own library tail_ec.py (read-only import) at the common box.
# Outputs JSON with: D2 Table-3 components (box + point), N1=1 no-mollifier components (point), K tables (floats),
# alpha, beta, rho.  Run via memcap.
import sys, json, math
sys.path.insert(0, "<LAB>/tail")
import tail_ec as te
from flint import arb

x = float(sys.argv[1]) if len(sys.argv) > 1 else 6000.0
y = float(sys.argv[2]) if len(sys.argv) > 2 else 0.374
T = x / 2
out = {"x": x, "y": y}

def comp(m, d):
    M = d["main"]
    f = lambda v: float(v.upper().mid())
    return dict(margin=float(m.lower().mid()), rel=float(d["rel"].mid()) if d["rel"] is not None else None,
                main=f(M), LB=float(d["LB"].mid()), m_full=float(d["m_full"].mid()),
                errM=f(d["errM"]), EA=f(d["EA"]), MA=f(d["MA"]), MM=f(d["MM"]), MB_rho=f(d["MB"]), EB_rho=f(d["EB"]),
                rho=float(d["rho"].mid()), re_alpha=float(d["re_alpha"].mid()), re_beta=float(d["re_beta"].mid()))

cfgD2 = te.Cfg(N1=768, P=(2, 3, 5), kind="deformed", mid="afe", glue=True, A=3.0, X=1.0, Tmin=1500.0)
Thi = T * (1 + 1 / 4096)
mw = te.mid_weights(cfgD2, te.ival(T, Thi))
m, d = te.box_margin(T, Thi, y, y + 0.116 / 16, cfgD2, mw=mw, detail=True)
out["D2_box"] = comp(m, d)
m, d = te.box_margin(T, T, y, y, cfgD2, detail=True)
out["D2_point"] = comp(m, d)

cfg1 = te.Cfg(N1=1, P=(), kind="plain", mid="afe", glue=True, A=3.0, X=1.0, Tmin=1500.0)
m, d = te.box_margin(T, T, y, y, cfg1, detail=True)
out["N1_point"] = comp(m, d)

# K tables at the point T (exact T), per sigma sub-range, for the referee's float re-implementation
afe = cfg1.afe
Tb = arb(T)
kt = []
for k in range(len(cfg1.sranges) - 1):
    sg = cfg1.srx[k].union(cfg1.srx[k + 1])
    KtB = {str(c): float(v.mid()) for c, v in afe.Ktable(sg, Tb).items()}
    KtA = {str(c): float(v.mid()) for c, v in afe.Ktable(1 - sg, Tb).items()}
    kt.append(dict(lo=float(cfg1.srx[k].mid()), hi=float(cfg1.srx[k + 1].mid()), KtB=KtB, KtA=KtA))
out["Ktables"] = kt
print(json.dumps(out))
