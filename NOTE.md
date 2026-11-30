# An explicit de Bruijn–Newman bound below 1/2 for the elliptic curve 11a

Moki & Julio (AI-assisted). Version 1.0, 29 November 2026. Not refereed by a human expert.

> **Status words used in this note.**
> - **CERTIFIED:** a finite computation in interval or ball arithmetic, run under a pre-registered (sealed) pass/fail
>   rule and scored without moving the rule.
> - **PROVED:** a written proof in this note or in the bundle; "PROVED in Lean" means the statement was also checked
>   by Lean 4 + Mathlib with standard axioms only.
> - **PROVED-CITED:** a theorem of the literature, opened and quoted by us at the stated locator.
> - All review is by AI referee seats. **No human expert has checked any part of this note.**

---

## In plain words

Every L-function carries a "heat dial" t. Turning the dial up smooths the function and pushes its zeros onto one line.
The smallest setting at which every zero already sits on the line is the de Bruijn–Newman constant Λ. It is known that
Λ ≥ 0, and classical theory gives Λ ≤ 1/2 for free.

For the L-function of the elliptic curve of conductor 11 we prove **Λ ≤ 0.449938**. The argument has the same shape as
our weight-1 record. At t = 0.38 a 1950 theorem of de Bruijn already keeps every zero within 0.4899 of the line. A
computer proof then shows there are no zeros between 0.374 and 0.4899: by a walk around a rectangle near the start of
the line (x up to 5000), and by a written far-out estimate checked box by box from 5000 to 2·10¹², with a monotone
argument beyond. So every zero is within 0.374, and one more turn of the dial by 0.374²/2 puts them all on the line.

All numbers are in the z-scale of Polymath15 and Dobner (s = (1 + iz)/2; classical bound 1/2). In the x = z/2 scale of
Andrade, Chang and Miller every Λ is 4 times smaller (classical 1/8; our bound would read 0.1124845).

What this is not: it is not a statement about the Riemann hypothesis, the generalised Riemann hypothesis for this curve,
or the Birch and Swinnerton-Dyer conjecture. It concerns the same L-function as BSD and proves none of them. The gain
over 1/2 is modest and much weaker than the degree-1 bounds known for real Dirichlet characters.

## Abstract

Let f = η(z)²η(11z)² be the weight-2 newform 11.2.a.a of the elliptic curve 11a1, with completed L-function
ξ(s) = (√11/2π)^s Γ(s + 1/2) L(s) = ξ(1 − s). Following Dobner, define the heat-flow deformation H_t of ξ and its
de Bruijn–Newman constant Λ ≥ 0. We prove Λ ≤ 19/50 + (374/1000)²/2 = 0.449938. The proof combines de Bruijn's strip
theorem (in the form of Dobner's Theorem 3) twice with a computer proof that H_{19/50} has no zeros with
0.374 ≤ Im z ≤ √6/5: a certified winding number on the rectangle [0, 5000] × [0.374, 0.5], and an explicit right-tail
lemma (Euler mollifier, explicit smoothed approximate functional equation, glued middle range) checked in interval
arithmetic for 5000 ≤ x ≤ 2·10¹² and by monotonicity beyond. At our dated search floor this is the first explicit
de Bruijn–Newman bound below 1/2 for a newform of weight ≥ 2.

---

## 1. Statement and normalisation

- f = 11.2.a.a = η(z)²η(11z)² = Σ a_n qⁿ, the newform of E: y² + y = x³ − x² − 10x − 20 (Cremona 11a1); a_n ∈ Z. The
  LMFDB newform page records that this newform spans S_2^new(Γ_0(11)), its eta-product expression, Atkin–Lehner sign −1
  and analytic rank 0. The coefficients are double-sourced: PARI's `ellan` and the exact eta-product expansion agree for
  n ≤ 2·10⁶ (`bundle/probe/ap_big.py`).
- λ_n = a_n n^{−1/2}, L(s) = Σ λ_n n^{−s}, q = √11/(2π), γ(s) = q^s Γ(s + 1/2), ξ(s) = γ(s)L(s), entire,
  ξ(s) = ξ(1 − s) (root number +1).
- Φ(u) = 2e^{2u} f(ie^{2u}/√11), H_t(z) = ∫_R e^{tu²} Φ(u) e^{izu} du. Then H_0(z) = C_0 ξ((1 + iz)/2) with
  C_0 = q^{1/2} > 0 (Mellin transform); numerically H_0(z) = Λ_PARI(1 + iz/2)/2 to about 10⁻¹⁸ at five points and against
  an independent replicator. H_t is Dobner's H_t (arXiv:2005.05142, eq. (6)) up to the positive constant C_0, which moves
  no zero.

**Theorem.** For every t ≥ 19/50 + (374/1000)²/2 = 0.449938, all zeros of H_t are real. Hence
0 ≤ Λ(11.2.a.a) ≤ 0.449938. (The identity 19/50 + (374/1000)²/2 = 449938/10⁶ is PROVED in Lean.)

## 2. Proof

**Step 0 (symmetry).** From η(−1/τ) = √(−iτ) η(τ) (principal roots; DLMF 27.14.14 with a = 0, b = −1, c = 1, d = 0,
ε = 1; also DLMF 23.18.5): f(−1/(11τ)) = (−i·11τ)(−iτ) f(τ) = −11τ² f(τ). With τ(u) = ie^{2u}/√11 one has
τ(−u) = −1/(11τ(u)) and −11τ(u)² = e^{4u} (PROVED in Lean), so Φ(−u) = 2e^{−2u}e^{4u}f(τ(u)) = Φ(u). Φ is real (real a_n)
and even, hence H_t(−z̄) = conj H_t(z) and H_t(z̄) = conj H_t(z). Φ decays like exp(−2π e^{2|u|}/√11).

**Step 1 (Dobner's class; the initial strip).** Dobner's class S♯ (p. 7: absolute convergence for Re s > 1;
(s − 1)^m F entire of finite order; γ = αQ^s Π Γ(ω_i s + μ_i), Re μ_i ≥ 0; ξ(s) = ξ(1 − s)) holds with m = 0, Q = q, one
factor ω = 1, μ = 1/2. Absolute convergence and the Euler product for Re s > 1 rest on |α_p| = |β_p| = 1 for p ≠ 11
(Deligne, Weil I, Théorème 8.2) and α_11 = 11^{−1/2} (a_11 = 1), with Hecke multiplicativity (LMFDB knowl
cmf.hecke_operator). Entireness, finite order and the functional equation follow from Step 0: Φ decays doubly
exponentially on both sides, so H_0(z) converges for every z and |H_0(x + iy)| ≤ C exp(C′|y| log(2 + |y|)); H_0 is entire
of order at most 1, ξ(s) = H_0(−i(2s − 1))/C_0 is entire of finite order, evenness of Φ gives ξ(s) = ξ(1 − s), and
L = ξ/γ is entire of finite order because 1/Γ is entire of order 1. With the Mellin identity this is Hecke's functional
equation, derived here from DLMF 27.14.14 (PROVED-CITED). Hence ξ(s) ≠ 0 for Re s > 1 (convergent Euler product) and,
by ξ(s) = ξ(1 − s), for Re s < 0: all zeros of H_0 satisfy |Im z| ≤ 1. Λ ≥ 0 is Dobner's Theorem 2.

**Step 1′ (de Bruijn's strip theorem).** Dobner, Theorem 3 (de Bruijn 1950, Theorem 13; p. 9): for φ conjugate-symmetric
and O(e^{−|u|^b}) with b > 2, if all zeros of G lie in |Im z| ≤ Δ then all zeros of G_t lie in
|Im z| ≤ (max(Δ² − 2t, 0))^{1/2}. With Δ = 1 and t = 19/50 the zeros of H_{19/50} satisfy
|Im z| ≤ √(1 − 0.76) = √6/5 = 0.4898979...

**Step 2 (right tail, x ≥ 5000).** H_{19/50}(x + iy) ≠ 0 for all x ≥ 5000 and float(0.374) ≤ y ≤ float(0.49).
- *Lemma* (`bundle/tail/TAIL-LEMMA-EC.md`, v2), Theorem T (box criterion) with its Table 3 constants (N = 20000,
  N_1 = 768, a mollifier over the primes {2, 3, 5}, AFE weight parameter A = 3, X = 1, T_min = 1500). Ingredients: the
  Gaussian-average identity H_t = C_0 ∫ w(v) ξ(s_v) dv and a three-region split from our weight-1 template; Lemma EM
  (a phase-free Euler mollifier; idea from Polymath15, §8.5); Lemma A (an explicit smoothed approximate functional
  equation with the non-even weight G(w) = exp(w²/9 − iπw/2), proved in full; the mechanism is as in Pearce-Crump,
  arXiv:2609.39706, Lemma 2.1); Lemma MA (an exact glued decomposition of the middle range); Stirling with remainder
  (DLMF 5.11(ii), 5.6.6); Palojärvi–Zhao, arXiv:2508.03023 v2, Lemma 3.3 at μ = (1/2, 3/2); and the bound
  B(6/5) ≤ 5.26883 from the Hecke recursion and Deligne.
- *Sweep* (CERTIFIED, sealed BAR-E1-TAIL, HOLD). 694 contiguous boxes in T = x/2 from T = 2500 to T = 10¹² (x = 5000 to
  2·10¹²), each with 16 sub-boxes in y covering [float(0.374), float(0.49)]; every sub-box margin is positive, the
  smallest 0.124299122 (T in [3211.1, 3311.5], i.e. x from 6,422 to 6,623). The chain of boxes, the y-edges and the
  instrument hashes are checked by the sealed scorer.
- *Beyond T = 10¹²* (the template's P1–P7 with μ = 1/2): 1 − P1 − P2 ≥ 0.99999999994 > 0.23354 ≥ P3 + ... + P7; every
  vertex of the relevant exponent is at most 5.1869, below Λ(T_1) − δ ≥ 13.49604; every argument of B is at least
  2.8192 > 1; every factor decreases in T (`bundle/tail/step10_ec_out.json`).
- *Instrument checks inside the same bar:* the lemma's lower bound lies below the certified |H| at x = 5000 and 10000,
  y = 0.374 and 0.49 (8 of 8); Lemma A's bound U(σ, T) exceeds PARI's |L| at 20 points (smallest ratio 3.03); a forced
  resume; a wrong-λ_2 null that fails.

**Step 3 (finite region, 0 ≤ x ≤ 5000).** H_{19/50} has no zero in the closed rectangle [0, 5000] × [374/1000, 1/2].
- CERTIFIED (sealed BAR-E2-MAIN, HOLD, and its hardening amendment, HOLD): winding number 0. The sum of the argument
  increments is 1.506·10⁻⁵³ with enclosure radius 6.34·10⁻⁷ (|A| + R < π). 50 walks (pieces from a sealed generator;
  402 sub-segments; 73,995 ball evaluations; 14.24 CPU-hours), all exited 0, one hash header per walk equal to the pinned
  evaluator and walker, no resume.
- *Evaluator* (`bundle/cert/cert_core_ec.py`): H_t by the trapezoid rule on a shifted contour, with the error bound of
  Trefethen–Weideman (SIAM Rev. 56 (2014), Theorem 5.1, p. 400), in MPFR/MPC ball arithmetic; the majorant
  |f(τ)| ≤ C Im(τ)^{−1} with C = 11^{−1/2} S⁴ and an eta-product bound on the q-side. *Walker*
  (`bundle/cert/cert_wind_ec.py`): every step certified by an order-12 Taylor bound plus a Cauchy cone condition
  |H(z) − H(p)| < |H(p)|, so the argument cannot jump by π or more between nodes.
- *Combiner* (`bundle/e2/cert_combine_e2a.py`): re-derives every walk's sub-segments from the sealed path, checks each
  checkpoint chain against them, ties the last checkpoint to the walk's result, checks every log's hash header and that
  every piece path has exactly two points, records the evaluator form, then checks exact coverage of the four edges. It
  checks structure and consistency, not the step arithmetic of the walks, which rests on the certified walker. Negative
  tests N1–N7 (a removed piece, a missing walk, a duplicated piece, a broken checkpoint, an altered result, a wrong t, a
  detour path) each fail on the check they target, and the unaltered copy N0 holds.
- *Disclosed:* the 50 walks ran 6 at a time. The lab's own rule caps concurrent jobs at two; the ruling to run 6 was made
  before the launch but recorded in the lab log only afterwards. The worker count enters no certified quantity.

**Step 4 (cover and edges).**
- 0 ≤ x ≤ 5000, 374/1000 ≤ y ≤ 1/2: Step 3 (closed rectangle; the cone certificate also gives H ≠ 0 on its boundary).
- x ≥ 5000, float(0.374) ≤ y ≤ float(0.49): Step 2 (x = 5000 is in both).
- y > √6/5: Step 1′. The slab √6/5 < y ≤ float(0.49) lies inside both tops: float(0.49) = 2206763817411543/2⁵² < 49/100
  and its square exceeds 24/100 = 1 − 2·(19/50); 1/2 > √6/5 (both PROVED in Lean).
- Lower edge: Step 2 reaches down to float(0.374) = 3368692521273131/2⁵³ < 374/1000 (PROVED in Lean); Step 3 has its
  lower edge exactly at 374/1000.
- x < 0 or y < 0: the two symmetries of Step 0.
- Hence every zero of H_{19/50} has |Im z| < 374/1000.

**Step 5 (de Bruijn, second use).** Dobner's Theorem 3 applied to φ = e^{(19/50)u²}Φ (conjugate-symmetric, still
O(e^{−|u|^b}), b > 2), as in Dobner's proof of his Theorem 1 (p. 11), with Δ = 374/1000: all zeros of H_t are real for
t ≥ 19/50 + (374/1000)²/2 = 0.449938. The lower bound Λ ≥ 0 is Dobner's Theorem 2. ∎

## 3. Controls (independent of the certificate)

- **High-x control** (sealed BAR-E3-HIGHX, HOLD). At the far end of the walked region the certified winding of
  H_{19/50} around [4996, 5000] × [−1/2, 1/2] is 5 (argument sum 10π ± 5.5·10⁻²⁷, 85 points), equal to the 5 real sign
  changes found by PARI/GP (a Gaussian average of `lfunlambda`, sealed before the walk); a walk along the real axis
  through the bracket (4996.2, 4996.3) is refused ("cannot certify step"); PARI and the lab evaluator agree at
  5000 + i/2 to 2.0·10⁻¹⁸. Disclosed: two PARI instrument faults before the seal (an inexact-zero accumulator).
- **Blind evaluator cross-check** (sealed BAR-E4-XCHECK, HOLD). The lab evaluator's balls overlap a blind replicator's
  certified Arb balls (real-line Fourier quadrature from the q-expansion, no shared code) at all 10 points (x up to 9000;
  t = 19/50, 21/50, 0); worst relative gap below 4.1·10⁻³⁴; windings 1 on [5, 15] × [−1/5, 1/5] and 4 on
  [8996, 9000] × [−1/2, 1/2] equal the blind counts; a perturbed a_2 fails at 10 of 10.
- **Blind box test** (sealed BAR-E5-BOXBLIND and amendment, HOLD). A blind re-implementation of the box test from the
  lemma text certifies every reported box with x ≥ 5000 (0.3604 at 5000 up to 0.9409 at 124,000; ours 0.1674 to 0.9341);
  the pieces with a shared derivation agree within the sealed tolerance (5%, or 0.005 of the main term; the largest
  relative gap, 21%, is on the smallest piece, ERR_M 0.0063 against 0.0052); our E_A and ρE_B error terms at x = 5000
  (0.1254 and 0.3861, as shares of the main term) are larger than the blind seat's independently derived bounds for the
  same terms (0.0538 and 0.2783). Disclosed: the blind seat saw the printed
  margins of the lemma text.
- **Probe** (sealed BAR-E0-PROBE, HOLD). The far-region start X_T = 5000 (the margin rule was confirmed there, with
  values disclosed before sealing) and the walker rate (8.08 points per unit, 1.22 s per point at x ≈ 5000).

## 4. Status, assumptions and review

- **CERTIFIED:** the Step 2 sweep and the Step 2 numbers beyond T = 10¹² (BAR-E1); the Step 3 winding and coverage
  (BAR-E2 and its amendment).
- **PROVED:** Theorem T, Lemma EM, Lemma A, Lemma MA and the weight-2 adaptations of the template's Steps 1–10; Step 0;
  the cover. **PROVED in Lean 4 + Mathlib** (standard axioms only): the bound identity, the top edges, the float(0.374)
  edge, the evenness algebra, the float(0.49) edge, and nine arithmetic steps of the lemma (split identities, the
  completion identity, the Step 10 square inequality, a Chebyshev bound, the Lemma EM inequalities, a log step, a
  sub-range tiling). A wrong top edge fails in Lean, as it must.
- **PROVED-CITED** (all opened): de Bruijn's Theorem 13 via Dobner's Theorem 3; Dobner's Theorem 2; Deligne's
  Théorème 8.2; Hecke multiplicativity (LMFDB); the eta transformation (DLMF 27.14.14) and from it entireness and the
  functional equation; DLMF 5.11 and 5.6.6; Palojärvi–Zhao v2 Lemma 3.3; Trefethen–Weideman Theorem 5.1.
- **Instrument assumptions:** correct rounding of MPFR 4.2.2 and MPC 1.4.0 (gmpy2 2.3.1); libm exp, expm1, asin, sqrt
  and sin within 1 ulp; mpmath 1.3.0 `iv` outward-rounded interval arithmetic (the evaluator's majorant integrals); Arb
  (python-flint 0.9.0) elementary functions rigorous, evaluated at exact endpoints where monotone; PARI/GP only as a
  reference, never in a certified step. The evaluator's Cauchy bound uses a float angle and a float contour; their
  relative offsets (about 10⁻¹² or less) are absorbed by its 0.98 cone factor and the at least 1% slack of each cell of
  its majorant sums.
- **Review depth: AI referee seats only, no human expert.** The tail lemma had two AI referee reads (a hostile read:
  correct, with paperwork fixes, all applied; a cross-read against a blind twin derivation: correct) and a blind
  re-implementation (BAR-E5). The evaluator, the combiner and this assembled theorem had one AI referee read each
  (accept with fixes, all applied; the referee re-ran one walk and the tightest tail box, both identical to the sealed
  runs). Reports: `bundle/REFEREE-THEOREM-1.md`, `bundle/tail/REFEREE-TAIL-1.md`, `bundle/tail/REFEREE-TAIL-2-CROSS.md`.
- **Correction to our earlier record.** The weight-1 template's tail check ends its E_M grid at the float 1.2 < 6/5,
  leaving a σ-slice of width about 4·10⁻¹⁷ outside the written bound; its share is about 10⁻¹⁷ of the main term against
  margins of at least 0.78, so that record's Theorem 1 is unchanged. The weight-2 code here closes the grid at 6/5.

## 5. Prior art and search floor

- **Degree 1:** Polymath15 (arXiv:1904.12438, Theorem 1.1: Λ ≤ 0.22 for zeta); Freire, González-Riquelme, Muñoz, Poblete,
  Salinas (arXiv:2610.27343; preprint: Λ ≤ 953/3200 = 0.2978125 in v1 of 19 October 2026 for primitive real characters
  of conductor 3 to 400, improved to 95241/320000 = 0.297628125 in v2 of 20 November 2026).
- **Setting:** Dobner (arXiv:2005.05142: the constant on S♯ and Λ ≥ 0; no bound below 1/2 in degree 2); Andrade–Chang–
  Miller (arXiv:1310.3477, §2.4, Lemma 2.3: the constant for holomorphic newforms with even functional equation, with
  s = 1/2 + ix; no numerical upper bound).
- **Our weight-1 record:** Moki & Julio, Zenodo 10.5281/zenodo.24318337 (v1.0.1): Λ ≤ 0.449938 for η(z)η(23z) and
  Λ ≤ 0.489938 for η(2z)η(22z), both weight 1.
- **Certified zeros:** Hiary–Ireland–Kyi (arXiv:2408.00187, §7) verify the Riemann hypothesis for Δ to height 84 and
  for the conductor-37 curve to height 90; far too low to imply a bound below 1/2 by themselves. Our proof does not use
  them.
- **Search floor.** At the search floor of our prior-art gate no explicit Λ < 1/2 was found for any newform of weight
  ≥ 2. Floor dates: arXiv API through 2026-11-04; Zenodo through the morning of 2026-11-29. A later Zenodo check the same
  day: record 24653132 (opened, chapter 21) gives only 0 ≤ Λ_Δ ≤ 1/8, the classical bound in its x = z/2 scale. Not
  covered: sections I.15.1.5–6 of Zenodo record 24653129 (not opened); arXiv from 2026-11-04 to 2026-11-29 was seen only
  through searches (no newform hit; an arXiv API query on 2026-11-29 still returned 2026-11-04 as the newest matching
  entry). A search floor is not a clearance; we make no "first" claim beyond it.

## 6. Methods and verification protocol

- **Sealed predictions.** Six bars (E0–E5), each written and hashed before its run and settled HOLD; two amendments,
  each sealed before the data it covers. Disclosures are on record in the scorecard (`SCORECARD.md`) and the bars.
- **Supplementary material.** `bundle/README.md` (layout and commands), `bundle/STATUS.md` (status of every claim),
  `PATCHES.md` (every change made to a copied file), `bundle/CLEANROOM.md` (a rebuild in a fresh folder), `bundle/seals/`
  (sealed hashes). The proof record behind this note is `bundle/THEOREM-EC.md` (version 2), with every file hash.

## Open doors

What this note leaves open. None of it bears on BSD or the Riemann hypothesis.

- **The barrier route.** Polymath15's criterion (Proposition 3.3 with de Bruijn's theorem) replaces the big rectangle by
  a zero-free band near the edge of the critical strip at t = 0 and a thin barrier watched for every t ≤ t_0 (to prove
  no sheep left the field, you count the sheep and check the fence). For 11a a search (not a full gate) found no
  published check of the t = 0 band to the needed height. A design estimates about a fourfold saving in computing here
  (it judges the new code and proofs not worth it for 11a alone) and about 20–50 instead of 200–300 CPU-hours for Δ.
  *Status:* UNTESTED observation from this work (design only). *Start here:* `bundle/barrier/DESIGN.md`; `bundle/cert/`.
  *Ceiling:* the same theorem by a second route, and an explicit bound below 1/2 for Δ.
- **A family of curves.** No step is special to conductor 11, but the coefficients, the eta-product evaluator and the
  level and bad-prime Euler factors in the far-region constants change from curve to curve. *Status:*
  UNTESTED observation from this work (not attempted). *Start here:* `bundle/cert/cert_core_ec.py`,
  `bundle/tail/tail_ec.py`, `bundle/probe/ap_big.py`. *Ceiling:* a table of bounds below 1/2 against the conductor; via
  the product lemma of our weight-1 record, bounds for products of such L-functions.
- **A general far-region lemma.** The blind twin's lemma depends on the form only through (k, N) and Deligne's bound
  (thresholds x ≈ 124,000 for 11a and 410,000 for Δ; 44,300 and 147,000 with a one-prime refinement). It is
  floating-point only, with two citations made from memory. *Status:* UNTESTED observation from this work (not
  certified). *Start here:* `bundle/blind-seats/twin/TAIL-LEMMA-TWIN.md`. *Ceiling:* one certified lemma for every
  newform.
- **X_T = 4000.** With its own bounds for every piece, the blind box seat's margin in the box 4000 ≤ x ≤ 4001 is
  +0.2228, where ours is negative (about −0.017).
  *Status:* UNTESTED observation from this work (not refereed, not used). *Start here:*
  `bundle/blind-seats/boxblind/RESULT.md`, `bundle/e5/compare_out.txt`. *Ceiling:* a near rectangle of length 4000 or
  less, about a third (36%) less walking.
- **Root number −1 (odd analytic rank).** For root number −1 (for example the rank-1 curve 37a1, y² + y = x³ − x) ξ is odd and
  vanishes at the centre; Dobner's S♯ asks for ξ(s) = ξ(1 − s) and Andrade–Chang–Miller treat the even case. *Status:*
  UNTESTED observation from this work (not attempted). *Start here:* Steps 0–1 above. *Ceiling:* a definition and an
  explicit bound below 1/2 for an L-function with a forced central zero.

## References (opened unless marked)

- P. Deligne, La conjecture de Weil. I, Publ. Math. IHÉS 43 (1974) 273–307: Théorème 8.2 (p. 302).
- A. Dobner, A proof of Newman's conjecture for the extended Selberg class, Acta Arith. 201 (2021) 29–62,
  arXiv:2005.05142: eq. (6), the class S♯ (p. 7), Theorem 2, Theorem 3 (p. 9), proof of Theorem 1 (p. 11).
- NIST Digital Library of Mathematical Functions: §5.6.6, §5.11(ii), §23.18.5, §27.14.14.
- J. Andrade, A. Chang, S. J. Miller, Newman's conjecture in various settings, arXiv:1310.3477: §2.4, Lemma 2.3.
- Freire, González-Riquelme, Muñoz, Poblete, Salinas, Upper bounds on the de Bruijn–Newman constant for Dirichlet
  L-functions with primitive real-valued characters, arXiv:2610.27343, preprint: v1 (19 October 2026; full text) introduction, Theorem 1.1, Remark 3.1; v2 (20 November
  2026; abstract only).
- G. A. Hiary, M. Ireland, M. Kyi, arXiv:2408.00187: §7.
- LMFDB: newform 11.2.a.a; L-function 2-11-1.1-c1-0-0; knowl cmf.hecke_operator; elliptic curve 37.a1.
- A. Pearce-Crump, arXiv:2609.39706 v2: Lemma 2.1.
- N. Palojärvi, T. Zhao, On Turing's method for a general set of L-functions and the Selberg class, arXiv:2508.03023 v2:
  Lemma 3.3.
- D.H.J. Polymath, Effective approximation of heat flow evolution of the Riemann ξ function, and a new upper bound for
  the de Bruijn–Newman constant, arXiv:1904.12438: Theorem 1.1, Proposition 3.3, §8.5.
- L. N. Trefethen, J. A. C. Weideman, The exponentially convergent trapezoidal rule, SIAM Rev. 56 (2014) 385–458,
  doi:10.1137/130932132: Theorem 5.1 (p. 400).
- Moki & Julio, Explicit de Bruijn–Newman bounds below 1/2 in degree 2, and a product lemma for Dedekind zeta functions,
  version 1.0.1, Zenodo, doi:10.5281/zenodo.24318337.
- Zenodo record 24653132 (2026): chapter 21.
- Context only, not opened: N. G. de Bruijn, The roots of trigonometric integrals, Duke Math. J. 17 (1950) (via Dobner).
