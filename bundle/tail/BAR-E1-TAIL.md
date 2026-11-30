# BAR-E1-TAIL - the right tail of H_{19/50} for L(s, 11.2.a.a): sweep x in [5000, 2e12], Step 10 beyond

ECDBN lane lead, 2026-11-29. Lemma: tail/TAIL-LEMMA-EC.md v2 (sha256 eafe57f2541d...), refereed twice (REFEREE-TAIL-1: CORRECT
with paperwork fixes, all applied; REFEREE-TAIL-2-CROSS: CORRECT). Scale: Polymath/Dobner z-scale (s = (1+iz)/2, T = x/2;
classical bound 1/2; Andrade-Chang-Miller's x = z/2 scale would print every Lambda 4 times smaller).

## In plain words
Far out on the line, the heat-flowed function is an average of the completed L-function, and there the first terms of its
Dirichlet series (mollified at 2, 3, 5) beat every error term. Theorem T turns that into a box test: a positive number on a
box proves there is no zero in it. This bar runs the test on boxes that cover every height from x = 5000 to x = 2e12 without
a gap, and a written estimate (Step 10) covers everything above.

## Claim tested
H_{19/50}(x + iy) != 0 for all x >= 5000 and float(0.374) <= y <= float(0.49) (float(0.374) < 374/1000; float(0.49) > sqrt(6)/5).
By H(-conj z) = conj H(z) the same holds for x <= -5000.

## Pieces (each invocation <= 10 minutes; checkpointed, resumable; at most two at once)
- Sweep: `python tail/sweep_e1.py <lo> <hi> tail/e1/seg_NN 540`, rerun on exit code 3 until exit 0, for the eleven T-segments
  [2500, 2750], [2750, 3125], [3125, 3750], [3750, 5000], [5000, 1e4], [1e4, 3e4], [3e4, 1e5], [1e5, 1e6], [1e6, 1e8],
  [1e8, 1e10], [1e10, 1e12] (T = x/2; segment k is seg_k, k = 01..11). Projected 700-900 T-boxes, about 2.5 core-hours.
- Step 10: `python tail/step10_ec.py` (writes tail/step10_ec_out.json).
- Truth control: `python tail/ctl_truth.py 5000,10000 > tail/e1/truth_out.txt`.
- PARI oracle (G5): `gp -q tail/e1/oracle_2500.gp`, `oracle_4000.gp`, `oracle_6000.gp` (PARI 2.17.3, default(nbthreads,1)),
  then `python tail/oracle_cmp_e1.py`.
- Controls: `python tail/ctl_e1.py` (run before this seal on the same hashes; re-run after the pin).

## Predictions (verdict_e1.py, sealed with this bar; every comparator printed)
- P1 (the sweep): every T-box of every segment has all 16 y-subbox margins > 0 (Theorem T, Table 3: N = 20000, N1 = 768,
  P = {2,3,5} deformed, A = 3, X = 1, T_min = 1500, sub-ranges and c-set as Table 3); the boxes chain exactly from T = 2500 to
  T = 1e12 (first T_lo = 2500, consecutive T_hi = next T_lo, last T_hi = 1e12; segments chain); y-edges exactly as sweep_e1.py;
  every line carries the pinned hashes of tail_ec.py and sweep_e1.py. Any gap, non-positive margin, missing segment or hash
  mismatch: FAILED.
- P2 (Step 10 at T1 = 1e12): step10_ec_out.json RESULT true and P3+...+P7 (upper) < 1 - P1 - P2 (lower). Disclosed: the
  pre-seal run printed 0.99999999994 > 0.23354.
- P3 (truth control): at x = 5000 and 10000, y = 0.374 and 0.49 (eta evaluator cert_core_ec.py, which agrees with the blind
  replicator, BAR-E4), the lemma's lower bound for log|H| does not exceed the certified log|H|, and the two-sided check holds:
  8 "OK" lines, no "VIOLATION".
- P4 (PARI oracle for Lemma A, G5): U(sigma, T) >= PARI |L_an(sigma + iT)| at all 20 points sigma in {-1/5, 0, 313/1000, 1/2,
  4/5, 1, 6/5} x T in {2500, 4000, 6000} minus (6/5, 6000). One violation: FAILED.
- P5 (sanity null, descriptive, NOT scored; renamed a sanity null per REFEREE-TAIL-1): on y in [0, 0.01] the lemma certifies nothing
  (proof seat: margin -311.8 on a box around a zero; referee: negative on zero-free boxes too). No strict catch exists; the
  blind re-implementation of box_margin (separate bar, ec-dbn-boxblind) is the substitute (#31).
- P6 (instrument controls on the pinned hashes, ctl_e1_out.json): weights built for another T-box raise (fix 6(e) teeth); a
  forced checkpoint/resume of the sweep reproduces an uninterrupted run box for box; the wrong-lambda_2 mollifier (lambda_2 :=
  +sqrt2) lowers the margin by >= 0.05 or collapses the bound at x = 5000, 10000. Disclosed: the pre-seal run passed all three
  (bound collapsed at both x; honest 0.16709, 0.53820).

New content: P1 (the certification itself) and P4 (first PARI oracle). P2, P3, P6 were seen before sealing (disclosed).

## Decision recorded: no twin Lemma T beyond x = 124k
The blind twin's monotone Deligne-only lemma could replace the sweep for x >= 124,000, but only after its numbers are
interval-certified and its monotonicity step (S10) is refereed. The direct sweep of that range costs about 1.5 core-hours
(width probes: margins 0.6-0.89 at r - 1 = 1/50 out to x = 2e12), less than that certification plus a referee seat. Skipped.

## Seal fields
formula_ref: TAIL-LEMMA-EC.md:89-108 ; TAIL-LEMMA-EC.md:251-262 ; TAIL-LEMMA-EC.md:264-275
calibrated_on: none - thresholds are the theorem's own (margin > 0); the controls' thresholds come from the draft bar (bars/BAR-E1-TAIL-DRAFT.md)
depends_on: 2ad8985b8d
null_not_symmetry: P6 wrong-lambda_2 changes the sign of lambda_2, which enters the mollifier coefficients non-linearly (c = d * m with lambda_2 in both); the 6(e) teeth feed weights for a different T-box (a different sup); neither is a relabel
target_form: margins as rounded-down lower ends > 0; Step 10 sums as outward-rounded decimals; P4 U lower end >= PARI |L| (30 digits)
parameters: T = 2500, 1e12 (every value between, by the sweep); y = 0.374, 0.49 (16 subboxes between); x_truth = 5000, 10000; T_oracle = 2500, 4000, 6000
instruments: tail_ec.py, sweep_e1.py, step10_ec.py, ctl_truth.py, oracle_cmp_e1.py, ctl_e1.py, e1/oracle_2500.gp, e1/oracle_4000.gp, e1/oracle_6000.gp, ../cert/cert_core_ec.py
tolerances: box refinement: accept at margin > 0.05, halve below (efficiency only; the claim needs > 0), minimum width 2^-24 then FAILED; width cap r - 1 <= 2^-5
ceiling: true |H| exceeds the lemma's main-term lower bound by about 2x at x = 6000 (REFEREE-TAIL-2 section 4; mollifier LB 0.571 vs |D| 1.416 at 6500)
toy_model: template port configuration reproduces probe/tail_gen.py and the A45 tail_cert.py (ctl_port_out.txt; ctl_tail_port.py)
tricks checked: ball certification; sweep projected about 2.5 core-hours in <= 10-minute resumable invocations (no SPEEDUP file needed below 2 h per invocation)
