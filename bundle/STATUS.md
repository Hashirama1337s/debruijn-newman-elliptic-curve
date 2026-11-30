# Status of every claim

Moki & Julio (AI-assisted). Public status table for the supplementary bundle of version 1.0 of the note, November 2026.

## In plain words
This page lists each result, what it says, and how far it has been checked. **No human expert has checked any of it
yet**; that reading is the real bar for calling it a theorem. Nothing here assumes the generalised Riemann hypothesis or
the Birch and Swinnerton-Dyer conjecture, and nothing here bears on either of them or on the Riemann hypothesis.

## Status words
- **CERTIFIED**: a finite computation in interval or ball arithmetic, under a sealed (pre-registered) pass/fail rule,
  settled HOLD.
- **PROVED**: a written proof in this bundle or in the note; read by AI referees, every fix applied.
- **PROVED in Lean**: also checked by Lean 4 + Mathlib with standard axioms only.
- **PROVED-CITED**: a theorem of the literature, opened by us at the stated locator.
- **NUMERICAL**: a computation that supports, but is not part of, the proof.
- **UNTESTED**: an observation or design; nothing is claimed.

## Setting
f = η(z)²η(11z)² (LMFDB 11.2.a.a, the elliptic curve 11a1); H_t(z) = ∫ e^{tu²} Φ(u) e^{izu} du with
Φ(u) = 2e^{2u} f(ie^{2u}/√11), so that H_0(z) = q^{1/2} ξ((1 + iz)/2), q = √11/(2π). Λ is the least t at which all zeros of
H_t are real (Dobner, arXiv:2005.05142). Scale: z-scale (classical bound 1/2); in the x = z/2 scale of
Andrade–Chang–Miller every Λ is 4 times smaller.

## Table
| item | statement (short) | status | conditions and review | where in the bundle |
|---|---|---|---|---|
| Theorem | all zeros of H_t real for t ≥ 19/50 + (374/1000)²/2 = 0.449938, so 0 ≤ Λ(11.2.a.a) ≤ 0.449938 | PROVED (AI-refereed) | unconditional; one AI referee read of the assembled theorem (accept with fixes, all applied in version 2; the referee re-ran one walk and the tightest far-region box, both identical) | `THEOREM-EC.md`, `REFEREE-THEOREM-1.md` |
| Λ ≥ 0 and the classical Λ ≤ 1/2 | Newman-type lower bound and de Bruijn's strip theorem | PROVED-CITED | Dobner Theorems 2 and 3 (de Bruijn 1950, Theorem 13) | note §2 |
| Step 0 | Φ real and even; H_t(−z̄) = conj H_t(z) | PROVED; algebra PROVED in Lean | eta transformation DLMF 27.14.14 (opened) | `THEOREM-EC.md`, `lean/ECDBNArith2.lean` |
| Step 1 | ξ entire of finite order, ξ(s) = ξ(1 − s), no zeros of H_0 with \|Im z\| > 1 | PROVED + PROVED-CITED | Deligne Théorème 8.2, LMFDB Hecke knowl, DLMF 27.14.14 (all opened) | `THEOREM-EC.md` |
| Step 2, the lemma | Theorem T (box criterion), Lemmas EM, A, MA, weight-2 Steps 1-10 | PROVED | two AI referee reads (hostile: correct with paperwork fixes, applied; cross-read against the blind twin: correct) and a blind re-implementation (BAR-E5); nine arithmetic steps PROVED in Lean | `tail/TAIL-LEMMA-EC.md`, `tail/REFEREE-TAIL-1.md`, `tail/REFEREE-TAIL-2-CROSS.md`, `tail/lean/` |
| Step 2, the sweep | H_{19/50}(x + iy) ≠ 0 for 5000 ≤ x ≤ 2·10¹², float(0.374) ≤ y ≤ float(0.49): 694 boxes × 16 heights, smallest margin 0.124299122 | CERTIFIED | sealed BAR-E1-TAIL, HOLD; truth control 8/8, PARI oracle 20/20 (smallest ratio 3.03) | `tail/e1/`, `tail/BAR-E1-TAIL.md` |
| Step 2, beyond 2·10¹² | 1 − P1 − P2 ≥ 0.99999999994 > 0.23354 ≥ P3 + ... + P7, every factor decreasing | CERTIFIED (numbers) + PROVED (monotonicity) | sealed BAR-E1-TAIL item P2 | `tail/step10_ec.py`, `tail/step10_ec_out.json` |
| Step 3 | no zero of H_{19/50} in [0, 5000] × [374/1000, 1/2]: winding 0 (argument sum 1.506·10⁻⁵³, radius 6.34·10⁻⁷), 50 walks, 402 sub-segments, 73,995 ball evaluations | CERTIFIED | sealed BAR-E2-MAIN, HOLD, and its hardening amendment (A1-A3 HOLD); combiner negative tests N0-N7 as required; one AI referee read of the evaluator and of the combiner (correct with fixes, applied); 6 walks ran at once (disclosed slip) | `e2/`, `cert/` |
| Step 4 | the cover: every point with x ≥ 0 and 374/1000 ≤ y ≤ √6/5 is in Step 2 or Step 3 | PROVED; float edges PROVED in Lean | - | `THEOREM-EC.md`, `lean/ECDBNArith2.lean`, `lean/ECDBNEdges.lean` |
| Step 5 | de Bruijn applied at t = 19/50 with Δ = 374/1000 | PROVED-CITED; the identity 19/50 + (374/1000)²/2 = 449938/10⁶ PROVED in Lean | Dobner Theorem 3 and proof of Theorem 1 (p. 11) | `THEOREM-EC.md` |
| coefficients | a_n of η(z)²η(11z)² for n ≤ 2·10⁶ agree with PARI's `ellan` | NUMERICAL (exact integers) | the array is re-created bit for bit by `probe/ap_big.py` | `probe/` |
| high-x control | winding 5 around [4996, 5000] × [−1/2, 1/2] = 5 PARI sign changes; refusal through a zero | CERTIFIED (walk) / NUMERICAL (PARI) | sealed BAR-E3-HIGHX, HOLD; two PARI faults before the seal disclosed | `e3/` |
| evaluator cross-check | lab balls overlap the blind replicator's Arb balls at 10 points (worst relative gap below 4.1·10⁻³⁴); windings 1 and 4 equal the blind counts | CERTIFIED | sealed BAR-E4-XCHECK, HOLD | `xcheck/`, `blind-seats/replicator/` |
| box-test cross-check | blind re-implementation certifies every reported box with x ≥ 5000; shared pieces within the sealed tolerance (5%, or 0.005 of the main term; largest relative gap 21%, on the smallest piece) | NUMERICAL (certified on both sides) | sealed BAR-E5-BOXBLIND + amendment, HOLD; the blind seat saw the printed margins (disclosed) | `e5/`, `blind-seats/boxblind/` |
| far-region start | X_T = 5000 confirmed by the margin rule; walker rate 8.08 points per unit | NUMERICAL | sealed BAR-E0-PROBE, HOLD (confirmation only; values disclosed before sealing) | `e0/` |
| novelty | first explicit Λ < 1/2 for a newform of weight ≥ 2 | at our search floor only (arXiv API through 2026-11-04; Zenodo through the morning of 2026-11-29); not a clearance | - | note §5 |
| general far-region lemma (any weight and level) | thresholds x ≈ 124,000 (11a), 410,000 (Δ) | UNTESTED for use (floating-point only, two citations from memory) | written by the blind twin; not used in the proof | `blind-seats/twin/` |
| barrier route | a cheaper route to the same theorem and to Δ | UNTESTED (design only) | - | `barrier/DESIGN.md` |

## Failures and slips on record
- Lean: the first arithmetic file failed on a surplus tactic (statements unchanged in the next file, which passed).
- BAR-E3: two PARI/GP instrument faults before the seal (an inexact-zero accumulator swallowed tiny values); the
  superseded runs are kept in `e3/old_*`.
- BAR-E2: 6 walks at once against the lab's two-job rule; the ruling was recorded late.
- Two first runs of tail-lemma controls are kept as `tail/ctl_truth_out_run1_factor2.txt` and
  `tail/ctl_afe_out_run1_floatgrid.txt`; the lemma text (section 12) lists them as failed first runs, kept. The controls
  were re-run before the sweep was sealed.
- In our weight-1 record (not this bundle) the far-region grid left a sliver of width about 4·10⁻¹⁷; that theorem is
  unchanged, and a correction note for that repository is prepared.
