# Referee: per-n truth by direct mpmath quadrature at x = 6000, y = 0.374, t = 19/50 (k = 2, N = 11).
# I_n := int w(v) gamma(S_v) n^{-S_v} dv, S_v = S0 - v/2, S0 = (1+y)/2 - iT, gamma(s) = q^s Gamma(s + 1/2).
# Reports, relative to |gamma(S0)| e^{t Re alpha^2} (the n = 1 main term of both seats):
#   |I_n| (truth); A's main |n^{-S0} e^{t(alpha + l/2)^2}|; true |I_n/gamma(S0) - A main| vs A's TAY'_n bound;
#   B's main (log w centring) and true |I_n - B main| vs B's eta_n M_n (from B's code).
import sys, json, math
import mpmath as mp
import numpy as np
sys.path.insert(0, "<SEATS>/ec-dbn-twin")
import tail_bound2 as tb
mp.mp.dps = 30
x, y, t = mp.mpf(6000), mp.mpf("0.374"), mp.mpf(19) / 50
T = x / 2
q = mp.sqrt(11) / (2 * mp.pi)
S0 = (1 + y) / 2 - 1j * T
lg0 = S0 * mp.log(q) + mp.loggamma(S0 + mp.mpf(1) / 2)
alpha = -(mp.log(q) + mp.digamma(S0 + mp.mpf(1) / 2)) / 2
mref = mp.re(t * alpha**2)                 # log of e^{t Re alpha^2}
a0 = 1 / (4 * t); cT = (1 / T**2 + mp.pi / T) / 8; aa = a0 - cT
W = 1 / mp.sqrt(4 * mp.pi * t)
Fm = lambda A_, b: W * mp.sqrt(mp.pi / A_) * mp.exp(b * b / (4 * A_))
C = tb.Case(2, 11, 0.38, 0.3)
s1 = float((1 + y) / 2)
rows = []
for n in range(1, 13):
    l = mp.log(n)
    f = lambda v: W * mp.exp(-v * v / (4 * t) + (S0 - v / 2) * mp.log(q) + mp.loggamma(S0 - v / 2 + mp.mpf(1) / 2) - lg0
                             - (S0 - v / 2) * l)
    pk = 2 * t * mp.re(alpha + l / 2)
    In = mp.quad(f, [pk - 14, pk - 5, pk - 2, pk, pk + 2, pk + 5, pk + 14])      # = I_n / gamma(S0)
    mainA = mp.exp(-S0 * l + t * (alpha + l / 2) ** 2)
    errA_true = abs(In - mainA)
    tayA = mp.exp(-(1 + y) / 2 * l) * (Fm(aa, mp.re(alpha) + l / 2) - Fm(a0, mp.re(alpha) + l / 2))
    # B's main (conjugate side): E_n = Q^{c0+iT} n^{-c0-iT} Gamma(w) e^{t L^2/4}, w = c0 + 1/2 + iT, L = log(Q w/n); I_n = conj(E_n)
    w = (1 + y) / 2 + mp.mpf(1) / 2 + 1j * T
    Lb = mp.log(q * w / n)
    logmainB = ((1 + y) / 2 + 1j * T) * mp.log(q) + mp.loggamma(w) - ((1 + y) / 2 + 1j * T) * l + t * Lb**2 / 4
    mainB_over_g0 = mp.conj(mp.exp(logmainB)) / mp.exp(lg0)
    errB_true = abs(In - mainB_over_g0)
    etaB = float(tb.per_n(C, s1, float(T), np.array([float(l)]), s1)[2][0])
    MnB = abs(mainB_over_g0)
    sc = mp.exp(mref)
    rows.append(dict(n=n, truth_abs=float(abs(In) / sc), A_main_abs=float(abs(mainA) / sc),
                     A_err_true=float(errA_true / sc), A_TAY_bound=float(tayA / sc),
                     B_main_abs=float(MnB / sc), B_err_true=float(errB_true / sc), B_eta_bound=float(etaB * MnB / sc)))
    print(json.dumps(rows[-1]), flush=True)
