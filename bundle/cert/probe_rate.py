"""probe_rate.py -- PROBE (not sealed): (1) instrument check of cert_core_ec at t = 0 against PARI
H_0(z) = Lambda_PARI(k/2 + i z/2)/2 (probe/h0ref.gp); (2) Block build cost and per-evaluation cost at t = 19/50,
c = 30 (the A45 setting) for several xb, to project the finite-region compute.
Usage: ECDBN_FORM=11a python probe_rate.py <mode: h0|rate> [xb list]"""
import sys, time, os, math
sys.path.insert(0, ".")
from cert_core_ec import *

mode = sys.argv[1]
if mode == "h0":
    refs = {"11a": [((50, 0.3), (4.088073821383964012e-17, -6.191308691116086062e-17)),
                    ((12.7, 0.1), (3.394271716032312061e-6, -2.027731600211438271e-5)),
                    ((3000, 0.4), (5.701972610152060497e-1022, 2.678595420242956932e-1021))],
            "delta": [((50, 0.3), (-1.123786130753527604e-14, 1.014079566742891680e-14)),
                      ((12.7, 0.1), (1.281219226543973232e-4, -5.671883767685141139e-6))]}[FORM]
    for (x, y), (re, im) in refs:
        xb = 100 if x <= 100 else 3000
        b = Block(0, 1, xb, 0.5, c=30.0)
        z = (mpc(mpfr(str(x)), mpfr(str(y))), EPS * 8 * (1 + x))
        out = b.evaluate(z)
        scale = gmpy2.exp(mpfr(str(x)) * b.theta[0].real)        # evaluate returns e^{x theta_mid} H
        H = out[0][0] / scale
        rad = mpfr(out[0][1]) / scale
        ref = mpc(re, im)
        relerr = abs(H - ref) / abs(ref)
        relrad = mpfr(rad) / abs(H)
        print("%s z=(%g,%g) nodes=%d  H=%s  |H-ref|/|ref|=%s  rel.radius=%s" % (
            FORM, x, y, b.n_nodes, H, relerr.__format__(".3e"), relrad.__format__(".3e")), flush=True)
else:
    xbs = [int(v) for v in sys.argv[2].split(",")]
    for xb in xbs:
        t0 = time.time()
        b = Block(19, 50, xb, 0.5, c=30.0)
        tb = time.time() - t0
        z = (mpc(mpfr(xb - 1), mpfr("0.374")), EPS * 8 * xb)
        t1 = time.time()
        for _ in range(3):
            out = b.evaluate(z)
        te = (time.time() - t1) / 3
        H = out[0]
        print("%s xb=%d nodes=%d h=2^%d U=%.2f build %.1fs eval %.3fs  rel.radius %.2e" % (
            FORM, xb, b.n_nodes, int(round(math.log2(b.h))), b.U, tb, te, H[1] / float(abs(H[0]))), flush=True)
