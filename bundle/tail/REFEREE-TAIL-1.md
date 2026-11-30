# REFEREE-TAIL-1 - hostile referee on TAIL-LEMMA-EC.md (11.2.a.a, t0 = 19/50, y in [0.374, 0.49]); 2026-11-29

Referee seat. All hashes match SHA256.txt. Read: the lemma, its code, controls and outputs, the Lean file, PHASE1.md, the
weight-1 template and its addendum, and REFEREE-A45.md; ec-dbn-twin/ not read. My runs (memcap 8): <SCRATCH>
ref_*.py and ref_*_out.txt.

## In plain words
The proof holds. I re-derived every step, including the three new pieces: the lopsided functional-equation weight, its
bounds, and the glue that carries the first 768 terms through the strip. No error term is missing or counted twice, and
the code does what the text says. My own re-run gives a margin of at least 0.1670931783 at x = 5000, and an independent
re-implementation of the main pieces agrees. What must change before release is paperwork: some printed bounds are rounded
the unsafe way, six table entries have no saved output, one "strict catch" null cannot catch anything, and a few sentences
claim more than the evidence shows.

## Verdicts
**1. Theorem T - CORRECT (minor fix).** |H|/(C0 |gamma(S0)|) >= e^{t Re alpha^2}|D| - |Theta| >= MARGIN, with C0 = q^{1/2} > 0
(re-derived). Re-enumerated pieces:
- n <= N1: region L plus the "1"-part of the region-M dual gives the main term (errors TM' at v_B, TAY'), and V* - 1 gives MID_M.
- n > N1: E_A in region L, MID_A in region M.
- all n: rho MID_B (region-M primary) and rho E_B (region R).
Each piece appears once; none is missing. Fix: state the admissibility conditions used (c != 0, x1 >= 1/50, |sigma| <= 6/5,
T_min/A^2 > pi/2 for G3 in Region II).

**2. Lemma M - CORRECT.** |DM| >= 1 - S and |M| <= sum |m_k| k^{-sig}, both monotone in sig. S < 1 must hold strictly (the code
requires num > 0); at S = 1 the bound is only trivial. The product formula is exact. N1 = 768, P = {2,3,5} deformed is identical
in Table 3, the spot_D2_final_out.txt header, ctl_truth.py and ctl_nulls.py. My own mollifier code gives LB 0.5443402575 at
(2500.3, 0.3771), against the code's 0.5443402519 +/- 2.78e-11.

**3. Lemma A - CORRECT (wording fix).**
- A1: re-derived line by line. Shifting the contour and substituting w -> -u flips the orientation and leaves dw/w unchanged, so
  the dual sum carries G(-w) X^{-w}; xi(s-u) = xi(1-s+u).
- A2: the poles are placed correctly for x1 > 0.
- A3: E1-E6 each hold on their ranges. The e^{-+pi u/2} cancellation holds for the primary sum (Im s = +T) and, via
  |Gamma(conj z)| = |Gamma(z)| with u -> -u, for the dual sum (Im S = -T). The DLMF n = 1 terms are 1/(12z) and 1/(12z^2), with
  factors sec^2 and sec^3. T >= 1500 is enforced (AFE.K raises).
- Fix: sections 4.5 and 11 quote identity agreement as "1e-10 / 1e-8"; ctl_afe_out.txt shows up to 1.44e-07 and 2.05e-07
  at T = 2000.

**4. Lemma MA - CORRECT (wording fix).** This is an exact identity, not a continuation. For n <= N1, V* = 1 + (V* - 1), and the
"1"-part has the region-L integrand, so both integrate over (-oo, v_B) in closed form (G1, LE3). "Cut-off losses disappear"
overstates: the loss moves to MID_M (0.0196 of main at x = 5000) and TM' at v_B. Independent closed-form estimate
(|V| ~ (1/2) erfc((A/2) log(y/qT))): MID_A 0.04283, MID_M 0.00183, rho MID_B 0.21765, against the code's 0.0447370, 0.0190148,
0.232864. The code is above in every case, within 7% on the A and B sides.

**5. Palojarvi-Zhao at mu = (1/2, 3/2) - CORRECT.** OPENED arXiv:2508.03023v2 (HTML). Section 1.2 asks "Re(mu_j) >= -theta for
some theta < 1/2". Lemma 3.2: "Assume that mu_j in C with Re(mu_j) >= -1/2." The proof of Lemma 3.3 applies 3.2 factor by factor
("Invoking Lemma 3.2 in the penultimate line"). The duplication identity and Q(2+s) = 11 (s+5/2)(s+7/2)/(2 pi)^2 check against
_EM_conv.

**6. Code against text - CORRECT WITH FIXES.** The stated inequalities are implemented with outward rounding (Arb 128-bit,
erf/erfc/Gamma at exact endpoints, B arguments rounded down, rational sub-ranges).
- Re-run, worst subbox y in [0.374, 0.38125]: rel >= 0.1670931783 at x = 5000 (text +0.1671), 0.1669468516 at 4999, 0.1676341149
  at 5003.7. The shares are identical to the author's output.
- Independent code reproduces alpha, beta, rho and e^{t Re alpha^2} to 8 digits.
- The code's errM, E_A and rho E_B (0.0052825, 0.12276, 0.37048) exceed my direct sums (0.005196, 0.0331, 0.2674; n <= 2e6).
- D2 stays positive at large T: 0.84969307, 0.95013626, 0.97622125 at x = 4e4, 2e5, 1e6.
Fixes:
- (a) Wrong-direction prints (#98): 1 - P1 - P2 >= 0.99999999995 (computed 0.999999999947); P4 1.3e-24 (1.332245e-24); P5 6.6e-5
  (6.628813e-05); P6 7.1e-25 (7.112131e-25); P7 9.5e-7 (9.506126e-07); S10 row 0.2335 (0.2335322); B(6/5) <= 5.26882 (upper
  5.2688233); section 0 +0.086, +0.234, +0.314, +0.155 (0.0855, 0.2336, 0.3136, 0.1549). spot_ec.py rounds to nearest; round
  lower ends down, then run numcheck.
- (b) Six section-6 cells have no saved output: D1 at 5000 (-0.62); D2 at 9000 (+0.44); port at 9000 (-1.13) and 25000
  (-0.1152); M at 22000 (+0.0914) and 30000 (+0.3551).
- (c) "proven tail start" should read "tail start from proven constants (spot boxes)".
- (d) The Corollary says "y <= 0.49", but the boxes end at float(0.49) < 49/100. Write float(0.49), which is still above sqrt6/5.
- (e) box_margin trusts a caller's mw for any T-box. Store the T-box and assert it before the sweep.

**7. Lean - CORRECT (documentation fix).** bada2bfa3b: file sha256 f582491c... matches the current file; 9 theorems; standard
axioms only; one unused-variable lint (LE7 `ha`). LE1-LE8 state exactly their text claims (LE6 with w_j = c_j j^{-s''}). LE9 only
checks that the Table-3 endpoints increase; two of its conjuncts are tautologies. G3 and section 10 still say "not run"; cite
the PASS.

**8. Citations - CORRECT WITH FIX.** All OPENED; quotes confirmed:
- DLMF 5.11(ii): "If z is complex, then the remainder terms are bounded in magnitude by sec2n(1/2 ph z) for (5.11.1), and
  sec2n+1(1/2 ph z) for (5.11.2), times the first neglected terms."
- DLMF 5.6.6: "|Gamma(x+iy)| <= |Gamma(x)|".
- Deligne, Weil I, Theoreme (8.2), p. 302 (OCR): k >= 2, f primitive, roots of absolute value p^{(k-1)/2}.
- Polymath v2, section 8.5, p. 51: "To damp out this oscillation, we introduce an "Euler mollifier"".
- Pearce-Crump v2, Lemma 2.1: "Let G(u)=e^{u^2}, which is even and holomorphic, equals 1 at u=0". Its proof uses evenness, so
  citing it for the mechanism only is right.
- LMFDB: the newspace sentence, eta(z)^2 eta(11z)^2, Atkin-Lehner sign -1, rank 0, and a_1..a_12.
Fix: G2 (Hecke multiplicativity, behind B(sigma)) is still not opened.

## Controls
N1 is not a strict catch (#101). On y in [0, 0.01] the lemma fails everywhere: rel -8.33796 on the box with the zero, -8.33603
and -8.33411 on nearby boxes, -6.30701 at x = 7001; rho E_B alone is 6.8 times main. Relabel N1 as a sanity null, here and in
the BAR-E0/E1 drafts. With no off-line zero known, no strict catch exists, so the claim needs a blind second implementation of
box_margin (#31). A BAR-E0 menu re-drawn from section 6 must disclose those margins (#127).
Levers (UNTESTED, about +0.1 to +0.15 at x = 5000):
- B(6/5) <= 5.2688 against a direct sum to 2e6 of 3.9197 (the p > 2e6 tail sums all odd integers, not primes).
- The E_A tail is 5.252 against a direct 0.505.
- The rho ball reaches 0.07619 against a true sup of 0.068069.

## Blocks release
1. The G1 sweep (known).
2. The G2 citation.
3. Fixes 6(a)-(d), then numcheck.
4. Relabel N1.
5. Blind second implementation of the margin (#31).
Nothing in the mathematics blocks release.

## Single next strike
Apply fixes 6(a)-(e) and relabel N1. Then seal BAR-E1 at X_T = 5000, with the #127 disclosure, and run the sweep with the PARI
oracle (G5).

Not checked: Step 9 against an independent B(sigma); novelty of Lemma A; the eta evaluator behind the TR and O controls.
