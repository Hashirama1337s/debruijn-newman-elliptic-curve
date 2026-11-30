# BAR-E4-XCHECK - lab evaluator (cert_core_ec.py) against the blind replicator, L(s, 11.2.a.a)

ECDBN lane lead, 2026-11-29. Sealed before the lead opens <SEATS>/ec-dbn-blind/RESULTS.json.
(The sealed copy lives in xcheck/; ECDBN/bars/ keeps the drafts.)

Scale: Polymath/Dobner z-scale, s = (1+iz)/2.

## In plain words
Two programs that share no code evaluated the same heat-flowed function at the same ten points. Ours walks a shifted contour
and reduces Dedekind's eta function; the blind seat used the completed L-function and a real-line Fourier integral. If both are
right, their error balls must overlap at every point, and the two zero counts must agree. To show the comparison has teeth, we
also break our evaluator on purpose (one coefficient changed) and require the comparison to fail.

## Normalisation match (checked before sealing, from the definitions only)
- Ours (xcheck_eval.py header, cert_core_ec.py CHG-a): Hrep_t(z) = int e^{tu^2} Phi(u) e^{izu} du, Phi(u) = 2 e^{2u} f(i e^{2u}/sqrt11),
  f = eta(z)^2 eta(11z)^2 = sum a_n q^n. With tau = i e^{2u}/sqrt11, q^n = exp(-2 pi n e^{2u}/sqrt11), so our Phi is exactly the blind
  seat's Phi(u) = 2 e^{2u} sum a_n exp(-2 pi n e^{2u}/sqrt11) with C = 1. Our lab probe of 11-29 (cert/probe_rate.py h0) found
  Hrep_0(z) = lfunlambda(1 + iz/2)/2 to about 1e-18 at three points, the same readout the blind seat used. So the two
  normalisations agree, including the constant (C = 1 also follows from the Mellin computation in PHASE1.md section 1).

## Points (REPLICATOR-SPEC.md "Required outputs" item 1, all ten)
t = 19/50: z = 10+0.2i, 100+0.374i, 800+0.5i, 3000+0.374i, 6000+0.49i, 9000+0.374i, 9000+0.5i; t = 0: 12.7+0.1i, 50+0.3i;
t = 21/50: 100+0.374i.

## Pieces (each under a hard 600 s timeout; budget 10 minutes per piece)
E4-a honest balls (xcheck_eval.py -> results/xcheck_honest.json); E4-b null balls (xcheck_eval.py --null ->
results/xcheck_null.json); E4-c low winding cert_wind_ec.py wind_low 19 50 1/2 "5,-1/5;15,-1/5;15,1/5;5,1/5;5,-1/5" 30 25;
E4-d high winding cert_wind_ec.py wind_high 19 50 1/2 "8996,-1/2;9000,-1/2;9000,1/2;8996,1/2;8996,-1/2" 30 25;
E4-e blind_adapter.py (RESULTS.json -> results/blind_norm.json); E4-f verdict_e4.py.

## Predictions (scored by verdict_e4.py, sealed with this bar)
- P1 (overlap): at every one of the ten points our ball (complex disk, radius rad) overlaps the blind ball (disk, or Arb
  rectangle re +- re_rad, im +- im_rad). A missing point counts as a failure.
- P2 (relative-agreement floor): worst |H_ours - H_blind| / |H_blind| over the ten points (midpoints, 80-digit arithmetic)
  <= 1e-16. Chosen from our own radii BEFORE looking: the pre-seal calibration run (calib/calib_honest.json, same instrument)
  gave relative radii from 4.6e-36 to 2.3e-18 (max at t = 0, z = 12.7+0.1i); the floor leaves a factor ~40 over that maximum.
  Expected (descriptive, not scored): gap below our own relative radius at each point, i.e. <= ~1e-25 for x >= 100.
- P3 (low zero count): certified winding of H_{19/50} around [5,15] x [-1/5,1/5] = the blind count of real sign changes on
  [5,15]; winding fractional part < 0.1 and enclosure radius/2pi < 0.1. P3b: it also equals the lead's sealed prediction 1
  (own non-certified scan, calib/zscan_low.json: one sign change, bracket (12.11, 12.12)).
- P4 (high zero count): the same for [8996,9000] x [-1/2,1/2] and the blind count on [8996,9000]. P4b: equals the lead's
  sealed prediction in PRED_HIGH.txt (own scan, calib/zscan_high.json, step 1/50).
- P5 (null, strict catch): with a_2 changed from -2 to -1 (f -> f + q^2 inside our evaluator, xcheck_eval.py --null), the
  overlap test FAILS at >= 1 of the ten points (descriptive: expected all ten).
- P6 (budget): each of E4-a..E4-d finishes within 600 s (timeouts enforce it; a timeout is a FAILED piece).
HOLDS iff P1-P6 (with P3b, P4b) all hold. New content: P1-P4 (agreement of two independent evaluators); P5 shows P1 can fail.

## Blind-file adapter rule (the blind format is unseen at sealing)
A skeleton read of RESULTS.json was attempted before sealing and refused by the permission system, so the lead has not seen
its layout. After this seal, blind_adapter.py may be written only to copy fields into the schema in verdict_e4.py's header:
string-to-number parsing and key mapping only, no arithmetic on values other than converting an Arb "[mid +/- rad]" string
into mid and rad. It is pinned (lab.py pin) before it is run, and its source is shipped with the verdict.

## Disclosed before sealing
- Lead's own values: calib/calib_honest.json (our balls at the ten points) and calib/zscan_low.json, calib/zscan_high.json
  (our non-certified sign scans). No blind value has been seen.
- Seat folders swept: only the lead's own ECDBN folders hold statistics on these points; the blind folder was not listed or
  read. Twin and proof-seat folders untouched.

## Seal fields
formula_ref: xcheck_eval.py:1-10 ; ../REPLICATOR-SPEC.md:19-22
calibrated_on: none - first comparison; floor from the disclosed pre-seal calibration run calib/calib_honest.json
depends_on: none - no settled ECDBN bars yet
null_not_symmetry: adding q^2 to f changes a_2 (-2 -> -1); this is not a sign flip, relabel or overall factor; it changes Phi
  near the contour by an O(1) amount and H_t by an O(1) relative amount (the q^2 term alone transforms to a Gamma function
  of the same size as H)
target_form: P1 boolean overlap per point; P2 worst relative gap <= 1e-16; P3/P4 exact integers
parameters: t = 19/50, 21/50, 0; x = 10, 12.7, 50, 100, 800, 3000, 6000, 9000; boxes at x = 5-15 and 8996-9000
instruments: xcheck_eval.py, ../cert/cert_core_ec.py, ../cert/cert_wind_ec.py, verdict_e4.py, PRED_HIGH.txt, run_e4.sh
tolerances: P2 floor 1e-16 vs our max relative radius 2.3e-18 (factor ~40 headroom); winding fraction < 0.1
ceiling: the blind balls carry 40 digits, so the agreement is limited by our radii (1e-18 to 1e-36)
toy_model: t = 0 points against PARI lfunlambda/2 (lab probe 11-29: agreement ~1e-18 at 50+0.3i, 12.7+0.1i, 3000+0.4i)
