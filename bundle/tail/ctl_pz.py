"""ctl_pz.py -- sanity check (NOT a proof) of the Palojarvi-Zhao inputs at the half-integral gamma shifts of 11.2.a.a.

PZ v2 Lemma 3.2 (complex mu_j, Re mu_j >= -1/2, eps in [-1/2, 1/2]):
    |Gamma((mu + 1 + eps + it)/2) / Gamma((mu - eps + it)/2)| <= |(mu + 2 - eps + it)/2|^{1/2 + eps}.
For 11a (Gamma_R normalisation): mu = (1/2, 3/2), eps = 1/5. Also the composite edge bound used in PZ Lemma 3.3:
    |chi(-eps + it)| <= |Q(2 - eps + it)|^{1/2 + eps},  Q(s) = 11 (s + 1/2)(s + 3/2)/(2 pi)^2,
    chi(s) = gamma(1-s)/gamma(s) (root number +1, real coefficients), gamma(s) = q^s Gamma(s + 1/2).
Arb point evaluations on t in [0, 10^4] (log-spaced + dense near 0); prints the largest log(ratio) (must be < 0; it tends to 0- as t -> oo).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from flint import arb, acb
import tail_ec as te

eps = arb(1) / 5
ts = [k / 50 for k in range(0, 501)] + [10 * 1.02 ** k for k in range(0, 350)]
worst = {}
for mu in (arb(1) / 2, arb(3) / 2):
    w = 0.0
    for tf in ts:
        t = arb(tf)
        lhs = (acb((mu + 1 + eps) / 2, t / 2).lgamma() - acb((mu - eps) / 2, t / 2).lgamma()).real
        rhs = (arb(1) / 2 + eps) * acb((mu + 2 - eps) / 2, t / 2).abs_upper().log()
        r = (lhs - rhs).upper()            # log of the ratio, upper end
        if w == 0.0 or r > w[0]:
            w = (r, tf)
    worst["Lemma 3.2 mu=%s" % mu.mid()] = w
w = 0.0
for tf in ts:
    t = arb(tf)
    s = acb(-eps, t)
    # |chi(s)| = q^{1 - 2 sigma} |Gamma(1 - s + 1/2)| / |Gamma(s + 1/2)|
    lchi = (1 - 2 * (-eps)) * te.LOGQ + (acb(1 + eps + arb(1) / 2, -t).lgamma() - acb(-eps + arb(1) / 2, t).lgamma()).real
    Qabs = arb(11) * acb(2 - eps + arb(1) / 2, t).abs_upper() * acb(2 - eps + arb(3) / 2, t).abs_upper() / (4 * te.PI ** 2)
    r = (lchi - (arb(1) / 2 + eps) * Qabs.log()).upper()
    if w == 0.0 or r > w[0]:
        w = (r, tf)
worst["|chi(-eps+it)| / |Q(2-eps+it)|^(1/2+eps)"] = w
for k, (r, tf) in worst.items():
    print("%-46s max log(ratio) over t in [0, 1e4] = %.4e at t = %.4g  %s" % (
        k, float(r.mid()), tf, "OK (< 0)" if r < 0 else "FAIL"))
