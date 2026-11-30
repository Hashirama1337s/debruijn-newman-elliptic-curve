# ec-dbn-blind: blind second evaluation of H_t(z) for the newform 11.2.a.a

Seat: blind replicator, 2026-11-29. Nothing published.

## Disclosures first (brief hygiene)
- Read: lab DOCTRINE.md (all of it) and <LAB>/REPLICATOR-SPEC.md. Nothing else in <LAB>/ was opened.
  No forbidden folder was opened. A directory listing of <SEATS>/ showed the folder names
  ec-dbn-gate/ and ec-dbn-twin/; I opened neither.
- Public pages opened: LMFDB L-function 2-11-1.1-c1-0-0 (L(1) ~ 0.2538418608, first zero 6.36261389471, root number +1)
  and LMFDB newform 11.2.a.a (Fricke sign -1, eta quotient eta(z)^2 eta(11z)^2). Used only as controls.
- What the spec handed me beyond the object definition: the size estimate |H| ~ e^{-pi x/4} (used only to set the
  working precision; every reported magnitude is computed, none assumed), the form of Phi with an unknown constant C
  (I derived C myself, below), and the PARI relation with the factor 2 (I checked it numerically). The spec gives no
  target values. The spec's point list replaces the brief's defaults; I also computed the three brief defaults that
  are not in the spec (3000+0.4i, 6500+0.374i, 9000+0.49i), using F2 only.

## Conventions (every choice written down)
- Curve: Cremona 11a1, y^2 + y = x^3 - x^2 - 10x - 20, PARI ellinit([0,-1,1,-10,-20]).
- a_n: from the eta product q prod (1-q^n)^2 (1-q^{11n})^2 (pentagonal theorem plus flint fmpz_poly products). It equals
  PARI ellan for every n <= 6000 (control C1).
- Analytic normalisation lambda_n = a_n/sqrt n; xi(s) = (sqrt11/2pi)^s Gamma(s+1/2) L(s); s = (1+iz)/2 (Dobner z-scale).
- PARI lfunlambda(E, w) = 2 (sqrt11/2pi)^w Gamma(w) L(E,w). The factor 2 is Gamma_R(w) Gamma_R(w+1) = 2 (2pi)^{-w} Gamma(w).
  Checked: lfunlambda(s+1/2) = 2 (sqrt11/2pi)^{1/2} xi(s), with xi from my own Dirichlet sum.
- Readout: Hrep_0(z) = lfunlambda(1 + iz/2)/2 = (sqrt11/2pi)^{1/2} xi((1+iz)/2), and
  Hrep_t(z) = int_R e^{t u^2} Phi(u) e^{izu} du. t is exact (19/50, 21/50), and so are x and y (e.g. 0.374 = 374/1000).
- The constant C in Phi is 1. Derivation: by the Mellin transform,
  int_0^inf f(iy/sqrt11) y^{w-1} dy = sum a_n Gamma(w) (2 pi n/sqrt11)^{-w} = (sqrt11/2pi)^w Gamma(w) L(E,w) = lfunlambda(w)/2.
  Put w = 1 + iz/2 and y = e^{2u}. Then y^{w-1} dy = 2 e^{2u} e^{izu} du, so
  Hrep_0(z) = int_R 2 e^{2u} f(i e^{2u}/sqrt11) e^{izu} du, i.e. Phi(u) = 2 e^{2u} sum a_n exp(-2 pi n e^{2u}/sqrt11), C = 1.
- Phi is even: Phi(-u) = Phi(u) is f(i/(sqrt11 y)) = y^2 f(iy/sqrt11). That is the Fricke involution with eigenvalue
  w_11 = -1 (LMFDB "Fricke sign -1"; root number +1). Cited, and checked numerically to 300 bits (control C2).
- Coefficient bound used in the tail bounds: |a_n| <= d(n) sqrt n <= 2n (Hasse plus multiplicativity; d(n) <= 2 sqrt n).

## Method
Two independent routes. They share no code and no library: F1 runs in WSL on PARI 2.17.4 via cypari2, F2 runs on Windows
on python-flint 0.9 / Arb. Neither uses a contour shift for evaluation, nor any eta-function SL2(Z) reduction.

F1 (Gaussian average of PARI): Hrep_t(x+iy) = (4 pi t)^{-1/2} int e^{-v^2/4t} Hrep_0(x + i(y-v)) dv. The argument passed
to lfunlambda is 1 - (y-v)/2 + ix/2. Trapezoid rule on the symmetric window |v| <= 16 (about 26 sqrt t), step 1/20
(641 nodes). Precision 60 digits, then repeated at 80 digits with step 1/10. Above height 400, lfuninit(L,[1,9,x/2+4])
is used. It agreed with plain lfunlambda to all digits at the window edges at height 4500 (control).
- Step error: by Poisson summation the trapezoid sum equals sum_k e^{-t(2 pi k/h)^2} H_t(z - 4 pi t k/h) exactly.
  At h = 1/20 the k = 1 term is about e^{-6000} relative, so it is negligible. The sub-sums with steps 2h and 4h
  (same nodes) differ from the main sum only by the end-node effect of the truncated window (next item).
- Window error: the V = 13 sub-sum minus the V = 16 sum, scaled by the Gaussian ratio exp(-(16^2-13^2)/4t + 3a),
  a = (1/2) ln(sqrt11 x/(4 pi)), estimates the tail beyond 16 (RESULTS.json key V16_tail_estimate_rel). This tail, not
  PARI precision, is what limits F1: it grows with x because |Hrep_0| grows like x^{|v|/2} off the axis. The 60- and
  80-digit F1 runs both sit at the same distance from F2, and that distance matches the tail estimate at every point.
- F1 is not certified: PARI's lfunlambda carries no error bound. Its accuracy is shown by the 60/80-digit comparison
  and by the comparison with F2.

F2 (real-line Fourier quadrature from the q-expansion, Arb balls): H = h [Phi(0) + 2 sum_{j>=1} e^{t u_j^2} Phi(u_j) cos(z u_j)],
with u_j = j/m on the real line, using the evenness of Phi. Phi is evaluated by Horner in q = exp(-2 pi e^{2u}/sqrt11).
The working precision is log2(1/|H|) + about 230 to 800 bits; at x = 9000 that is 10500 or 11000 bits. Every error
term is added to the ball, so the radius is rigorous:
 (a) Arb rounding, automatic;
 (b) the q-series tail at each node, bounded by sum_{n>M} 2n r^n;
 (c) the omitted nodes |u| > U, bounded by a log-concave majorant (ratio test checked);
 (d) aliasing. By Poisson summation the trapezoid error is exactly sum_{k!=0} H_t(z - 2 pi k m). Each term is bounded
     by |H_t(X+iY)| <= e^{-theta|X|} * 2 int_0^inf e^{t u^2+|Y|u} 4 e^{2u} rho/(1-rho)^2 du, with theta = pi/4 - 0.01 and
     rho = exp(-2 pi e^{2u} sin(0.02)/sqrt11). The integral is bounded rigorously on a grid of step 1/200. The contour
     shift is used only inside this bound, never to evaluate H.
The step 1/m is chosen so that 2 pi m exceeds x + (P ln 2 + margin)/theta. That puts the alias terms below 2^{-P}.
F2 is computed twice for every point, with a different precision, step and cut-off (the "variant" runs).

Zeros: F2 scans Hrep_{19/50}(x) on an exact rational grid, then bisects to brackets of width 1/500 (main run) or 1/1000
(variant run). Signs count only when the ball, widened by the alias and node-tail slack, excludes 0. F1 independently
re-evaluates the sign at every bracket endpoint. On [5,15], F1 also ran its own grid scan with step 1/20.

## Convergence and trusted digits
- F2: the main and variant balls overlap at every point. The internal relative radii are at most about 1.3e-93 (worst
  case x = 9000; see the table for absolute radii), so all 40 printed digits are certified. The comparison rule needs only 1e-25.
- F1 vs F2: they agree to all printed 60 digits at x <= 100, and to about 5e-58 at x = 800, 2e-54 at 3000, 5e-52 at
  6000 and 4e-51 at 9000. That matches F1's own window-tail estimate (7e-58, 3e-54, 7e-52, 6e-51). The 80-digit run
  (step 1/10) sits at the same level. So F1 independently confirms at least 50 significant digits at every point.
- Digits I trust: 40 significant digits for every reported value (certified by F2, confirmed by F1 to at least 50).

## Surprises and incidents
- Instrument bug, found and fixed before any result was used: the first large-x F2 run computed e^{izu_j} by repeated
  complex multiplication. Arb's rectangular complex balls inflate the radius by up to sqrt2 per product, so the balls
  at x >= 6500 were too wide to fix a single digit. The results were never wrong, only uninformative.
  Fix: restart from an exact exponential every 32 nodes. That run is kept as runs/SUPERSEDED_*.
- Two parenthesisation bugs in the PARI control script (a string-built expression 'a+bI/(c)') made two controls print
  nonsense on the first run. They were fixed before the controls were used; the rerun passes.
- Control C3 at z = 3000+0.374i shows a relative difference of 3.5e-69, against about 1e-90 at the other points. That is
  the F2 ball radius of that control run (precision margin about 69 digits by design), not a disagreement.
- The heat flow at t = 19/50 moves the first zero from z = 2 x 6.3626... = 12.725 (t = 0) to x ~ 12.114.

## Results table (generated from RESULTS.json by make_result_md.py)

Values are F2 Arb balls printed to 40 significant digits; the printed ball is a rigorous enclosure (arb widens the radius to cover the decimal conversion). "internal radius" is the ball radius before printing.

| t | z | Re Hrep_t(z) (40 digits) | Im Hrep_t(z) (40 digits) | internal radius (re, im) | F2 variant overlaps | F1(60 dig) vs F2 rel | F1(80 dig) vs F2 rel |
|---|---|---|---|---|---|---|---|
| 19/50 | 10 + 1/5 i | 0.002502657444744685219487247413533494271492 | -0.0005298814272697470712516486812031055350449 | [8.14e-421 +/- 2.08e-424], [4.20e-421 +/- 7.21e-425] | True | [5.71e-3614 +/- 2.53e-3617] | [1.05e-60 +/- 4.89e-63] |
| 19/50 | 100 + 374/1000 i | -3.340422406344773345420495626856227536933e-33 | -2.314559354380973631643937933509554808252e-33 | [2.41e-419 +/- 2.86e-423], [2.40e-419 +/- 1.86e-422] | True | [1.75e-3613 +/- 2.09e-3616] | [1.15e-60 +/- 4.49e-63] |
| 19/50 | 800 + 1/2 i | -9.728981468371877003141599287274855256673e-271 | 5.555704654468070793115343680734895530232e-271 | [2.88e-417 +/- 1.45e-420], [2.88e-417 +/- 1.57e-420] | True | [4.81e-58 +/- 1.73e-61] | [2.73e-58 +/- 1.20e-61] |
| 19/50 | 3000 + 374/1000 i | 6.202505519773136557610136589536485748439e-1020 | -5.254968335546814833697541745252215476126e-1020 | [4.17e-3156 +/- 4.90e-3159], [4.17e-3156 +/- 4.96e-3159] | True | [1.87e-54 +/- 1.07e-57] | [1.09e-54 +/- 1.76e-57] |
| 19/50 | 6000 + 49/100 i | 5.760442510483400730032306171059564899340e-2044 | 1.196705102569473198211332121773674579173e-2042 | [4.54e-3156 +/- 2.79e-3159], [4.54e-3156 +/- 2.84e-3159] | True | [4.63e-52 +/- 3.03e-55] | [2.73e-52 +/- 1.30e-55] |
| 19/50 | 9000 + 374/1000 i | -2.459981771864401908639312890594971753994e-3066 | -1.635690985776092764219073207421452653191e-3065 | [2.12e-3158 +/- 2.31e-3161], [2.12e-3158 +/- 2.93e-3161] | True | [3.97e-51 +/- 1.36e-54] | [2.36e-51 +/- 2.39e-55] |
| 19/50 | 9000 + 1/2 i | -7.209154617775223584098117431319382479364e-3066 | -2.673065188226080550095084209380520539168e-3065 | [2.14e-3158 +/- 2.53e-3161], [2.13e-3158 +/- 2.39e-3161] | True | [3.87e-51 +/- 3.05e-54] | [2.30e-51 +/- 1.41e-54] |
| 21/50 | 100 + 374/1000 i | -4.160016211659674824686747981048486989230e-33 | -2.062332593529792557620961503572766945271e-33 | [1.55e-177 +/- 6.70e-181], [1.55e-177 +/- 1.19e-181] | True | [8.08e-58 +/- 2.86e-61] | [4.70e-58 +/- 4.12e-61] |
| 0 | 127/10 + 1/10 i | 3.394271716032312060857543649227491947433e-6 | -2.027731600211438271348910960896416820347e-5 | [1.57e-119 +/- 2.14e-122], [1.43e-119 +/- 1.70e-122] | True | [5.94e-61 +/- 3.90e-64] | - |
| 0 | 50 + 3/10 i | 4.088073821383964012001690781004284869675e-17 | -6.191308691116086062377455813117478627338e-17 | [1.30e-117 +/- 3.21e-120], [1.30e-117 +/- 2.09e-120] | True | [6.91e-61 +/- 1.28e-64] | - |
| 19/50 | 3000 + 2/5 i | 6.500542609955466518859407191794338501599e-1020 | -5.867516690603404183435811455499814630848e-1020 | [4.17e-3156 +/- 4.88e-3160], [4.17e-3156 +/- 4.36e-3160] | True | - | - |
| 19/50 | 6500 + 374/1000 i | -5.396092780091280831102887154106295137620e-2213 | 6.736283792781406841328721524760875821881e-2215 | [1.49e-3155 +/- 1.48e-3159], [1.49e-3155 +/- 1.43e-3159] | True | - | - |
| 19/50 | 9000 + 49/100 i | -6.704779307993647593537594609887496578265e-3066 | -2.574718618234992182603629648913983379956e-3065 | [2.14e-3158 +/- 3.79e-3161], [2.13e-3158 +/- 1.11e-3161] | True | - | - |

For t = 0 rows the F1 column is PARI lfunlambda(1+iz/2)/2 at 90 digits (direct, no averaging).
Differences below about 1e-60 are not resolvable: the stored F2 strings carry 60 digits.

## Zeros of Hrep_{19/50}(x), x real

- [5,15]: 1 sign change(s) on a grid of step 1/100 (variant run: 1 on step 1/50). Brackets (F2, rigorous signs):
  - [9691/800, 2423/200] = [12.11375, 12.115]; H at ends [7.78561366956e-8 +/- 3.85e-20], [-2.82586151121e-7 +/- 2.88e-19]
  - F1 signs at the same endpoints: 9691/800:+1, 2423/200:-1
  - F1 grid scan (step 1/20): 1 sign change(s) at [[12.1, 12.15]]
- [8996,9000]: 4 sign change(s) on a grid of step 1/100 (variant run: 4 on step 1/200). Brackets (F2, rigorous signs):
  - [3598683/400, 7197367/800] = [8996.7075, 8996.70875]; H at ends [1.97049159407e-3067 +/- 3.16e-3079], [-2.43285684137e-3067 +/- 2.11e-3079]
  - [7198021/800, 3599011/400] = [8997.52625, 8997.5275]; H at ends [-4.60837391754e-3068 +/- 4.28e-3080], [2.09877341853e-3067 +/- 4.79e-3079]
  - [719869/80, 7198691/800] = [8998.3625, 8998.36375]; H at ends [8.23469499072e-3069 +/- 1.47e-3081], [-1.35181933457e-3067 +/- 3.80e-3079]
  - [3599681/400, 7199363/800] = [8999.2025, 8999.20375]; H at ends [-2.69472794198e-3068 +/- 3.03e-3080], [4.92849214590e-3068 +/- 5.00e-3080]
  - F1 signs at the same endpoints: 3598683/400:+1, 7197367/800:-1, 7198021/800:-1, 3599011/400:+1, 719869/80:+1, 7198691/800:-1, 3599681/400:-1, 7199363/800:+1

## Controls (from RESULTS.json)

- a_n: eta product vs PARI ellan, n <= 6000: {'n_checked': 6000, 'mismatches': 0, 'pass': True}
- Evenness Phi(-u) = Phi(u) (balls overlap at u = 1/4, 1/2, 4/5, 300 bits): True
- F2 at t = 0 vs PARI lfunlambda/2 (90 digits), relative difference upper bound: {'127/10+1/10*I': 7.587504121442223e-91, '50+3/10*I': 6.13806522114621e-91, '10+1/5*I': 1.0095927006764247e-90, '100+374/1000*I': 1.139157780431497e-90, '800+1/2*I': 8.019888039035216e-91, '3000+374/1000*I': 3.4589369069862644e-69}
- Null (a_2 -> -1), relative difference lower bound vs PARI: {'caught_all(rel>1e-6)': True, 'rel_diff_lower': {'127/10+1/10*I': 159.93755973101648, '50+3/10*I': 2737072167013.4624, '10+1/5*I': 1.491999088778875, '100+374/1000*I': 1.4518689635071216e+28, '800+1/2*I': 4.024669568996831e+265}}
- PARI relation lfunlambda(s+1/2) = 2 (sqrt11/2pi)^(1/2) xi(s), relative error (Dirichlet sum truncated at n = 6000): {'10+3*I': '1.210139807634259593699211257823313752143893584820087836542 E-37', '6-2*I': '1.582395953756639669575938373740800155768894230687594818205 E-22'}
- L(E,1) = 0.253841860855910684337758923350909461043898448366121733593427 ; first zeros of L(E,s) (t = 0, s-scale) = [6.36261389471308870138602900887870118712378883280803728844333, 8.60353961929075600122603894868449010691663541964200682544999, 10.0355090971810788843346486820769849529623741243666323317083, 11.4512586103452105835337408388644165445311947869512035999147]
- lfuninit vs plain lfunlambda at height 4500 (window edges): {'1-(374/1000-16)/2': '0.E-76', '1-(374/1000+16)/2': '0.E-76', '1-(1/2+16)/2': '0.E-76', '1': '0.E-76'}
- PARI [2, 17, 4], nbthreads = 1

## Script hashes (sha256)

- f1_gauss.py 9682845a9111285d656dd3302790ac2775143e5ed3aacb66566d4127952aa008
- f1_signs.py 093952c05c947a0509ff63c73312e1f9bc77bca26ae60d0ba7a6c1bd9a2d0bc5
- f1_controls.py 7c995261b77b50f410552fadc9473fbd901ee30ecbecdf845e18f17a9638c5c0
- f2_trap.py e77ef42700d4ca489c5bf70b033e08cda857e2cc64ac2500c51f6d9563e631e4
- f2_controls.py 9a4a06b49c3b824468bf2744643a42e0780c188f0965f685e1a51f6d3e8ce2d8
- assemble.py b53dbf7cebcedef674019203c9e28f2a663e163e00b3a37a4b6c32e168f6ac03
- run_f1_batch.sh 98306ba3a705bd70dce86c40bfdaae7aa1c9a4072e08d2977838e1e57393df29
