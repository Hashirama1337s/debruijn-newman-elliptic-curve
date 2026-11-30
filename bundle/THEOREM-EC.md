# THEOREM EC - Lambda <= 0.449938 for the L-function of the elliptic curve 11a (newform 11.2.a.a)

ECDBN lane lead. Lab record, 2026-11-29, **v2** (applies every fix of REFEREE-THEOREM-1, eb7943e13d..., verdict ACCEPT WITH
FIXES; v1 kept unchanged as THEOREM-EC_v1.md, sha256 396d0b53...). Not published, not sent. Modelled on the weight-1 record's
THEOREM-A45-v2.md. Every computational piece is sealed and settled HOLD. **All review is by AI referee seats; no human expert has
checked any of it.**

**Scale (read first).** All numbers are in the Polymath/Dobner z-scale: s = (1 + iz)/2, H_0(z) is a positive multiple of
xi((1+iz)/2), and the classical bound is Lambda <= 1/2. In the x = z/2 scale of Andrade-Chang-Miller (arXiv:1310.3477) every
Lambda is 4 times smaller (classical 1/8; our 0.449938 would read 0.1124845).

## In plain words
Every L-function carries a heat dial t. Turning it up smooths the function and pushes its zeros onto one line; the smallest
setting at which all zeros already sit on the line is the de Bruijn-Newman constant Lambda. It is known that Lambda >= 0, and
classical theory gives Lambda <= 1/2 for free. For the L-function of the elliptic curve of conductor 11 we prove Lambda <= 0.449938.

The argument has the same shape as our weight-1 record. At t = 0.38 a 1950 theorem of de Bruijn already keeps every zero within
0.4899 of the line. A computer proof then shows there are no zeros between 0.374 and 0.4899: by a walk around a rectangle near
the start of the line (x up to 5000), and by a written far-out estimate checked box by box from 5000 to 2 x 10^12 with a monotone
argument beyond. So every zero is within 0.374, and one more turn of the dial by 0.374^2/2 puts them all on the line.

What this is not: it is not a statement about the Riemann hypothesis, the generalised Riemann hypothesis for this curve, or the
Birch and Swinnerton-Dyer conjecture. It sits beside BSD (it concerns the same L-function) and proves none of them. The gain over
1/2 is modest and far weaker than the degree-1 bounds known for real Dirichlet characters.

## Statement and normalisation
- f = 11.2.a.a = eta(z)^2 eta(11z)^2 = sum a_n q^n, the newform of the curve E: y^2 + y = x^3 - x^2 - 10x - 20 (Cremona 11a1); a_n in Z.
  Identification: LMFDB newform page (OPENED by the proof seat: "This newform subspace is the entire newspace S_2^new(Gamma_0(11))",
  eta-product expression, Atkin-Lehner sign -1, analytic rank 0). Coefficients double-sourced: PARI ellan and the exact
  eta-product expansion agree for n <= 2 x 10^6 (probe/ap_big.py; array content sha256 95c49f106ab8b3de...).
- Analytic normalisation: lambda_n = a_n n^{-1/2}, L(s) = sum lambda_n n^{-s}, q = sqrt(11)/(2 pi), gamma(s) = q^s Gamma(s + 1/2),
  xi(s) = gamma(s) L(s), entire, xi(s) = xi(1 - s) (root number +1).
- Phi(u) = 2 e^{2u} f(i e^{2u}/sqrt11),  H_t(z) = int_R e^{t u^2} Phi(u) e^{izu} du.  Then H_0(z) = C_0 xi((1+iz)/2) with
  C_0 = q^{1/2} > 0 (Mellin transform, PHASE1.md section 1; checked numerically: H_0(z) = Lambda_PARI(1 + iz/2)/2 to about 1e-18 at
  five points, cert/probe_rate.py, and against the blind replicator in BAR-E4). H_t is Dobner's H_t (arXiv:2005.05142 eq. (6)) up to
  the positive constant C_0, which moves no zero.

**Theorem EC.** For every t >= 19/50 + (374/1000)^2/2 = 0.449938, all zeros of H_t are real. Hence 0 <= Lambda(11.2.a.a) <= 0.449938.
(The identity 19/50 + (374/1000)^2/2 = 449938/10^6 is Lean-checked: L1, lean f1625618de.)

## Proof chain

**Step 0 (symmetry).** From eta(-1/tau) = sqrt(-i tau) eta(tau) (principal roots; DLMF 27.14.14 with a = 0, b = -1, c = 1, d = 0,
epsilon = 1, OPENED by REFEREE-THEOREM-1; also DLMF 23.18.5): f(-1/(11 tau)) = (-i 11 tau)(-i tau) f(tau) =
-11 tau^2 f(tau). With tau(u) = i e^{2u}/sqrt11 one has tau(-u) = -1/(11 tau(u)) and -11 tau(u)^2 = e^{4u} (Lean L4, lean
f1625618de), so Phi(-u) = 2 e^{-2u} e^{4u} f(tau(u)) = Phi(u). Phi is real (real a_n) and even, hence H_t(-conj z) = conj H_t(z) and
H_t(conj z) = conj H_t(z). Phi decays like exp(-2 pi e^{2|u|}/sqrt11).

**Step 1 (Dobner's class and the initial strip).** Dobner's S♯ (p. 7, OPENED: absolute convergence for Re s > 1; (s-1)^m F entire of
finite order; gamma = alpha Q^s prod Gamma(omega_i s + mu_i), Re mu_i >= 0; xi(s) = xi(1 - s)) holds with m = 0, Q = q, one factor
omega = 1, mu = 1/2. Absolute convergence and the Euler product for Re s > 1 rest on |alpha_p| = |beta_p| = 1 for p != 11 (Deligne,
La conjecture de Weil I, Publ. Math. IHES 43 (1974), Theoreme 8.2, OPENED by the proof seat and by REFEREE-THEOREM-1, OCR; Deligne
suffices; for elliptic curves the classical source is Hasse, J. reine angew. Math. 175 (1936), doi:10.1515/crll.1936.175.193, NOT
opened) and alpha_11 = 11^{-1/2} (a_11 = 1), with Hecke multiplicativity (LMFDB knowl
cmf.hecke_operator, OPENED: a_m(T_n f) = sum_{d | (m,n)} chi(d) d^{k-1} a_{mn/d^2}, and T_n f = a_n f for a normalised eigenform).
Entireness, finite order and the functional equation follow from Step 0 (REFEREE-THEOREM-1 fix 1): Phi decays doubly
exponentially on both sides, so H_0(z) = int Phi(u) e^{izu} du converges for every z and |H_0(x + iy)| <= int |Phi(u)| e^{|y||u|} du
<= C exp(C' |y| log(2 + |y|)), so H_0 is entire of order at most 1 and xi(s) = H_0(-i(2s - 1))/C_0 is entire of finite order; Phi
even gives H_0 even, i.e. xi(s) = xi(1 - s); and L = xi/gamma is entire of finite order because 1/Gamma is entire of order 1. With
the Mellin identity of the Statement this is Hecke's functional equation, derived here from DLMF 27.14.14 (PROVED-CITED). Hence xi(s) != 0 for Re s > 1 (convergent Euler product), and by
xi(s) = xi(1 - s) also for Re s < 0: all zeros of H_0 satisfy |Im z| <= 1. Lambda >= 0 is Dobner's Theorem 2 for F in S♯.

**Step 1' (de Bruijn's strip theorem).** Dobner Thm 3 (de Bruijn 1950, Thm 13; OPENED, p. 9): for phi conjugate-symmetric and
O(e^{-|u|^b}) with b > 2, if all zeros of G lie in |Im z| <= Delta then all zeros of G_t lie in |Im z| <= (max(Delta^2 - 2t, 0))^{1/2}.
With Delta = 1 and t = 19/50: the zeros of H_{19/50} satisfy |Im z| <= sqrt(1 - 0.76) = sqrt(6)/5 = 0.4898979...

**Step 2 (right tail; x >= 5000).** H_{19/50}(x + iy) != 0 for all x >= 5000 and float(0.374) <= y <= float(0.49).
- Lemma: tail/TAIL-LEMMA-EC.md v2 (sha256 eafe57f2...), Theorem T (box criterion, sections 3-4.8) with Table 3 constants (N = 20000,
  N1 = 768, P = {2,3,5} deformed mollifier, AFE weight A = 3, X = 1, T_min = 1500). Ingredients: the weight-1 template's Gaussian
  average identity H_t = C_0 int w(v) xi(s_v) dv and three-region split; Lemma EM (phase-free Euler mollifier; idea Polymath15
  arXiv:1904.12438 section 8.5, OPENED); Lemma A (explicit smoothed approximate functional equation with the non-even weight
  G(w) = exp(w^2/9 - i pi w/2), proved in full; mechanism as Pearce-Crump arXiv:2609.39706 Lemma 2.1, OPENED); Lemma MA (exact glued
  decomposition); Stirling with remainder (DLMF 5.11(ii), 5.6.6, OPENED); Palojarvi-Zhao arXiv:2508.03023 v2 Lemma 3.3 at
  mu = (1/2, 3/2) (OPENED; Lemma 3.2 needs only Re mu_j >= -1/2); Step 9 B(6/5) <= 5.26883 from the Hecke recursion and Deligne.
- Sweep: BAR-E1-TAIL 446a37f433, settled HOLD. 694 contiguous T-boxes from T = 2500 to T = 10^12 (x = 5000 to 2 x 10^12), each with
  16 y-subboxes of [float(0.374), float(0.49)]; every subbox margin > 0, smallest 0.124299122 (T in [3211.1, 3311.5]); chain, y-edges
  and instrument hashes checked by the sealed scorer.
- Step-10 handover (T >= 10^12, i.e. x >= 2 x 10^12): the template's P1..P7 with mu = 1/2 (TAIL-LEMMA-EC section 4.10):
  1 - P1 - P2 >= 0.99999999994 > 0.23354 >= P3 + ... + P7; vertices <= 5.1869 < Lam(T1) - delta >= 13.49604; arguments of B >= 2.8192 > 1;
  every factor decreases in T (step10_ec_out.json; BAR-E1 P2).
- Instrument checks inside BAR-E1: truth control (lemma lower bound <= certified |H| at x = 5000, 10000, y = 0.374, 0.49; 8/8; two-sided
  check holds), PARI oracle for Lemma A (U(sigma, T) >= PARI |L| at 20 points, smallest ratio 3.03), 6(e) teeth, forced resume,
  wrong-lambda_2 null.

**Step 3 (finite region; 0 <= x <= 5000).** H_{19/50} has no zero in the closed rectangle [0, 5000] x [374/1000, 1/2].
- BAR-E2-MAIN 16ed9a10d6, settled HOLD. Certified winding number 0: sum of argsums 1.506e-53, enclosure radius 6.34e-7 (|A| + R < pi).
  50 walks (pieces from the sealed generator; 402 sub-segments; 73,995 ball evaluations; 14.24 core-hours), all exit 0, one hash
  header per walk equal to the pinned evaluator and walker, no resume. Run with 6 walkers at once (fix 5(d)): doctrine #40 caps this
  at two and the bar left the count to the coordinator; the ruling (6 workers, decided 14:00 before launch) was recorded late in
  LOG.md (entry 21:03) and is disclosed here as a slip. The worker count does not enter any certified quantity.
- Evaluator cert/cert_core_ec.py (its docstring still says "DRAFT PORT (not sealed, not refereed)"; the file is pinned and left
  unchanged; it has since had a referee read, REFEREE-THEOREM-1 item 2a; fix 5(e)) (port of the A45 cert_core.py to eta(z)^2 eta(11z)^2: e^{2w}, majorant C Im(tau)^{-1} with
  C = 11^{-1/2} S^4, eta-product q-side majorant, weight in the tail conditions); trapezoid rule on a shifted contour with the
  Trefethen-Weideman bound (SIAM Rev. 56 (2014) Thm 5.1, opened for the A45 record), order-12 Taylor plus Cauchy cone condition per step.
  Walker cert/cert_wind_ec.py = the A45 walker importing the new core.
- Combiner e2/cert_combine_e2.py re-derives every walk's sub-segments from the sealed path, checks each checkpoint chain against them,
  ties the last checkpoint to the walk's JSON, checks every log's hash header, then exact coverage of the four edges: all checks True.
  It checks structure and consistency, not the step arithmetic of the walks, which rests on the certified walker (fix 2b(iii); the
  docstring phrase "trusts nothing a walk declares" overstates this). It closes the A45 caveat (no checkpoint-chain check).
  Hardening after REFEREE-THEOREM-1 (BAR-E2-MAIN-amend1 b01b358ea8, sealed before running): the combiner now also requires every
  piece path to have exactly two points and records the evaluator form (run_e2.sh sets ECDBN_FORM=11a; evaluator default 11a). On the
  existing run it HOLDS with identical numbers, and negative tests N0-N7 behave as required (N7, a detour path with the right end
  points, fails on the new check). All 50 sealed paths had two points. Negative tests N0-N6 on copies of the run behave as required (each fails on the check
  it targets). Low positive control [5,15] x [-1/5,1/5]: winding 1 (= the blind replicator's count).

**Step 4 (cover and edges).**
- 0 <= x <= 5000, 374/1000 <= y <= 1/2: Step 3 (closed rectangle; the cone certificate also gives H != 0 on its boundary).
- x >= 5000, float(0.374) <= y <= float(0.49): Step 2 (x = 5000 is in both).
- y > sqrt(6)/5: Step 1'. The slab sqrt(6)/5 < y <= float(0.49) lies inside both tops: float(0.49) = 2206763817411543/2^52 < 49/100 and
  its square exceeds 24/100 = 1 - 2(19/50) (Lean, lean 87790168f4); 1/2 > sqrt(6)/5 (Lean L2b, f1625618de).
- Lower edge: Step 2 reaches down to float(0.374) = 3368692521273131/2^53 < 374/1000 (Lean L3, f1625618de); Step 3 has its lower edge
  exactly at 374/1000. So every point with x >= 0 and 374/1000 <= y <= sqrt(6)/5 is covered.
- x < 0 or y < 0: the two symmetries of Step 0.
- Hence every zero of H_{19/50} has |Im z| < 374/1000.

**Step 5 (de Bruijn, second use).** Dobner Thm 3 applied to phi = e^{(19/50) u^2} Phi (conjugate-symmetric, still O(e^{-|u|^b}),
b > 2), as in Dobner's proof of his Thm 1 (p. 11) with Delta = 374/1000: all zeros of H_t are real for t >= 19/50 + (374/1000)^2/2 =
0.449938 (Lean L1). The lower bound Lambda >= 0 is Dobner Thm 2. QED.

## Controls (independent of the certificate)
- **BAR-E3-HIGHX 11be696a5e HOLD**: at the far end of the walked region, certified winding of H_{19/50} around [4996, 5000] x [-1/2, 1/2]
  is 5 (argsum 10 pi +- 5.4e-27, 85 points), equal to the 5 real sign changes found by PARI (Gaussian average of lfunlambda, sealed before
  the walk); a walk along the real axis through the bracket (4996.2, 4996.3) is refused ("cannot certify step"); PARI and the lab
  evaluator agree at 5000 + i/2 to 2.0e-18. Disclosed: two PARI instrument faults before the seal (an inexact-zero accumulator).
- **BAR-E4-XCHECK 2ad8985b8d HOLD**: the lab evaluator's balls overlap a blind replicator's certified Arb balls (real-line Fourier
  quadrature from the q-expansion, no shared code) at all 10 points (x up to 9000; t = 19/50, 21/50, 0); worst relative gap 4.0e-34;
  windings 1 on [5,15] x [-1/5,1/5] and 4 on [8996,9000] x [-1/2,1/2] equal the blind counts; a perturbed a_2 fails 10/10.
- **BAR-E5-BOXBLIND 44115d1905 (+ amendment 88257d677c) HOLD**: a blind re-implementation of box_margin from the lemma text certifies
  every reported box with x >= 5000 (0.3604 at 5000 up to 0.9409 at 124000; ours 0.1674 to 0.9341); the pieces with a shared
  derivation agree within 5% (ERR_M, MID_A, MID_M, rho MID_B at x = 5000); our E_A (0.1255) and rho E_B (0.3861) are >= the blind seat's
  independently derived bounds (0.0538, 0.2782). Disclosed: the blind seat saw the printed margins of the lemma text.
- **BAR-E0-PROBE 4a8ce36e5e HOLD**: confirmation of the 0.15 rule at X_T = 5000 (values disclosed before sealing) and the walker rate
  (8.08 points per unit, 1.22 s per point at x ~ 5000).

## Status (honest)
- CERTIFIED (interval or ball arithmetic, under sealed bars, settled HOLD): Step 2 sweep (BAR-E1), Step 10 numbers (BAR-E1 P2),
  Step 3 winding and coverage (BAR-E2).
- PROVED (written proof): Theorem T, Lemma EM, Lemma A, Lemma MA and the weight-2 adaptations of the template's Steps 1-10
  (TAIL-LEMMA-EC v2); Step 0 symmetry; the cover.
- PROVED in Lean 4 + Mathlib (lab.py lean PASS, standard axioms only): L1-L4 (f1625618de: bound identity, top edges, float(0.374) edge,
  11a evenness algebra), LE1-LE9 (bada2bfa3b: split identities, completion identity, Step 10 square inequality, Chebyshev bound,
  Lemma EM inequalities, E3 log step, sub-range tiling), float(0.49) edge (87790168f4). Teeth: a wrong top edge FAILS (ECDBNTeeth.lean).
- PROVED-CITED (outside theorems; all OPENED unless marked): de Bruijn Thm 13 via Dobner Thm 3; Dobner Thm 2 (Lambda >= 0); Deligne
  Thm 8.2 (OPENED; Hasse 1936 NOT opened and not needed); Hecke multiplicativity (LMFDB knowl cmf.hecke_operator); the eta
  transformation (DLMF 27.14.14) and, from it, entireness and the functional equation (Step 1); DLMF 5.11 and 5.6.6; Palojarvi-Zhao v2
  Lemma 3.3; Trefethen-Weideman Thm 5.1 (p. 400).
- Instrument assumptions (REFEREE-THEOREM-1 fix 2a(i)): correct rounding of MPFR 4.2.2 / MPC 1.4.0 (gmpy2 2.3.1); libm
  exp/expm1/asin/sqrt/sin within 1 ulp (sin enters cosmin and cosp of the evaluator's contour); mpmath 1.3.0 `iv` outward-rounded
  interval arithmetic (the evaluator's majorant integrals, as in A45); Arb (python-flint 0.9.0) elementary functions rigorous,
  evaluated at exact endpoints where monotone (TAIL-LEMMA-EC G4); PARI only as a reference, never a certified step.
- Cone-factor note (fix 2a(ii)): cauchy_bound uses the float theta and the float contour pi/4 - dp; their relative offsets (about
  1e-12 or less, referee's estimate) are absorbed by the 0.98 cone factor and by the >= 1% slack of each 0.01 Riemann cell of the
  majorant sums.
- Review depth: AI-refereed only, NOT human-refereed (no human expert has checked any part). The tail lemma had two AI referee reads (REFEREE-TAIL-1 hostile: CORRECT with paperwork
  fixes, all applied in v2; REFEREE-TAIL-2-CROSS against a blind twin derivation: CORRECT) plus a blind re-implementation (BAR-E5). The
  evaluator port (REFEREE-THEOREM-1 item 2a: CORRECT WITH FIXES, all applied), the E2 combiner (item 2b: CORRECT WITH FIXES, hardened
  under BAR-E2-MAIN-amend1) and this assembled theorem (REFEREE-THEOREM-1: ACCEPT WITH FIXES; the referee re-ran piece e2_right and
  the tightest E1 box, both identical to the sealed runs) have one AI referee read each, besides the numerical cross-checks.
- Novelty (fix 5(c)): at the prior-art gate's search floor (<SEATS>/ec-dbn-gate/PRIOR-ART.md, verdict OPEN) no
  explicit Lambda < 1/2 was found for any newform of weight >= 2. Floor dates: arXiv API through 2026-11-04; Zenodo through the
  morning of 2026-11-29. Later Zenodo check (REFEREE-THEOREM-1, 2026-11-29): record 24653132 (OPENED, ch. 21) gives only
  0 <= Lambda_Delta <= 1/8, the classical bound in its x = z/2 scale; record 24664488 (ABSTRACT) bounds zeta only. Not covered: Zenodo
  24653129 sections I.15.1.5-6 (NOT opened); arXiv 2026-11-04 to 11-29 seen only through snippet-level searches (no newform hit).
  A search floor is not a clearance; no "first" claim beyond it.

## Seals (lab ledger)
| bar | seal | verdict |
|---|---|---|
| BAR-E4-XCHECK | 2ad8985b8d | HOLD |
| BAR-E0-PROBE | 4a8ce36e5e | HOLD |
| BAR-E1-TAIL | 446a37f433 | HOLD |
| BAR-E2-MAIN (+ amend1 b01b358ea8, A1-A3 HOLD, not separately settled) | 16ed9a10d6 | HOLD |
| BAR-E3-HIGHX | 11be696a5e | HOLD |
| BAR-E5-BOXBLIND (+ amend1 88257d677c) | 44115d1905 | HOLD |
Lean: f1625618de (PASS; first attempt 61b2f51f8c FAILED on a surplus tactic, statements unchanged), bada2bfa3b (PASS), 87790168f4 (PASS).

## Hashes (sha256)
| file | sha256 |
|---|---|
| tail/TAIL-LEMMA-EC.md (v2) | eafe57f2541dbcca2527b9142b3eaa7c5cf6e83347f4691a08542a0cf8b5a803 |
| tail/tail_ec.py | 7885c596201bdff75b4672a5a59f1ad930f9a892886ac21049201d4d1dcae09c |
| tail/sweep_e1.py | ed5c227b34c163eed718c0cfc88374ccdaaa9b5e44d219a815ff19241dfe74d7 |
| tail/step10_ec.py | f52c6de07be4f151f8eb5dd358ce2479391bb88c7a2765943907062069878f8e |
| tail/BAR-E1-TAIL.md | 3c494db8236a347cca01f4921f95cb8a865f538829f068d48c65471365fa34f7 |
| tail/verdict_e1.py | 63c4152e485004228d65926f0128826dbb6c0cc1b2bd2c65a0cc4d203a523e6f |
| tail/e1/verdict_e1.json | d963fc5bec84d7a2b86a8b0fd944ec40f638aa77e3ed4657735e4a7f5ad13b90 |
| tail/step10_ec_out.json | ccd5fefb7f2cb714630dcfb0f250ceea1187c936823c330b71f462e516ea7008 |
| tail/e1/oracle_cmp.json | 8562170001b0fe017a6e48474b211e5a95ca707ce00c2cdd79be3eea2c38f396 |
| tail/ctl_e1_out.json | 2254cf2cb7804a1bf48b3dcd00bcc904f5c0cd7438b4ef675e20b3a9e5edb19c |
| cert/cert_core_ec.py | 6657436467dab218fe9464a6b198590fe47d887b6b9175aad7b458b28a6e901d |
| cert/cert_wind_ec.py | 022cb66540f04da943f06c3174c9a8eead9ee5f166093c4c366768f71c518c06 |
| e2/BAR-E2-MAIN.md | 82f30555258fb4074e24f8d3741b8acabc51a1d7263c066bddb73f9ac929e201 |
| e2/pieces_e2.txt | 4612bfaf8339f4d3bb795bd3cc9054398cb09ada942d015fcf3152b4bf97226b |
| e2/make_pieces_e2.py | d27a3edb7ef986c065ae6922294ceb8846924679932e376f9dc621f800792348 |
| e2/cert_combine_e2.py | cbdb62b4f25153a347c9e218fc8bcb2214cac72d6841c82c81be3d5338c2d182 |
| e2/negtests_e2.py | 153dc2543b0bbd8d0372b789658536ee7269532736f7a6920160797e569892b1 |
| e2/verdict_e2.py | 1a4d47393832e70aadba8bc5a595abe5172361726c315c1432ff61723fa854ff |
| e2/run_e2.sh | b95a6fcca56d719cb2b084d7f34b03b930653d578105601a386025e715973ace |
| e2/verdict_e2.json | 790d0e07fd2d026c5f6ba22b0624c55ed411af9c2874a8b0c66b6d0ded538d64 |
| e2/run/combine.json | c1408cd5708bcfb891be1e07d7fd42810cef593a194395bb670993b240038711 |
| e2/negtest_main.json | d7c864b1efd5542525629b9d4ce108e748a435098a7f1345fe4dd71364225fbe |
| e2/low/wind_low_e2.json | 9f17c7500cd503465cb687ed016d0dcf43d9ca65cf755cedb495c5994dc2fdf2 |
| e0/BAR-E0-PROBE.md | b7684830ffc018292ea3794fc5fea5af30765371fea9ebd250c6694f245d4f6d |
| e3/BAR-E3-HIGHX.md | 96db9e5754d11bbeb6616b22a569d7b746bbe09d227d2ad5410474147fe5c380 |
| e3/score_e3.json | d407b228d325610ba1bd3842950db8429a83c2afc405bdcbc7653a55e070c3d9 |
| xcheck/BAR-E4-XCHECK.md | 44be33c4bb0583242c74b094f399eae336efbd3c6f948d0ed9212914d20157c5 |
| xcheck/results/verdict_e4.json | 1ef5b398d6fcf7935b115bf1d3f7996880f9cd44e7f9946de7400be5032835ed |
| e5/BAR-E5-BOXBLIND.md | 494b54c11e8c0a518ab549f10b9490c0a5825196aa067a6e704f0e075f981c8e |
| e5/BAR-E5-BOXBLIND-amend1.md | ff8eb176e77a221866ff38dfc5d5a43981a5002c3978a3a2c8026cf2ae0faed8 |
| e5/verdict_e5a1.json | a7ff98b1b0749ae582fd8b562548c139ff48c6e9004b8ff3a1206c689824772a |
| lean/ECDBNArith2.lean | f26a36c82107bf59d25bfc3d77a3176a4c8d70195e56738dde8a8b647f4d94bf |
| tail/lean/TailECArith.lean | f582491c034b0a39ade5a36ac95f30ae3de1663c22dbbea720a392214a754c13 |
| probe/an_11a_eta.npy (file) | 070da475d789126806f17d6930a91ef7100d2b3b2850acf92639b74708314bbd |
| tail/REFEREE-TAIL-1.md | d08cc95ed21ddeba65fd3dd47bac00f6d76300817198790fb59822955f7dd001 |
| tail/REFEREE-TAIL-2-CROSS.md | 5243c587bcc59d8c788148a0af79f2f176e53f542abfe583e9028ad89131b489 |
| REFEREE-THEOREM-1.md | eb7943e13d98d671735c5f81cad10951758371ac0f1963ca4dd9db49381a115d |
| e2/BAR-E2-MAIN-amend1.md, cert_combine_e2a.py, negtests_e2a.py, verdict_e2a.json | see e2/SHA256-amend1.txt |
| lean/ECDBNEdges.lean (87790168f4) | 32597641155d574e62cc0fcb5afee17b6545937cb6d63b28d6610bf2fb8a054e |

## Loose ends
1. Review is AI-only; release needs the owner's explicit yes after a publish gate.
2. Hasse 1936 is cited as not opened (Deligne Thm 8.2, opened, covers the bound).
3. Template sliver (TAIL-LEMMA-EC G6): the weight-1 tail_cert.py E_M grid ends at float(1.2) < 6/5; fixed in tail_ec.py; one-line
   note added to the A45 lab copy (rh-recon/AB/leadA/tail/G6-SLIVER-NOTE.md); public erratum line drafted, not pushed
   (ERRATUM-A45-DRAFT.md).
4. Lever, not used: the blind seat's own E_A / E_B bounds would certify from x = 4000 (BAR-E5 data); adopting them needs a referee.

## v2 change list (REFEREE-THEOREM-1, eb7943e13d)
| fix | change |
|---|---|
| 1 | entireness, finite order and the functional equation derived from Phi's two-sided doubly exponential decay and evenness (Step 1) |
| 2a(i) | instrument assumptions: mpmath 1.3.0 iv and libm sin added |
| 2a(ii) | cone-factor note for the float theta / contour in cauchy_bound |
| 2b(i)(ii) | combiner hardened under BAR-E2-MAIN-amend1 b01b358ea8 (two-point paths, N7 detour, form recorded): HOLDS |
| 2b(iii) | "trusts nothing" overstatement corrected (structure and consistency, not step arithmetic) |
| 3 | eta transformation cited to DLMF 27.14.14; Hecke's functional equation PROVED-CITED; Deligne OPENED; Hasse cited as not opened |
| 5(c) | novelty floor dates, Zenodo 24653132 / 24664488 check, what is not covered |
| 5(d) | 6 walkers at once disclosed with the late-recorded ruling (LOG.md 21:03) |
| 5(e) | evaluator docstring still says "not refereed"; file unchanged |
| overall | review stated as AI-only |
