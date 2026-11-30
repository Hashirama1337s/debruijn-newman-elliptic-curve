# ctl_afe.py -- instrument controls for the AFE weights (mpmath quadrature; not part of the certificate)
#  C1  AFE identity (A1) at s = 1/2 vs LMFDB L(E,1) = 0.25384186085591068433775892335 (opened 2026-11-29)
#  C1b AFE identity at s = 0.3 + 40i vs PARI lfun (value passed on argv), plus teeth: G(w) in the dual sum
#  C2  rigorous K_upper (boxlib) >= mpmath quadrature of K_c at points inside the cell / T-box
#  C3  |V_s(y)| and |V*_{1-s}(y) - 1| by quadrature <= the weight bound used in run_box
import sys, json, math
import mpmath as mp
import numpy as np
import boxlib as L
from boxlib import fmpq, arb, fl

mp.mp.dps = 20
MODE = sys.argv[3] if len(sys.argv) > 3 else "all"
q = mp.sqrt(11) / (2 * mp.pi)
A = 3
AN = L.AN

def G(w, dual=False):
    if dual:
        w = -w
    return mp.exp(w * w / A**2 - 1j * mp.pi * w / 2)

def lgam(s):
    return s * mp.log(q) + mp.loggamma(s + 0.5)

def V(s, y, dual=False, c0=1.0, wrong=False):
    """V_s(y) = (1/2pi i) int_(c0) gamma(s+w)/gamma(s) G(+-w) y^-w dw/w ; dual -> G(-w) (unless wrong)"""
    gs = lgam(s)
    use_dual = dual and not wrong
    f = lambda u: mp.exp(lgam(s + c0 + 1j * u) - gs) * G(c0 + 1j * u, use_dual) * mp.power(y, -(c0 + 1j * u)) / (c0 + 1j * u)
    return mp.quad(f, mp.linspace(-45, 45, 31)) / (2 * mp.pi)

def afe(s, nmax=400, wrong=False):
    lam = lambda n: AN[n] / mp.sqrt(n)
    S1 = mp.mpf(0); S2 = mp.mpf(0)
    for n in range(1, nmax + 1):
        if AN[n] == 0:
            continue
        S1 += lam(n) * mp.power(n, -s) * V(s, n)
        S2 += lam(n) * mp.power(n, s - 1) * V(1 - s, n, dual=True, wrong=wrong)
    R = mp.exp(lgam(1 - s) - lgam(s))
    return S1 + R * S2

out = {}
lm = mp.mpf("0.25384186085591068433775892335")
v = afe(mp.mpf(0.5), 120) if MODE in ("all", "C1") else lm
out["C1_L_half_afe"] = mp.nstr(v, 20); out["C1_LMFDB"] = mp.nstr(lm, 20); out["C1_err"] = mp.nstr(abs(v - lm), 3)
print("C1 AFE L(1/2) =", v, " LMFDB", lm, " err", mp.nstr(abs(v - lm), 3), flush=True)
if len(sys.argv) > 2 and MODE in ("all", "C1b"):
    pv = mp.mpc(mp.mpf(sys.argv[1]), mp.mpf(sys.argv[2]))
    s = mp.mpc(0.3, 40)
    v = afe(s, 150)
    vw = afe(s, 150, wrong=True)
    out["C1b_afe"] = mp.nstr(v, 15); out["C1b_pari"] = mp.nstr(pv, 15)
    out["C1b_err"] = mp.nstr(abs(v - pv), 3); out["C1b_teeth_err"] = mp.nstr(abs(vw - pv), 3)
    print("C1b s=0.3+40i AFE", v, " PARI", pv, " err", mp.nstr(abs(v - pv), 3), " teeth(G(w) in dual) err", mp.nstr(abs(vw - pv), 3), flush=True)

# C2: K bound vs quadrature, T-box [2500, 2500.5], cells of width 1/20
Tlo, Thi = fmpq(2500), fmpq(5001, 2)
def Knum(c, sig, T):
    s = mp.mpc(sig, T)
    gs = lgam(s)
    f = lambda u: abs(mp.exp(lgam(s + c + 1j * u) - gs) * G(c + 1j * u)) / abs(c + 1j * u)
    return mp.quad(f, [-60, -10, -2, -0.5, 0, 0.5, 2, 10, 60]) / (2 * mp.pi)
rows = []
worst = 0
for k in ([0, 6, 14, 20, 27] if MODE in ("all", "C2") else []):
    s0, s1 = L.CELLS[k]
    for c in [fmpq(-1, 10), fmpq(-1, 2), fmpq(3, 10), fmpq(2), fmpq(8)]:
        if not L.valid(c, k):
            continue
        Kb = fl(L.K_upper(c, s0, s1, Tlo, Thi))
        kn = max(float(Knum(float(c), float(sg), float(T))) for sg in (s0, s1) for T in (Tlo, Thi))
        rows.append((k, str(c), Kb, kn, Kb / kn))
        worst = min(worst, Kb / kn - 1) if worst else Kb / kn - 1
        print("C2 cell %d c=%s K_upper=%.6e quad(max of 4 corners)=%.6e ratio %.5f" % (k, c, Kb, kn, Kb / kn), flush=True)
out["C2_rows"] = rows
out["C2_min_ratio"] = min(r[4] for r in rows) if rows else None

# C3: |V| and |V*-1| vs weight bound at T = 2500.25, points inside cells
KT = {}
def Kc(k, c):
    if (k, c) not in KT:
        KT[(k, c)] = L.K_upper(c, L.CELLS[k][0], L.CELLS[k][1], Tlo, Thi)
    return fl(KT[(k, c)])
def wbound(k, y, kind):
    best = 1e300
    for c in L.CSET:
        if not L.valid(c, k) or abs(float(c)) > 6:
            continue
        K = Kc(k, c); cf = float(c)
        if kind == "V":
            v = (1.0 if cf < 0 else 0.0) + K * y ** (-cf)
        else:
            v = K * y ** (-cf) if cf < 0 else 1.0 + K * y ** (-cf)
        best = min(best, v)
    return best
rows3 = []
T = 2500.25
for k in ([1, 13, 26] if MODE in ("all", "C3") else []):
    sg = float(L.CELLS[k][0] + L.CELLS[k][1]) / 2
    s = mp.mpc(sg, T)
    S = mp.mpc(1 - sg, -T)
    for y in [30, 300, 1000, 1320, 3000, 20000]:
        vp = abs(V(s, y))
        vd1 = abs(V(S, y, dual=True) - 1)
        km = L.mirror(k)
        bp = wbound(k, y, "V"); bd = wbound(km, y, "M")
        rows3.append((k, y, float(vp), bp, float(vd1), bd))
        print("C3 cell %d (sigma=%.3f) y=%d |V|=%.4e bound %.4e | |V*-1|=%.4e bound %.4e" % (k, sg, y, vp, bp, vd1, bd), flush=True)
out["C3_rows"] = rows3
out["C3_max_ratio_V"] = max(r[2] / r[3] for r in rows3) if rows3 else None
out["C3_max_ratio_Vstar_minus_1"] = max(r[4] / r[5] for r in rows3) if rows3 else None
print("C3 max ratios", out["C3_max_ratio_V"], out["C3_max_ratio_Vstar_minus_1"])
json.dump(out, open(L.DIR + "ctl_afe_out_%s.json" % MODE, "w"), indent=1, default=str)
print("DONE")
