# BAR-E0-PROBE - tail start X_T = 5000 and the walk budget for L(s, 11.2.a.a) at t0 = 19/50

ECDBN lane lead, 2026-11-29. Redrawn from bars/BAR-E0-PROBE-DRAFT.md (menu {7000,...,10000}) after the proof seat and two
referees: the menu is replaced by the single value X_T = 5000. Scale: Polymath/Dobner z-scale (s = (1+iz)/2, classical 1/2).

## In plain words
The near region [0, X_T] must be walked by the certified walker, at a cost growing like X_T^2. The proof seat's constants
already showed the far-out estimate taking over by x = 5000, so this bar is a CONFIRMATION, not a discovery: it re-runs the
0.15 rule on the pinned code (the values were seen before sealing and are listed below) and measures, for the first time,
how fast the walker runs at the far end of the region, which fixes the evening budget.

## Disclosed before sealing (doctrine #127: everything already computed on these targets)
- Proof seat, tail/spot_D2_final_out.txt and lead re-run tail/spot_v2/spot_D2.json (same Table 3 constants, worst of 16
  y-subboxes, T-box width 1/4096): x = 4000 -0.0172, 4500 +0.0854, 5000 +0.1670, 5500 +0.2335, 6250 +0.3136, 7500 +0.4120,
  9000 +0.4955, 10000 +0.5381. REFEREE-TAIL-1 re-run: 0.1670931783 at 5000, 0.1669468516 at 4999, 0.1676341149 at 5003.7.
  REFEREE-TAIL-2 boxes at 6000: +0.309 point / +0.289 box.
- Lead's width probes (tail/sweep_probe.py, lowest y-subbox only): x = 5000, r = 1.00024 / 1.001 / 1.004: +0.1671 / +0.1618 /
  +0.1406; x = 40000, r = 1.004 / 1.02: +0.8316 / +0.7532; x = 1e6, r = 1.02 / 1.1: +0.8831 / +0.4249; x = 1e9, r = 1.02 / 1.05:
  +0.8867 / +0.7041; x = 2e12, r = 1.02: +0.8564; configuration M at x = 4e4..2e12 likewise (lead LOG).
- Lead's sweep resume test (tail/ctl_sweep/): T in [2500, 2520]: 3 T-boxes, min subbox margins 0.141291, 0.144173, 0.173287.
- Walker throughput was NOT measured at x ~ 5000 before this seal (probe_walk measured x = 3000 and 6000 only: 8.2 points per
  unit, 0.8 and 1.55 s per point). P2 is the only new measurement here.

## Pieces (each <= 10 minutes, timeout 600 s)
- E0-a: `SPOT_JSON=e0/spot_e0.json python tail/spot_ec.py D2 5000,5500,6250,7500,10000 768 2.3.5 deformed 3 1`.
- E0-b: cert_wind_ec.py rate_bot 19 50 1/2 "4975,374/1000;5000,374/1000" 30 25 (bottom edge, one 25-unit chunk).
- E0-c: cert_wind_ec.py rate_top 19 50 1/2 "5000,1/2;4975,1/2" 30 25 (top edge, one chunk). Both in e0/, ECDBN_FORM=11a.

## Predictions (verdict_e0.py, sealed with this bar)
- P1 (confirmation only, values disclosed above): the worst-subbox margin is >= 0.15 at x = 5000, 5500, 6250, 7500, 10000
  with Table 3 (N1 = 768, P = {2,3,5}, deformed, A = 3, X = 1). This can only confirm (#70); it guards against a code change
  between the disclosed runs and the pinned code.
- P2 (new): both rate walks give 5-12 points per unit length and 0.5-2.5 s per point.
- FAILED: P1 fails if any of the five margins is below 0.15 (the sealed X_T = 5000 would then be withdrawn and the draft
  menu's rule re-applied by a sealed amendment); P2 fails if either walk leaves either band (then BAR-E2's budget and worker
  plan are re-derived before its launch). A FAILED E0 blocks the E2 launch, not the E1 sweep.
- P3 (descriptive): projected finite-region cost = 2.05e-3 x 5000^2 s x (measured s per point / 1.55), in core-hours; it sets
  BAR-E2 P7's band.

## Seal fields
formula_ref: ../tail/TAIL-LEMMA-EC.md:89-96 ; ../tail/spot_ec.py:1-12
calibrated_on: none - first sealed ECDBN tail bar; the 0.15 threshold is the draft's pre-registered rule (bars/BAR-E0-PROBE-DRAFT.md)
depends_on: 2ad8985b8d (BAR-E4-XCHECK HOLD: cert_core_ec agrees with the blind replicator, so the rate walks use a checked evaluator)
null_not_symmetry: none - a confirmation and timing bar; the nulls of the tail live in BAR-E1 (P6) and of the walker in BAR-E2/E3
target_form: P1 margins as rounded-down 4-decimal lower ends; P2 two ratios; P3 a float
parameters: x = 5000, 5500, 6250, 7500, 10000 (P1); edges y = 0.374 and 0.5 (P2)
instruments: ../tail/tail_ec.py, ../tail/spot_ec.py, ../cert/cert_core_ec.py, ../cert/cert_wind_ec.py, verdict_e0.py
tolerances: 0.15 margin rule (headroom for the sweep's wider boxes: width 1/256 costs about 0.027 at x = 5000)
ceiling: oracle margin (true |H| in place of the lemma's bound) at x = 6000, y = 0.374: true |int w xi|/|gamma(S0)| = 95.81 against the lemma's main-term lower bound (REFEREE-TAIL-2 section 4); the lemma uses about half of it
toy_model: the template port configuration reproduces probe/tail_gen.py (tail/ctl_port_out.txt: -1.1740 vs -1.174 at x = 9000)
