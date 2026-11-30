"""Referee: independent (non-rigorous) estimate of MID_A, MID_M, rho*MID_B at the point T = 2500.3, y = 0.3771, using the
large-T closed form |V_s(y)| ~ |V*_S(y)| ~ (1/2) erfc((A/2) log(y/qT)) (leading term of the AFE weight; C2 data agree to
4 digits), exact a_n to 2e6, exact truncated Gaussians over the middle strip.  No tail_ec code is used for the estimate;
the tail_ec values (rigorous upper bounds) on the degenerate box are printed for comparison."""
import sys, math
sys.path.insert(0, r"<LAB>/tail")
import numpy as np
import mpmath as mp
import tail_ec as te

A = 3.0
T, y = 2500.3, 0.3771
t = 0.38
mp.mp.dps = 30
q = float(mp.sqrt(11) / (2 * mp.pi))
qT = q * T
S0 = (1 + mp.mpf(y)) / 2 - 1j * mp.mpf(T)
s0 = (1 - mp.mpf(y)) / 2 + 1j * mp.mpf(T)
alpha = -(mp.log(q) + mp.digamma(S0 + 0.5)) / 2
beta = (mp.log(q) + mp.digamma(s0 + 0.5)) / 2
rho = float(abs(mp.exp(mp.loggamma(s0 + 0.5) - mp.loggamma(S0 + 0.5))) * mp.mpf(q) ** (-y))
ra, rb = float(alpha.real), float(beta.real)
c = (1 / T ** 2 + math.pi / T) / 8
a = 1 / (4 * t) - c
W = 1 / math.sqrt(4 * math.pi * t)
vA, vB = y - 1.4, y + 1.4
sa = math.sqrt(a)


def gmid(b):
    p = b / (2 * a)
    pref = W * math.sqrt(math.pi / a) * math.exp(b * b / (4 * a)) / 2
    return pref * (math.erf(sa * (vB - p)) - math.erf(sa * (vA - p)))


an = te.A_N
MA = MM = MB = 0.0
for n in range(1, len(an)):
    if an[n] == 0:
        continue
    l = math.log(n)
    V = 0.5 * math.erfc((A / 2) * (l - math.log(qT)))
    lamabs = abs(int(an[n])) / math.sqrt(n)
    if V > 1e-40:
        MB += lamabs * n ** (-(1 - y) / 2) * gmid(rb - l / 2) * V
    bA = ra + l / 2
    if bA * bA / (4 * a) < 700:
        if n > 768:
            if V > 1e-40:
                MA += lamabs * n ** (-(1 + y) / 2) * gmid(bA) * V
        else:
            MM += lamabs * n ** (-(1 + y) / 2) * gmid(bA) * (0.5 * math.erfc((A / 2) * (math.log(qT) - l)))
cfg = te.Cfg(N1=768, P=(2, 3, 5), kind="deformed", mid="afe", glue=True, A=3.0, X=1.0, Tmin=1500.0)
m, d = te.box_margin(T, T, y, y, cfg, detail=True)
M = float(d["main"].mid())
print("estimate (closed-form weights), shares of the code's main %.6f:" % M)
print("  MID_A %.5f   MID_M %.5f   rho*MID_B %.5f   (rho %.6f)" % (MA / M, MM / M, rho * MB / M, rho))
print("tail_ec rigorous upper bounds on the point box:")
print("  MID_A %s   MID_M %s   rho*MID_B %s" % ((d["MA"] / d["main"]).upper().str(6), (d["MM"] / d["main"]).upper().str(6),
                                             (d["MB"] / d["main"]).upper().str(6)))
