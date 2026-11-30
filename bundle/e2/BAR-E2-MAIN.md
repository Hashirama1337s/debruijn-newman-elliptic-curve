# BAR-E2-MAIN - Lambda <= 0.449938 for L(s, 11.2.a.a): the finite region [0, 5000] x [0.374, 1/2] at t0 = 19/50

ECDBN lane lead, 2026-11-29. Redrawn from bars/BAR-E2-MAIN-DRAFT.md with X_T = 5000 (BAR-E0) and the chain-checking combiner.
Scale: Polymath/Dobner z-scale. H_t(z) = int e^{tu^2} Phi(u) e^{izu} du, Phi(u) = 2 e^{2u} f(i e^{2u}/sqrt11),
f = eta(z)^2 eta(11z)^2 (11.2.a.a); H_0(z) = Lambda_PARI(1 + iz/2)/2 = q^{1/2} xi((1+iz)/2), xi(s) = (sqrt11/2pi)^s Gamma(s+1/2) L(s),
analytic normalisation (centre 1/2). Classical bound 1/2 (in Andrade-Chang-Miller's x = z/2 scale: 1/8). Heavy compute:
EVENING ONLY, resumable checkpointed pieces, under a watcher; launch needs the coordinator's relayed go.

## In plain words
At heat setting t0 = 0.38, de Bruijn's rule keeps every zero within 0.4899 of the line. We prove by computer that the band from
0.374 to the top of that range is empty from x = 0 to x = 5000 (this bar); BAR-E1 does it from 5000 on. Then every zero is within
0.374, and one more turn of the dial by 0.374^2/2 puts them all on the line: Lambda <= 0.449938. This sits beside the
Birch-Swinnerton-Dyer problem and proves neither BSD nor RH nor GRH for this curve.

## Fixed inputs
- t0 = 19/50; rectangle R = [0, 5000] x [374/1000, 1/2], walked counterclockwise; walker c = 30, chunk 25, K = 12 (A45 settings).
- Pieces: e2/pieces_e2.txt, written by the sealed generator make_pieces_e2.py (`python make_pieces_e2.py 5000 24 pieces_e2.txt`)
  in the sealing minute and hashed in this seal: 24 bottom pieces (equal-cost cuts at 5000 sqrt(i/24), rounded to multiples of 25),
  the right edge, 24 top pieces, the left edge = 50 pieces.
- Run directory e2/run/ holds copies of the pinned cert_core_ec.py and cert_wind_ec.py and PINNED_SHA256.txt; each piece runs
  through run_e2.sh, which writes a SHA256 header line into the piece log at every invocation; a killed piece resumes from its
  checkpoint (forced-resume control: e2/ctl_e2_out.json, resume_tested true).
- Workers: pending the coordinator's ruling (doctrine #40 says at most two capped jobs; A45 ran 9 walkers). Each walker runs under
  memcap 2 GB (measured peak 0.6 GB).

## Predictions (verdict_e2.py over cert_combine_e2.py and negtests_e2.py, all sealed with this bar)
- P1 (walks): all 50 pieces have a JSON, a checkpoint chain and a log with exactly one DONE line, no traceback, no "cannot
  certify step", and every invocation's hash header equals the pinned hashes.
- P2 (winding 0): A = sum of the 50 argsums (80-digit decimal), R = sum of argrads inflated by (1 + 54 * 2^-52)(1 + 2^-50):
  |A| + R < pi. Then the winding number of H_{19/50} around R is 0; with the cone certificate (H != 0 on the boundary) H_{19/50}
  has no zero in the closed rectangle.
- P3 (coverage): bottom (y = 374/1000, left to right), right (x = 5000, up), top (y = 1/2, right to left), left (x = 0, down)
  are each tiled exactly once (exact rationals; gaps, overlaps, duplicates, wrong direction all FAIL).
- P4 (checkpoint chains, closes the A45 combiner caveat): for each piece the combiner re-derives the walker's sub-segments from
  the sealed path and chunk; checkpoint "done" = 1..n with n = number of sub-segments, each "end" equals its sub-segment's end,
  npts rises by >= 2 per sub-segment, the last checkpoint's argsum and npts equal the JSON and its argrad <= the JSON's; JSON
  t = "19/50", c = 30, path = the pieces_e2.txt entry.
- P5 (low positive control): cert_wind_ec.py wind_low_e2 19 50 1/2 "5,-1/5;15,-1/5;15,1/5;5,1/5;5,-1/5" 30 25 (in e2/low/)
  gives winding 1, the blind replicator's count of real sign changes on [5, 15] (BAR-E4, 2ad8985b8d: blind count 1).
- P6 (combiner negative tests, run on copies of the finished main run by negtests_e2.py): N0 honest copy HOLDS; N1 one piece's
  JSON+checkpoint removed -> FAILS on "walks"; N2 piece also removed from the list -> "coverage"; N3 a piece duplicated ->
  "coverage"; N4 a middle checkpoint line deleted -> "chains"; N5 a JSON argsum changed in its 10th digit -> "chains"; N6 a JSON
  relabelled t = "21/50" -> "params". Each must fail on the check it targets. Pre-seal control on a real small rectangle
  ([5, 60] x [374/1000, 1/2]): N0 HOLDS, N1-N6 all fail as required (ctltest_negtests.json).
- FAILED: any of P1-P6 failing is FAILED for the bar (and the theorem is not claimed); P7 alone never fails the bar.
- P7 (descriptive band, not in the verdict): total walk core-hours within [0.6, 1.6] x the BAR-E0 projection.

## Verdict for the theorem
Lambda(11.2.a.a) <= 449938/10^6 (z-scale) is claimed only if BAR-E1 HOLDS, BAR-E3 HOLDS and BAR-E2 P1-P6 HOLD, and the cover
(PHASE1 section 1 row 15, Lean f1625618de L1-L3) closes: [0,5000] x [0.374, 0.5] here; [5000, oo) x [float(0.374), float(0.49)]
BAR-E1; y > sqrt(6)/5 de Bruijn; x < 0, y < 0 by symmetry.

## Seal fields
formula_ref: ../cert/cert_core_ec.py:1-12 ; ../cert/cert_wind_ec.py:1-8 ; cert_combine_e2.py:1-6
calibrated_on: 4a8ce36e5e
depends_on: 2ad8985b8d, 4a8ce36e5e
null_not_symmetry: N1-N6 remove, duplicate, truncate, alter a value or a parameter; each changes what the combiner must certify (none is a relabel that leaves a correct certificate correct)
target_form: winding = 0 exactly via |A| + R < pi (80-digit decimal sum, float radius inflated); coverage with exact rationals
parameters: t = 19/50; boxes: main rectangle and the low box [5,15] x [-1/5,1/5] (P5); high box in BAR-E3
instruments: make_pieces_e2.py, run_e2.sh, cert_combine_e2.py, negtests_e2.py, verdict_e2.py, ../cert/cert_core_ec.py, ../cert/cert_wind_ec.py
tolerances: cone 0.98, Taylor K = 12, target_rel 1e-12 (A45 settings; relative radii 1e-17 to 1e-36 at the BAR-E4 points)
ceiling: Theorem 1(a) of the weight-1 record used the same t0 and Delta0 (0.449938); degree 1 reaches 0.2978 (Freire et al.)
toy_model: the combiner on a real small rectangle [5,60] x [374/1000, 1/2] (ctltest: HOLDS, winding enclosure 2.3e-57 +- 2.0e-16)
tricks checked: argument-principle count, ball certification (lab TRICKS); SPEEDUP-E2.md
