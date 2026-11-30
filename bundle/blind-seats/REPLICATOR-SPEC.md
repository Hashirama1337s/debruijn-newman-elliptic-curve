# REPLICATOR-SPEC - blind second evaluation of H_t(z) for the L-function of 11.2.a.a

For a `lab:blind-replicator` seat. Written 2026-11-29 by the ECDBN lane lead from the mathematics only. The seat builds
its own code from this text. It shares no code with the lab evaluator and must not use its method (no contour shift of the
Fourier integral, no eta-function SL2(Z) reduction).

## Forbidden paths (fence these with `lab.py fence add` before launch)
<LAB>/cert/, <LAB>/probe/, <LAB>/ref/, <LAB>/bars/, every TARGETS-*.md,
<WEIGHT1-LAB>/, <REPOS>/debruijn-newman-degree-two/bundle/, and the twin folder
<SEATS>/ec-dbn-twin/. No target values appear in this file.

## The object (normalisation stated in full; doctrine #31)
- f = the weight-2 newform of level 11 (LMFDB 11.2.a.a), the newform of the elliptic curve y^2 + y = x^3 - x^2 - 10x - 20
  (Cremona 11a1). f(tau) = sum_{n>=1} a_n q^n, q = e^{2 pi i tau}, a_n integers: a_1..a_12 = 1, -2, -1, 2, 1, 2, -2, 0, -2, -2, 1, -2.
  Obtain a_n yourself (PARI ellan on the curve, or the product q prod (1-q^n)^2 (1-q^{11n})^2); check both agree.
- Analytic normalisation: lambda_n = a_n / sqrt(n); L(s) = sum lambda_n n^{-s} (absolutely convergent for Re s > 1).
- Completed function: xi(s) = (sqrt(11)/(2 pi))^s Gamma(s + 1/2) L(s); it is entire and xi(s) = xi(1 - s).
  (Relation to PARI: lfunlambda(lfuncreate(ellinit([0,-1,1,-10,-20])), s + 1/2) = 2 (sqrt11/(2 pi))^{1/2} xi(s); check it.)
- Clock / scale: s = (1 + i z)/2 (Polymath/Dobner z-scale; NOT the x = z/2 scale of Andrade-Chang-Miller).
- Heat flow: H_t(z) = int_R e^{t u^2} Phi(u) e^{i z u} du, where Phi is the kernel with int_R Phi(u) e^{izu} du = H_0(z).
- Readout normalisation (fixes the constant): report  Hrep_t(z) := H_t(z) computed with
      H_0(z) := lfunlambda_PARI(1 + i z/2) / 2,
  i.e. Hrep_0(z) = (sqrt11/(2pi))^{1/2} xi((1+iz)/2). Report this exact quantity.

## Two formulations, both required, each a cross-check of the other
- F1 (Gaussian average; any precision library):
      Hrep_t(x + iy) = (4 pi t)^{-1/2} int_R e^{-v^2/(4t)} Hrep_0(x + i(y - v)) dv.
  Use a SYMMETRIC window |v| <= V with V >= 12 sqrt(t) and a tail bound, the trapezoid rule in v with step <= 0.05, and
  >= 50 decimal digits. Hrep_0 from your own completed L-function evaluator or PARI lfunlambda (PARI is allowed here
  because the lab evaluator does not use it). Why symmetric: a one-sided window once produced a fake 3e-4 discrepancy.
- F2 (real-line Fourier quadrature from the q-expansion; Arb/mpmath, for x <= 1000 only):
      Phi(u) = 2 C e^{2u} sum_n a_n exp(-2 pi n e^{2u}/sqrt11), with C the constant that makes F2 agree with the readout
  normalisation (derive C yourself from the Mellin transform; state it). Integrate e^{tu^2} Phi(u) e^{izu} over the REAL u-line
  (no contour shift), double-exponential or trapezoid quadrature, truncating |u| <= U with a tail bound from |a_n| <= d(n) sqrt n.
  Cancellation: |H| is about e^{-pi x/4} against an O(1) integrand, so set the working precision to at least
  (pi x / 4)/ln(10) + 40 digits.

## Required outputs (one JSON + the scripts)
1. Hrep_t(z) at these points, t = 19/50 unless stated, real and imaginary parts to 30 significant digits, with each
   formulation's own error estimate:
   z in {10 + 0.2i, 100 + 0.374i, 800 + 0.5i, 3000 + 0.374i, 6000 + 0.49i, 9000 + 0.374i, 9000 + 0.5i}
   (F2 only for the first three), plus Hrep_0 at 12.7 + 0.1i and 50 + 0.3i, and Hrep_{21/50}(100 + 0.374i) (second t value).
2. The real zeros (sign changes) of Hrep_{19/50}(x), x real, on [5, 15] and on [8996, 9000]: count and brackets of width
   <= 0.005 (F1).
3. The relation constant C of F2 and the check that F1 and F2 agree on the first three points.
4. A statement at the top of the report of anything you read that is not in this spec.

## Comparison rule (applied by the lead after the seat reports; written here in advance)
- Agreement: for every point, |lab midpoint - replicator value| <= lab radius + replicator error estimate + 1e-25 |value|.
- Zero counts: equal to the lab's certified windings (BAR-E2 P5, BAR-E3 P1).
- Any disagreement stops the release; the lead first suspects the instrument (both).
