"""ctl_oracle.py -- Lemma A oracle control (BAR-E1 P4 style; instrument check, NOT part of the certificate).

U(sigma, T) (Lemma A, pointwise, tail_ec.U_pointwise) must be >= |L(sigma + iT)|. Reference |L| from the lab's
independent eta evaluator at t = 0 (PARI is not installed in this seat): z = 2T + i(1 - 2 sigma),
H^lab_0(z) = q^{1/2} xi(s) (see ctl_truth.py), so |L(s)| = |H^lab_0(z)| / (q^{1/2} q^sigma |Gamma(sigma + 1/2 + iT)|).
Also prints the convexity bound B(1.2) |Q(2+s)|^{(1.2 - sigma)/2} (PZ Lemma 3.3) for comparison.
Usage: python ctl_oracle.py T1,T2,...
"""
import sys, os, math, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "cert")))
import tail_ec as te
from flint import arb, acb
import gmpy2
from gmpy2 import mpc, mpfr
import cert_core_ec as cc

Ts = [float(v) for v in (sys.argv[1] if len(sys.argv) > 1 else "2500").split(",")]
afe = te.AFE(A=3.0, Tmin=1500.0)
B12 = float(te.B_upper(math.nextafter(1.2, -math.inf)).mid())
qf = float(te.Q.mid())
ok = True
for T in Ts:
    tb = time.time()
    blk = cc.Block(0, 1, int(2 * T) + 1, 1.45, c=30.0)
    for sg in (-0.2, 0.0, 0.313, 0.5, 0.8, 1.0, 1.2):
        z = (mpc(mpfr(str(2 * T)), mpfr(str(1 - 2 * sg))), cc.EPS * 8 * (1 + 2 * T))
        out = blk.evaluate(z)
        scale = gmpy2.exp(mpfr(str(2 * T)) * blk.theta[0].real)
        H = abs(out[0][0] / scale)
        rad = mpfr(out[0][1]) / scale
        assert rad < H / 1e6
        lg = float((acb(arb(sg) + te.HALF, arb(T)).lgamma().real + (arb(sg) + te.HALF) * te.LOGQ).mid())
        Lval = math.exp(float(gmpy2.log(H)) - lg)
        best = None
        for X in (0.5, 1.0, 2.0):
            U, d = te.U_pointwise(afe, arb(sg), arb(T), X=X)
            u = float(U.mid())
            best = u if best is None or u < best else best
        Qa = qf * qf * abs(complex(sg + 2.5, T)) * abs(complex(sg + 3.5, T))
        conv = B12 * Qa ** ((1.2 - sg) / 2)
        flag = "OK" if best >= Lval else "VIOLATION"
        ok &= best >= Lval
        print("T=%g sigma=%+.3f  |L| (eta evaluator) = %.4f   Lemma A U = %.4f (%s, U/|L| = %.1f)   convexity = %.4g "
              "(conv/U = %.2f)" % (T, sg, Lval, best, flag, best / Lval, conv, conv / best), flush=True)
    print("  (T=%g: %.0fs)" % (T, time.time() - tb), flush=True)
print("ALL PASS" if ok else "SOME FAIL")
