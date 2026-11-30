# BAR-E2-MAIN-amend1 - combiner hardening after REFEREE-THEOREM-1 (amends 16ed9a10d6); written and sealed before any run

ECDBN lane lead, 2026-11-29. Parent BAR-E2-MAIN 16ed9a10d6 is settled HOLD. REFEREE-THEOREM-1 (eb7943e13d, ACCEPT WITH FIXES)
item 2b found: (i) the combiner classifies a piece by its first and last points only, so a multi-point detour path with the right
end points would pass; (ii) ECDBN_FORM is not recorded; (iii) "trusts nothing a walk declares" overstates (structure and
consistency are checked, not step arithmetic). All 50 sealed paths have two points, so the run is expected to be unaffected.
Scale: z-scale. Disclosed (doctrine #127): the referee's own re-implementation already reported 50 pieces, 73995 points,
402 sub-segments, argsum 1.505822e-53, radius 6.338765e-07 on these outputs.

## In plain words
The checker of the main walk gets two new teeth: every piece must be a straight two-point segment, and the run must show which
L-function the evaluator computed. We re-run the hardened checker on the outputs that already exist (no new walking), and break a
copy on purpose with a detour to show the new tooth bites.

## Pieces (seconds each)
- A-a: python e2/cert_combine_e2a.py e2/run e2/pieces_e2.txt 0 5000 374/1000 1/2 19/50 30 25 e2/run/combine_a.json
- A-b: python e2/negtests_e2a.py e2/run e2/pieces_e2.txt 0 5000 374/1000 1/2 e2_b01 e2/negtest_a.json
- A-c: python e2/verdict_e2a.py

## Predictions (verdict_e2a.py)
- A1: the hardened combiner HOLDS on the existing run: all checks True including "paths" (every piece has exactly two points) and
  "form" (run_e2.sh carries its sealed hash b95a6fcc... and sets ECDBN_FORM=11a; cert_core_ec.py defaults to 11a); 50 pieces.
- A2: the same numbers as the sealed run: argsum 1.5058220719318860225148040389747138486049...e-53, radius 6.338764532343157e-07,
  73995 points.
- A3: negative tests N0-N7 behave as required; N7 (a detour 0,187/500 -> 0,9/20 -> 1025,9/20 -> 1025,187/500 written into the pieces
  file and the piece's JSON) FAILS on "paths".
- FAILED: any of A1-A3.

## Seal fields
formula_ref: cert_combine_e2a.py:1-12 ; negtests_e2a.py:1-12
calibrated_on: 16ed9a10d6
depends_on: 16ed9a10d6
null_not_symmetry: the N7 detour changes the walked path (three extra corners), not a relabel; N1-N6 as in the parent
target_form: boolean checks; argsum string prefix and radius float equal to the sealed combine.json
parameters: pieces = 50 (main run) and the N0-N7 copies; rectangle [0, 5000] x [374/1000, 1/2]
instruments: cert_combine_e2a.py, negtests_e2a.py, verdict_e2a.py, run_e2.sh
tolerances: none (exact)
ceiling: n/a (checker hardening)
toy_model: the parent combiner's N0-N6 on the real small rectangle (ctltest_negtests.json)
