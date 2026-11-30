"""step10_ec.py -- TAIL-LEMMA-EC Step 10 (all T >= T1 = 10^12) for 11.2.a.a, t = 19/50, eps = 1/5, y in [0.374, 0.49].
Re-typed from the Step 10 text of TAIL-LEMMA-EC.md (same P1..P7 as the weight-1 template, TAIL-LEMMA.md Step 10, with
q = sqrt11/(2 pi), mu = 1/2 and the 11a B(sigma) of Step 9). Plain lemma (no mollifier, convexity middle strip):
Lemma M and Lemma A are not needed above 10^12. Arb balls throughout; B arguments rounded DOWN.
mu-dependent facts re-derived in the text (Step 10 'Facts'): |A - Lam| <= 0.51/T^2, |B - Lam| <= 0.33/T^2 (<= delta = 1/T^2);
|Im alpha| <= pi/4 + 1/(4T) + 0.12/T^2 <= 0.79; rho <= e^{-2 y Lam + 1/T}; |Q(2+s)| <= (qT)^2 (1 + 25/T^2).
Also checks the |Im alpha| and |A - Lam| facts numerically with mpmath digamma at T = 1e12 and 1e15 (floats, sanity).
"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tail_ec as te
from flint import arb
import mpmath as mp

t = arb(19) / 50
eps = arb(1) / 5
YLO, YHI = arb(0.374), arb(0.49)                  # float endpoints, as the boxes
T1 = arb(10) ** 12
PI = te.PI
q = te.Q
Lam = (q * T1).log() / 2
delta = 1 / T1 ** 2
c = (1 / T1 ** 2 + PI / T1) / 8
a0 = 1 / (4 * t)
a = a0 - c
kappa = 4 * t * c / (1 - 4 * t * c)
K0 = (t * (arb(79) / 100) ** 2).exp()
vAabs_max = 1 + 2 * eps - YLO
vAabs_min = 1 + 2 * eps - YHI
vB_max = 1 + YHI + 2 * eps
vB_min = 1 + YLO + 2 * eps
rho = (-2 * YLO * Lam + 1 / T1).exp()
W = 1 / (4 * PI * t).sqrt()
kfac = (a0 / a).sqrt() * (t * kappa * (Lam + delta) ** 2).exp()


def Bd(s):
    return te.B_upper(math.nextafter(float(s.lower().mid()), -math.inf))


Bs = Bd(1 + eps)
P1 = K0 * (-(2 * t * (Lam - delta) - vAabs_max) ** 2 / (4 * t)).exp() * W / (Lam - delta - 2 * a0 * vAabs_max)
P2 = K0 * (kfac - 1)
sig3 = (1 + YLO) / 2 + t * (Lam - delta) / 2
sig5 = (1 - YHI) / 2 + t * (Lam - delta) / 2
P3 = K0 * kfac * (Bd(sig3) - 1)
P4 = K0 * (-a * vAabs_min ** 2 + (Lam + delta) * vAabs_max - t * (Lam - delta) ** 2).exp() * W / (2 * a * vAabs_min) * Bs
P5 = K0 * rho * kfac * (4 * t * Lam * delta).exp() * Bd(sig5)
P6 = K0 * rho * (-a * vB_min ** 2 + (Lam + delta) * vB_max - t * (Lam - delta) ** 2).exp() * W / (2 * a * vB_min) * Bs
P7 = (K0 * rho * Bs * 2 * (1 + 2 * eps) * W * ((Lam + delta) * vB_max + 2 * Lam * (1 + 2 * eps) - t * (Lam - delta) ** 2).exp()
      * (1 + 25 / T1 ** 2) ** ((1 + 2 * eps) / 2))
lhs = 1 - P1 - P2
rhs = P3 + P4 + P5 + P6 + P7
vert = {"P1": vAabs_max / (2 * t), "P1b": 2 * a0 * vAabs_max, "P4": (vAabs_max + 2 * t * delta) / (2 * t),
        "P6": vB_max / (2 * t), "P7": (vB_max + 2 * (1 + 2 * eps) - 2 * YLO) / (2 * t)}

# REFEREE-TAIL-1 fix 6(a): every printed bound is rounded the safe way (upper ends up, lower ends down), and the
# values are also written to step10_ec_out.json for lab.py numcheck.
import json, decimal
def _up(v, sig=4):
    x = decimal.Decimal(float(v.upper().mid())) * (1 + decimal.Decimal(2) ** -40)
    return format(x.quantize(decimal.Decimal(1).scaleb(x.adjusted() - sig + 1), rounding=decimal.ROUND_CEILING), 'e' if abs(x) < 1e-3 else 'f')
def _dn(v, nd):
    x = decimal.Decimal(float(v.lower().mid())) * (1 - decimal.Decimal(2) ** -40)
    return str(x.quantize(decimal.Decimal(1).scaleb(-nd), rounding=decimal.ROUND_FLOOR))
OUT = {}
print('Step 10, 11.2.a.a, t = 19/50, eps = 1/5, y in [0.374, 0.49], T1 = 1e12   (bounds rounded outward)')
print('Lam(T1) >= %s   K0 <= %s   kfac - 1 <= %s' % (_dn(Lam, 7), _up(K0, 7), _up(kfac - 1, 3)))
OUT['Lam_T1_lower'] = _dn(Lam, 7)
for k, v in dict(P1=P1, P2=P2, P3=P3, P4=P4, P5=P5, P6=P6, P7=P7).items():
    print('  %s <= %s' % (k, _up(v, 4)))
    OUT[k + '_upper'] = _up(v, 4)
print('1 - P1 - P2 >= %s    P3 + ... + P7 <= %s' % (_dn(lhs, 11), _up(rhs, 5)))
OUT['one_minus_P1_P2_lower'] = _dn(lhs, 11); OUT['P3_to_P7_sum_upper'] = _up(rhs, 5)
print('vertices (upper):', {k: _up(v, 5) for k, v in vert.items()}, ' Lam - delta >=', _dn(Lam - delta, 5))
print('all vertices < Lam(T1) - delta:', all(v.upper() < (Lam - delta).lower() for v in vert.values()))
print('arguments of B (lower): sig3 >= %s, sig5 >= %s (> 1: %s)' % (_dn(sig3, 4), _dn(sig5, 4), bool(sig3.lower() > 1 and sig5.lower() > 1)))
print('RESULT: 1 - P1 - P2 > P3 + ... + P7 :', bool(lhs.lower() > rhs.upper()))
OUT['RESULT'] = bool(lhs.lower() > rhs.upper())
json.dump(OUT, open('step10_ec_out.json', 'w'), indent=1)

mp.mp.dps = 40
qf = mp.sqrt(11) / (2 * mp.pi)
for T in (mp.mpf(10) ** 12, mp.mpf(10) ** 15):
    for y in (mp.mpf("0.374"), mp.mpf("0.49")):
        S0 = (1 + y) / 2 - 1j * T
        al = -(mp.log(qf) + mp.digamma(S0 + mp.mpf(1) / 2)) / 2
        s0 = (1 - y) / 2 + 1j * T
        be = (mp.log(qf) + mp.digamma(s0 + mp.mpf(1) / 2)) / 2
        L = mp.log(qf * T) / 2
        print("  T=%.0e y=%s: |Im alpha| = %.14f (<= 0.79), |A-Lam| T^2 = %.4f, |B-Lam| T^2 = %.4f (<= 1)" % (
            float(T), mp.nstr(y, 4), float(abs(al.imag)), float(abs(-al.real - L) * T ** 2),
            float(abs(be.real - L) * T ** 2)))
