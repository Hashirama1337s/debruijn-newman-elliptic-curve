"""Referee re-run (REFEREE-TAIL-1): D2 box margins near x = 5000 with the author's tail_ec.py, plus an independent
float/mpmath re-implementation of the main pieces at one point inside the worst box (no tail_ec code used for those).
Usage: python ref_spot_check.py <mode>   mode in {spot, point, large}
"""
import sys, os, math, time
sys.path.insert(0, r"<LAB>/tail")
mode = sys.argv[1] if len(sys.argv) > 1 else "spot"

import tail_ec as te
from flint import arb

cfg = te.Cfg(N1=768, P=(2, 3, 5), kind="deformed", mid="afe", glue=True, A=3.0, X=1.0, Tmin=1500.0)
YL, YH = 0.374, 0.49

if mode == "spot":
    for x in (5000.0, 4999.0, 5003.7):
        T = x / 2
        Thi = T * (1 + 1 / 4096)
        tb = time.time()
        mw = te.mid_weights(cfg, te.ival(T, Thi))
        worst = None
        for j in range(16):
            ylo = YL + (YH - YL) * j / 16
            yhi = YL + (YH - YL) * (j + 1) / 16
            m, d = te.box_margin(T, Thi, ylo, yhi, cfg, mw=mw, detail=True)
            rel = d["rel"]
            if worst is None or rel < worst[0]:
                worst = (rel, ylo, yhi, m, d)
        rel, ylo, yhi, m, d = worst
        M = d["main"]
        f = lambda v: (v / M).upper().str(8)
        print("x=%g worst y=[%.6f,%.6f] rel lower %s | margin lower %s main %s LB %s m_full %s rho %s" % (
            x, ylo, yhi, rel.str(10), m.lower().str(10), M.str(10), d["LB"].str(10), d["m_full"].str(10),
            d["rho"].str(8)))
        print("   shares: errM %s EA %s MA %s MM %s rhoMB %s rhoEB %s  sig2 %s re_alpha %s re_beta %s  (%.1fs)" % (
            f(d["errM"]), f(d["EA"]), f(d["MA"]), f(d["MM"]), f(d["MB"]), f(d["EB"]), d["sig2"].str(8),
            d["re_alpha"].str(8), d["re_beta"].str(8), time.time() - tb), flush=True)
    print("B_upper(6/5 rounded down) =", te.B_upper(math.nextafter(1.2, -math.inf)).str(10))

elif mode == "point":
    # independent float/mpmath implementation of: alpha, beta, rho, e^{t Re alpha^2}, |D(s'')|, Lemma M bound (own code),
    # ERR_M (TM' + TAY'), E_B (n <= 2e6), E_A (n > 768, up to 2e6); compare with tail_ec on the degenerate box.
    import numpy as np
    import mpmath as mp
    mp.mp.dps = 30
    an = te.A_N                       # exact integers (data file; hash checked by tail_ec at import)
    T, y = 2500.3, 0.3771
    t = mp.mpf(19) / 50
    q = mp.sqrt(11) / (2 * mp.pi)
    S0 = (1 + mp.mpf(y)) / 2 - 1j * mp.mpf(T)
    s0 = (1 - mp.mpf(y)) / 2 + 1j * mp.mpf(T)
    alpha = -(mp.log(q) + mp.digamma(S0 + mp.mpf(1) / 2)) / 2
    beta = (mp.log(q) + mp.digamma(s0 + mp.mpf(1) / 2)) / 2
    rho = abs(mp.exp(mp.loggamma(s0 + 0.5) - mp.loggamma(S0 + 0.5))) * q ** (-mp.mpf(y))
    mfull = mp.exp(t * (alpha ** 2).real)
    s2 = S0 - t * alpha
    N1 = 768
    d = {n: mp.mpf(int(an[n])) / mp.sqrt(n) * mp.exp(t * mp.log(n) ** 2 / 4) for n in range(1, N1 + 1) if an[n]}
    D = mp.fsum(dn * mp.power(n, -s2) for n, dn in d.items())
    # own mollifier: m = prod_p (1 - d_p X + (d_p^2 - d_{p^2}) X^2)
    mcoef = {1: mp.mpf(1)}
    loc = []
    for p in (2, 3, 5):
        dp = d.get(p, mp.mpf(0))
        dp2 = mp.mpf(int(an[p * p])) / p * mp.exp(t * mp.log(p * p) ** 2 / 4)
        mp_, mp2 = -dp, dp * dp - dp2
        loc.append((p, abs(mp_), abs(mp2)))
        new = {}
        for k, v in mcoef.items():
            for e, cf in ((0, 1), (1, mp_), (2, mp2)):
                new[k * p ** e] = new.get(k * p ** e, 0) + v * cf
        mcoef = new
    cc = {}
    for k, mk in mcoef.items():
        for n, dn in d.items():
            cc[k * n] = cc.get(k * n, 0) + mk * dn
    sig = s2.real
    S = mp.fsum(abs(v) * mp.power(j, -sig) for j, v in cc.items() if j >= 2)
    Mn = mp.fprod(1 + a1 * mp.power(p, -sig) + a2 * mp.power(p, -2 * sig) for p, a1, a2 in loc)
    LBmine = (1 - S) / Mn
    a0 = 1 / (4 * t)
    Tlo = mp.mpf(T)
    c = (1 / Tlo ** 2 + mp.pi / Tlo) / 8
    a = a0 - c
    W = 1 / mp.sqrt(4 * mp.pi * t)
    eps = mp.mpf(1) / 5
    vA = y - 1 - 2 * eps
    vB = 1 + y + 2 * eps
    F = lambda aa, b: W * mp.sqrt(mp.pi / aa) * mp.exp(b * b / (4 * aa))
    def right(aa, b, u):   # W int_u^inf e^{-aa v^2 + b v}
        return F(aa, b) * mp.erfc(mp.sqrt(aa) * (u - b / (2 * aa))) / 2
    def left(aa, b, u):    # W int_-inf^u
        return F(aa, b) * mp.erfc(-mp.sqrt(aa) * (u - b / (2 * aa))) / 2
    ra, rb = alpha.real, beta.real
    errM = mp.fsum(abs(int(an[n])) / mp.sqrt(n) * mp.power(n, -(1 + mp.mpf(y)) / 2) *
                   (right(a0, ra + mp.log(n) / 2, vB) + F(a, ra + mp.log(n) / 2) - F(a0, ra + mp.log(n) / 2))
                   for n in range(1, N1 + 1) if an[n])
    # E_B, E_A in floats with math.erfc, n up to 2e6 (truncation; far tail neglected: this is a check, not a bound)
    Wf, af, raf, rbf, yf = float(W), float(a), float(ra), float(rb), y
    vAf, vBf = float(vA), float(vB)
    Ff = lambda b: Wf * math.sqrt(math.pi / af) * math.exp(b * b / (4 * af))
    nn = np.arange(1, len(an))
    absa = np.abs(an[1:]).astype(np.float64)
    ln = np.log(nn)
    from math import erfc
    EB = 0.0
    EA = 0.0
    sa = math.sqrt(af)
    for i in range(len(nn)):
        if absa[i] == 0:
            continue
        n = i + 1
        bp = rbf - ln[i] / 2
        EB += absa[i] * n ** (-0.5 - (1 - yf) / 2) * Ff(bp) * erfc(sa * (vBf - bp / (2 * af))) / 2
        if n > N1:
            b = raf + ln[i] / 2
            ex = b * b / (4 * af)
            if ex < 700:
                EA += absa[i] * n ** (-0.5 - (1 + yf) / 2) * Wf * math.sqrt(math.pi / af) * math.exp(ex) * \
                      erfc(-sa * (vAf - b / (2 * af))) / 2
    main = mfull * LBmine
    print("POINT T=%g y=%g (independent mpmath/float code)" % (T, y))
    print("  Re alpha %s Im alpha %s Re beta %s rho %s" % (mp.nstr(ra, 12), mp.nstr(alpha.imag, 12), mp.nstr(rb, 12),
                                                         mp.nstr(rho, 12)))
    print("  e^{tRe a^2} %s  Re s'' %s  |D(s'')| %s  LB(own) %s  S %s  Mnorm %s" % (
        mp.nstr(mfull, 12), mp.nstr(sig, 12), mp.nstr(abs(D), 10), mp.nstr(LBmine, 10), mp.nstr(S, 10), mp.nstr(Mn, 10)))
    print("  shares of main = e^{tRe a^2} LB: errM %.6f  EA(n<=2e6) %.6f  rho*EB(n<=2e6) %.6f" % (
        float(errM / LBmine), EA / float(main), float(rho) * EB / float(main)))
    m, dd = te.box_margin(T, T, y, y, cfg, detail=True)
    M = dd["main"]
    g = lambda v: (v / M).upper().str(8)
    print("tail_ec on the point box: main %s LB %s m_full %s rho %s re_alpha %s re_beta %s" % (
        M.str(10), dd["LB"].str(10), dd["m_full"].str(12), dd["rho"].str(12), dd["re_alpha"].str(12),
        dd["re_beta"].str(12)))
    print("   shares: errM %s EA %s rhoEB %s MA %s MM %s rhoMB %s  rel %s" % (
        g(dd["errM"]), g(dd["EA"]), g(dd["EB"]), g(dd["MA"]), g(dd["MM"]), g(dd["MB"]), dd["rel"].str(10)))

elif mode == "large":
    # does the D2 (Lemma A) variant survive at large T, where n_A is capped at 2e6?  (scope of Theorem T)
    for x in (40000.0, 200000.0, 1.0e6):
        T = x / 2
        Thi = T * (1 + 1 / 4096)
        tb = time.time()
        mw = te.mid_weights(cfg, te.ival(T, Thi))
        m, d = te.box_margin(T, Thi, YL, YL + (YH - YL) / 16, cfg, mw=mw, detail=True)
        if m is None:
            print("x=%g: no bound (%s)" % (x, d), flush=True)
            continue
        M = d["main"]
        g = lambda v: (v / M).upper().str(6)
        print("x=%g nA=%d rel %s | MA %s MM %s rhoMB %s EB %s  (%.1fs)" % (x, mw["nA"], d["rel"].str(8) if d["rel"] is not None else None,
              g(d["MA"]), g(d["MM"]), g(d["MB"]), g(d["EB"]), time.time() - tb), flush=True)
