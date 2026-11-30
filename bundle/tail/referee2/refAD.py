# Referee float re-implementation of A's error kernels (TAIL-LEMMA-EC sections 4.4, 4.7; tail_ec.box_margin) with a
# pluggable coefficient weight w_n:  'exact' = |a_n|/sqrt n (validation against A's own N1=1 run), 'deligne' = d(n).
# N1 = 1 (no mollifier): main = e^{t Re alpha^2}, errors relative to |gamma(S0)|. Everything / m_full at the end.
# Not a certificate (floats). Usage: python refAD.py refA_6000.json
import sys, json, math
import numpy as np
from scipy.special import erfc, erf
sys.path.insert(0, "<LAB>/tail")
sys.path.insert(0, "<SEATS>/ec-dbn-twin")
import tail_ec as te
from tail_bound import divisor_counts
import mpmath as mp

R = json.load(open(sys.argv[1]))
x, y = R["x"], R["y"]
T = x / 2
P = R["N1_point"]
t = 0.38
eps = 0.2
a0 = 1 / (4 * t)
c = (1 / T**2 + math.pi / T) / 8
a = a0 - c
W = 1 / math.sqrt(4 * math.pi * t)
ra, rb, rho, mfull = P["re_alpha"], P["re_beta"], P["rho"], P["m_full"]
vA, vB = y - 1 - 2 * eps, 1 + y + 2 * eps
NMAX = int(2e6)

def F(aa, b):
    return W * np.sqrt(np.pi / aa) * np.exp(b * b / (4 * aa))

def ltan(aa, b, u):
    d = b - 2 * aa * u
    return np.where(d > 0, W * np.exp(-aa * u * u + b * u) / np.where(d > 0, d, 1), np.inf)

def rtan(aa, b, u):
    d = 2 * aa * u - b
    return np.where(d > 0, W * np.exp(-aa * u * u + b * u) / np.where(d > 0, d, 1), np.inf)

def gint(aa, b, v1, v2):
    sa = math.sqrt(aa); p = b / (2 * aa)
    x1 = sa * (v1 - p); x2 = sa * (v2 - p)
    pref = W * math.sqrt(math.pi / aa) * np.exp(b * b / (4 * aa)) / 2
    val = np.where(x1 >= 0, erfc(x1) - erfc(x2), np.where(x2 <= 0, erfc(-x2) - erfc(-x1), erf(x2) - erf(x1)))
    return np.maximum(pref * val, 0.0)

def weights(Kt, n, mode):
    best = np.full(n.shape, np.inf)
    ln = np.log(n)
    for cs, k in Kt.items():
        cc = float(cs)
        v = k * np.exp(np.minimum(-cc * ln, 700))
        if mode == "V":
            v = v + (1.0 if cc < 0 else 0.0)
        else:
            v = v if cc < 0 else v + 1.0
        best = np.minimum(best, v)
    return best

n = np.arange(1, NMAX + 1, dtype=float)
ln = np.log(n)
bA = ra + ln / 2
bB = rb - ln / 2
kerEA = n ** (-(1 + y) / 2) * np.minimum(F(a, bA), ltan(a, bA, vA))
kerEB = n ** (-(1 - y) / 2) * np.minimum(F(a, bB), rtan(a, bB, vB))
kerMA = np.zeros_like(n); kerMB = np.zeros_like(n)
kerMM1 = 0.0
for kd in R["Ktables"]:
    v1 = 2 * kd["lo"] - 1 + y; v2 = 2 * kd["hi"] - 1 + y
    kerMA += n ** (-(1 + y) / 2) * gint(a, bA, v1, v2) * weights(kd["KtA"], n, "V")
    kerMB += n ** (-(1 - y) / 2) * gint(a, bB, v1, v2) * weights(kd["KtB"], n, "V")
    kerMM1 += float(gint(a, ra, v1, v2) * weights(kd["KtA"], np.array([1.0]), "Vm1")[0])
tm1 = float(rtan(a0, np.array(ra), vB)); tay1 = float(F(a, ra) - F(a0, ra))
errM1 = tm1 + tay1

absa = np.abs(te.A_N[1:NMAX + 1]).astype(float)
dn = divisor_counts(NMAX)[1:NMAX + 1].astype(float)
out = {"x": x, "y": y, "mfull": mfull}

def assemble(w, label, Nexact):
    # A-side n >= 2: EA + MA ; B-side n >= 1: rho (MB + EB); n = 1: errM1 + MM1
    EA = float((w[1:] * kerEA[1:]).sum()); MA = float((w[1:] * kerMA[1:]).sum())
    MB = float(rho * (w * kerMB).sum()); EB = float(rho * (w * kerEB).sum())
    r = dict(errM1=errM1 / mfull, MM1=kerMM1 / mfull, EA=EA / mfull, MA=MA / mfull, MB_rho=MB / mfull, EB_rho=EB / mfull)
    r["A_side"] = r["EA"] + r["MA"]; r["B_side"] = r["MB_rho"] + r["EB_rho"]
    r["margin"] = 1 - r["errM1"] - r["MM1"] - r["A_side"] - r["B_side"]
    out[label] = r

assemble(absa / np.sqrt(n), "exact_N1", NMAX)
assemble(dn, "deligne_N1", NMAX)
# Abel/Dirichlet tail for the Deligne E_A and E_B beyond NMAX (sum_{n>N} d(n) F(n) <= N(log N + 1)F(N) + int (log u + 2) F)
def abel_tail(Ffun):
    N = NMAX
    us = np.exp(np.linspace(math.log(N), math.log(N) + 120, 200001))
    Fu = Ffun(us)
    integ = np.trapezoid((np.log(us) + 2) * Fu * us, np.log(us)) * 1.01
    return N * (math.log(N) + 1) * float(Ffun(np.array([float(N)]))[0]) + float(integ)
tEA = abel_tail(lambda u: u ** (-(1 + y) / 2) * ltan(a, ra + np.log(u) / 2, vA))
tEB = abel_tail(lambda u: u ** (-(1 - y) / 2) * rtan(a, rb - np.log(u) / 2, vB))
out["deligne_tail_beyond_2e6"] = dict(EA=tEA / mfull, EB_rho=rho * tEB / mfull)
d = out["deligne_N1"]
d["margin_with_tail"] = d["margin"] - out["deligne_tail_beyond_2e6"]["EA"] - out["deligne_tail_beyond_2e6"]["EB_rho"]
# per-n kernels (coefficient-free), relative to the n = 1 main term e^{t Re alpha^2} |gamma(S0)|
out["per_n"] = [dict(n=k, A_side_kernel=float((kerEA[k - 1] + kerMA[k - 1]) / mfull) if k > 1 else None,
                     B_side_kernel=float(rho * (kerEB[k - 1] + kerMB[k - 1]) / mfull),
                     A_saddle_err_TAY=float(n[k - 1] ** (-(1 + y) / 2) * (F(a, bA[k - 1]) - F(a0, bA[k - 1])) / mfull))
                for k in range(1, 13)]
# where the Deligne A-side and B-side budgets are spent
cuts = [1, 2, 10, 100, 1000, 10000, 100000, NMAX]
wA = dn * (kerEA + kerMA) / mfull; wA[0] = 0
wB = dn * rho * (kerEB + kerMB) / mfull
out["deligne_A_by_range"] = {f"{cuts[i]+1}-{cuts[i+1]}": float(wA[cuts[i]:cuts[i + 1]].sum()) for i in range(len(cuts) - 1)}
out["deligne_B_by_range"] = {("1-2" if i == 0 else f"{cuts[i]+1}-{cuts[i+1]}"): float(wB[(0 if i == 0 else cuts[i]):cuts[i + 1]].sum()) for i in range(len(cuts) - 1)}
print(json.dumps(out, indent=1))
