"""ctl_afe.py -- controls for Lemma A (TAIL-LEMMA-EC.md), floats/mpmath (NOT part of the certificate; instrument checks).

C1 (identity, weight G(w) = exp(w^2/A^2 - i pi w/2), dual weight G(-w)):
    L(s) = (1/2 pi) int_{c0} (gamma(s+w)/gamma(s)) G(w) X^w L(s+w) du/w
         + (gamma(1-s)/gamma(s)) (1/2 pi) int_{c0} (gamma(1-s+w)/gamma(1-s)) G(-w) X^{-w} L(1-s+w) du/w,   w = c0 + iu.
    (a) at sigma = 1.5 against the absolutely convergent Dirichlet series; (b) X-independence at sigma = 0.3, -0.2.
    A sign error in the dual weight (G(w) instead of G(-w)) makes (a) and (b) fail: run with --wrongdual (teeth).
C2 (weight bound): |V_s(y)| and |V*_{1-s}(y)| by direct quadrature vs the rigorous AFE.weight bound of tail_ec.py,
    at T in {2000, 4500}, sigma in {-0.2, 0.313, 1.2}, y/qT in {0.01, 0.1, 0.5, 1, 2, 10, 100}. Any |V| > bound: FAIL.
Usage: python ctl_afe.py [--wrongdual]
"""
import sys, math, time
import numpy as np
import mpmath as mp

sys.path.insert(0, __file__.rsplit("\\", 1)[0] if "\\" in __file__ else ".")
import tail_ec as te
from flint import arb

mp.mp.dps = 30
WRONG = "--wrongdual" in sys.argv
A_W = 3.0
q = mp.sqrt(11) / (2 * mp.pi)
an = te.A_N.astype(np.float64)
NN = 100000                                   # contour series (Re >= 2): tail < 1e-5
nn = np.arange(1, NN + 1, dtype=np.float64)
lam = an[1:NN + 1] / np.sqrt(nn)
logn = np.log(nn)
NF = te.NDATA                                 # reference series at sigma = 1.5: n <= 2e6
nf = np.arange(1, NF + 1, dtype=np.float64)
lamf = an[1:NF + 1] / np.sqrt(nf)
lognf = np.log(nf)


def G(w):
    return mp.exp(w * w / A_W ** 2 - 1j * mp.pi * w / 2)


def Gdual(w):
    return G(w) if WRONG else G(-w)


def lgam_ratio(s, w):
    return mp.exp(mp.loggamma(s + w + 0.5) - mp.loggamma(s + 0.5)) * q ** w


def Lseries(s):
    """Dirichlet series (Re s >= 2 here), numpy double, n <= 4e5 (tail < 1e-9 at Re s = 2)."""
    s = complex(s)
    return complex(np.sum(lam * np.exp(-s * logn)))


def afe_value(s, X, c0=2.5, U=25.0, nodes=335):
    us = np.linspace(-U, U, nodes)
    h = us[1] - us[0]
    tot1 = mp.mpc(0)
    tot2 = mp.mpc(0)
    for u in us:
        w = mp.mpc(c0, u)
        tot1 += lgam_ratio(s, w) * G(w) * mp.mpf(X) ** w * Lseries(s + w) / w
        tot2 += lgam_ratio(1 - s, w) * Gdual(w) * mp.mpf(X) ** (-w) * Lseries(1 - s + w) / w
    I1 = tot1 * h / (2 * mp.pi)
    I2 = tot2 * h / (2 * mp.pi)
    ratio = mp.exp(mp.loggamma(1 - s + 0.5) - mp.loggamma(s + 0.5)) * q ** (1 - 2 * s)
    return I1 + ratio * I2


def V_quad(s, y, dual, c0=1.0, U=25.0, nodes=1001):
    """V_s(y) (dual=False, weight G(w)) or V*_s(y) (dual=True, weight G(-w)) by the trapezoid rule on Re w = c0.
    The grid is built in mpmath precision: a float64 grid (node errors ~1e-16) cannot resolve |V| ~ 1e-22 under the
    ~20-digit cancellation at y/qT = 100 (first run of this control reported a spurious 'violation' from exactly that)."""
    us = [mp.mpf(-U) + 2 * mp.mpf(U) * k / (nodes - 1) for k in range(nodes)]
    h = 2 * mp.mpf(U) / (nodes - 1)
    tot = mp.mpc(0)
    for u in us:
        w = mp.mpc(c0, u)
        g = Gdual(w) if dual else G(w)
        tot += lgam_ratio(s, w) * g * mp.mpf(y) ** (-w) / w
    return tot * h / (2 * mp.pi)


if __name__ == "__main__":
    t0 = time.time()
    print("ctl_afe.py  weight A = %g  dual weight %s" % (A_W, "G(w) [WRONG, teeth]" if WRONG else "G(-w)"), flush=True)
    ok = True
    # C1 (a): sigma = 1.5, compare with the series
    for T in [100.0, 2000.0]:
        s = mp.mpc(1.5, T)
        # series at sigma = 1.5, n <= 2e6: absolute tail <= sum_{n > 2e6} |lambda_n| n^{-1.5} < 2e-3 (oscillating: far less)
        ref = complex(np.sum(lamf * np.exp(-complex(1.5, T) * lognf)))
        vals = [afe_value(s, X) for X in (0.5, 1.0, 2.0)]
        err = max(abs(complex(v) - ref) for v in vals)
        print("C1a T=%g s=1.5+iT: series %.10f%+.10fi ; AFE(X=.5,1,2) max |diff| = %.2e  (series tail < 2e-3)" % (
            T, ref.real, ref.imag, err), flush=True)
        ok &= err < 5e-3
    # C1 (b): X-independence in the strip
    for (sg, T) in [(0.3, 100.0), (-0.2, 100.0), (0.3, 2000.0)]:
        s = mp.mpc(sg, T)
        vals = [complex(afe_value(s, X)) for X in (0.5, 1.0, 2.0)]
        spread = max(abs(v - vals[1]) for v in vals) / max(abs(vals[1]), 1e-30)
        print("C1b s=%g+%gi: L(s) = %.8f%+.8fi ; relative spread over X = %.2e" % (sg, T, vals[1].real, vals[1].imag, spread),
              flush=True)
        ok &= spread < 1e-6
    # C2: weight bounds
    afe = te.AFE(A=A_W, Tmin=2000.0)
    worst = 0.0
    for T in [2000.0, 4500.0]:
        qT = float(q) * T
        for sg in [-0.2, 0.313, 1.2]:
            KtB = afe.Ktable(arb(sg), arb(T))
            KtA = afe.Ktable(arb(1 - sg), arb(T))
            for r in [0.01, 0.1, 0.5, 1.0, 2.0, 10.0, 100.0]:
                y = r * qT
                vb = abs(V_quad(mp.mpc(sg, T), y, dual=False))
                va = abs(V_quad(mp.mpc(1 - sg, -T), y, dual=True))
                bB = float(te.AFE.weight(KtB, arb(y), arb(y), "V").mid())
                bA = float(te.AFE.weight(KtA, arb(y), arb(y), "V").mid())
                worst = max(worst, float(vb) / bB, float(va) / bA)
                flag = "" if (vb <= bB and va <= bA) else "  <-- VIOLATION"
                print("C2 T=%g sigma=%+.3f y/qT=%g: |V|=%.4g bound %.4g | |V*|=%.4g bound %.4g%s" % (
                    T, sg, r, float(vb), bB, float(va), bA, flag), flush=True)
                ok &= (vb <= bB and va <= bA)
    print("C2 worst ratio |V|/bound = %.4f" % worst)
    print("ALL PASS" if ok else "SOME FAIL", " (%.0fs)" % (time.time() - t0))
