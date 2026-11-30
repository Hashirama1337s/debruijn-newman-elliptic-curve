"""ctl_extra.py -- "make it better" controls for the step a hostile referee attacks first (Lemma A weights, Step A3)
and for the truncated-Gaussian routine (G4). Instrument checks, NOT part of the certificate.

E1: the D2-only weight |V*_{S}(nX) - 1| (mode 'Vm1') against direct quadrature (mpmath grid), S = (1 - sigma) - iT,
    T = 2250 (x = 4500, the lowest spot box), n in {1, 10, 100, 300, 768}, sigma at the ends of the sub-ranges.
E2: gint(a, b, v1, v2) (exact-endpoint erf/erfc) against mpmath quadrature on 40 pseudo-random inputs, including
    peaks far left/right of the interval: bound >= quad, and relative excess small.
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tail_ec as te
from flint import arb
import mpmath as mp

mp.mp.dps = 40
ok = True
A_W = 3.0
q = mp.sqrt(11) / (2 * mp.pi)


def Vstar_quad(S, y, U=25, nodes=1001):
    us = [mp.mpf(-U) + 2 * mp.mpf(U) * k / (nodes - 1) for k in range(nodes)]
    h = 2 * mp.mpf(U) / (nodes - 1)
    base = mp.loggamma(S + mp.mpf(1) / 2)
    tot = mp.mpc(0)
    for u in us:
        w = mp.mpc(1, u)
        g = mp.exp(w * w / A_W ** 2 + 1j * mp.pi * w / 2)          # G(-w) for G(w) = exp(w^2/A^2 - i pi w/2)
        tot += mp.exp(mp.loggamma(S + w + mp.mpf(1) / 2) - base) * q ** w * g * mp.mpf(y) ** (-w) / w
    return tot * h / (2 * mp.pi)


afe = te.AFE(A=A_W, Tmin=1500.0)
T = 2250.0
worst = 0.0
for sg in (-0.2, 0.3, 0.6, 1.2):
    Kt = afe.Ktable(arb(1 - sg), arb(T))
    for n in (1, 10, 100, 300, 768):
        v = abs(Vstar_quad(mp.mpc(1 - sg, -T), n * 1.0) - 1)
        b = float(te.AFE.weight(Kt, arb(n), arb(n), "Vm1").mid())
        worst = max(worst, float(v) / b)
        flag = "" if v <= b else "  <-- VIOLATION"
        ok &= v <= b
        print("E1 sigma=%+.2f n=%4d  |V*-1| = %.4e  bound %.4e%s" % (sg, n, float(v), b, flag), flush=True)
print("E1 worst ratio = %.4f" % worst)

random.seed(20261129)
t = arb(19) / 50
wr = 0.0
for i in range(40):
    a = 0.6 + 0.07 * random.random()
    b = random.uniform(-6, 6)
    v1 = random.uniform(-2, 2)
    v2 = v1 + random.uniform(0.05, 1.5)
    g = te.gint(arb(a), arb(b), arb(v1), arb(v2), t)
    Wf = 1 / mp.sqrt(4 * mp.pi * mp.mpf(19) / 50)
    Qv = Wf * mp.quad(lambda v: mp.exp(-a * v * v + b * v), [v1, v2])
    gv = float(g.mid())
    rel = gv / float(Qv) - 1
    wr = max(wr, rel)
    if not (gv >= float(Qv) * (1 - 1e-12)):
        ok = False
        print("E2 VIOLATION a=%g b=%g v=[%g,%g] gint %.6e quad %.6e" % (a, b, v1, v2, gv, float(Qv)))
print("E2 gint vs quad on 40 random inputs: all bounds hold: %s; max relative excess %.2e" % (ok, wr))
print("ALL PASS" if ok else "SOME FAIL")
