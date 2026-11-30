"""ctl_truth.py -- truth control for TAIL-LEMMA-EC (BAR-E1 P3 style; instrument check, NOT part of the certificate).

At point boxes (x, y): the lemma's lower bound for |H_t(x+iy)| must not exceed the value certified by the lab's
independent eta-product evaluator cert/cert_core_ec.py (contour-shifted Fourier integral; shares no code with tail_ec).
Normalisation: cert_core_ec computes H^lab_t with H^lab_0(z) = Lambda_PARI(1 + iz/2)/2 (PHASE1.md row 6, probe_rate h0
check). PARI's elliptic-curve gamma factor is Gamma_R(s)Gamma_R(s+1) = Gamma_C(s) = 2 (2 pi)^{-s} Gamma(s), so
Lambda_PARI(s + 1/2) = 2 q^{1/2} xi(s) (REPLICATOR-SPEC.md) and H^lab_0 = q^{1/2} xi. Hence |H^lab_t| = q^{1/2} |int w xi dv|:
    log|H^lab_t| >= log(q^{1/2}) + log|gamma(S0)| + log(MARGIN),   |gamma(S0)| = q^{(1+y)/2} |Gamma((1+y)/2 + 1/2 + iT)|.
(First version of this script used q^{1/2}/2: a factor-2 slip in the CONTROL, caught by the two-sided check below.)
Two-sided check: | |H|/(q^{1/2}|gamma(S0)|) - e^{t Re alpha^2}|D(s'')| | <= ERR (the lemma's total error budget).
Also prints the floating value e^{t Re alpha^2} |D(s'')| and the true |D(s'')| next to the mollifier lower bound.
Usage: python ctl_truth.py x1,x2,...   (t = 19/50, y in {0.374, 0.49}; D2 configuration of TAIL-LEMMA-EC Table 3)
"""
import sys, os, time, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "cert")))
import tail_ec as te
from flint import arb, acb
import mpmath as mp

xs = [float(v) for v in (sys.argv[1] if len(sys.argv) > 1 else "9000").split(",")]
cfg = te.Cfg(N1=768, P=(2, 3, 5), kind="deformed", mid="afe", glue=True, A=3.0, X=1.0, Tmin=1500.0)

import gmpy2
from gmpy2 import mpc, mpfr
import cert_core_ec as cc

mp.mp.dps = 30
for x in xs:
    T = x / 2
    tb = time.time()
    blk = cc.Block(19, 50, int(x) + 1, 0.5, c=30.0)
    tbuild = time.time() - tb
    for y in (0.374, 0.49):
        z = (mpc(mpfr(str(x)), mpfr(str(y))), cc.EPS * 8 * (1 + x))
        out = blk.evaluate(z)
        scale = gmpy2.exp(mpfr(str(x)) * blk.theta[0].real)
        H = out[0][0] / scale
        rad = mpfr(out[0][1]) / scale
        logH = float(gmpy2.log(abs(H)))
        assert rad < abs(H) / 1e6
        m, d = te.box_margin(T, T, y, y, cfg, detail=True)
        Ty = arb(T)
        yy = arb(y)
        x2 = (1 + yy) / 2 + te.MU
        lg = (acb(x2, Ty).lgamma().real + (1 + yy) / 2 * te.LOGQ)
        lb = float((te.Q.sqrt()).log().mid()) + float(lg.mid()) + math.log(float(m.lower().mid()))
        # floats: alpha, s'', D(s'')
        S0 = mp.mpc((1 + y) / 2, -T)
        alpha = -(mp.log(mp.sqrt(11) / (2 * mp.pi)) + mp.digamma(S0 + 0.5)) / 2
        s2 = S0 - 0.38 * alpha
        D = mp.fsum(float(te.A_N[n]) / mp.sqrt(n) * mp.exp(0.38 * mp.log(n) ** 2 / 4) * mp.power(n, -s2)
                    for n in range(1, cfg.N1 + 1) if te.A_N[n])
        true_norm = logH - float((te.Q.sqrt()).log().mid()) - float(lg.mid())
        ERR = float((d["errM"] + d["EA"] + d["MID"] + d["EB"]).upper().mid())
        mainval = float(d["m_full"].mid()) * float(abs(D))
        two = abs(math.exp(true_norm) - mainval) <= ERR
        print("   two-sided: | true %.4g - e^{tRe a^2}|D| %.4g | = %.4g <= ERR %.4g : %s" % (
            math.exp(true_norm), mainval, abs(math.exp(true_norm) - mainval), ERR, "OK" if two else "VIOLATION"))
        print("x=%g y=%.3f  log|H| cert = %.4f   lemma lower bound log = %.4f   %s   | |D(s'')| = %.4f  LB = %.4f"
              "  e^{tRe a^2}|D| = %.4g  true |int w xi|/|gamma(S0)| = %.4g  margin = %.4g  (build %.0fs)" % (
                  x, y, logH, lb, "OK" if lb <= logH else "VIOLATION", float(abs(D)), float(d["LB"].mid()),
                  float(d["m_full"].mid()) * float(abs(D)), math.exp(true_norm), float(m.lower().mid()), tbuild),
              flush=True)
