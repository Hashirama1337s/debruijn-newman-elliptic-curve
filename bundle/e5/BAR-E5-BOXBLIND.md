# BAR-E5-BOXBLIND - our frozen box_margin against the blind re-implementation from the lemma text (REFEREE-TAIL-1 item #31)

ECDBN lane lead, 2026-11-29. Sealed before the lead opens anything in <SEATS>/ec-dbn-boxblind/ (not read, not
listed). Our code is frozen: tail/tail_ec.py sha256 7885c596201bdff75b4672a5a59f1ad930f9a892886ac21049201d4d1dcae09c (pinned in
BAR-E1 446a37f433). Scale: Polymath/Dobner z-scale, T = x/2, t = 19/50.

## In plain words
No zero off the line is known, so no control can show that the tail estimate would catch a wrong margin. The substitute is a
second program written from the lemma's text alone. If both programs give the same margin on the same boxes, a coding slip in
either one would have to be repeated exactly in the other.

## Pieces (each <= 10 minutes)
- E5-a: blind_adapter_e5.py (written after this seal under the adapter rule below, pinned before it runs) maps the blind seat's
  result file to e5/blind_norm.json.
- E5-b: python e5/compare_e5.py (our frozen box_margin, Table 3, plus the wrong-lambda_2 null, on every reported box).
- E5-c: python e5/verdict_e5.py.

## Predictions (verdict_e5.py, sealed)
- P0: compare.json carries the frozen tail_ec.py hash, and the blind seat reports at least 10 boxes.
- P1: at every reported box, |our normalised margin - blind normalised margin| <= 0.02 (same lemma, Table 3 constants; the
  slack covers rounding-direction and sup-evaluation choices that the text leaves to the implementer).
- P2: sign agreement wherever either margin has absolute value >= 0.02.
- P3: where the blind seat reports error shares (errM, EA, MA, MM, MB, EB as fractions of the main term), each agrees with ours
  within max(5% relative, 0.005).
- P4 (null, strict catch): our wrong-lambda_2 mollifier (lambda_2 := +sqrt2, still a valid but weaker bound) differs from the
  blind margin by more than 0.02 (or gives no bound) on at least one box, while P1 holds for the honest code.
Expected (descriptive, not scored): median |difference| below 1e-3.

## Adapter rule (the blind format is unseen at sealing)
blind_adapter_e5.py may only copy fields into the schema of compare_e5.py's header: key mapping and string-to-number parsing,
no arithmetic on values; it is pinned (lab.py pin) before it runs, and its source ships with the verdict. Boxes the blind seat
reports outside T >= 1500 or outside y in (0, 1) are passed through and must still meet P1 (our code raises on T < T_min; that
box then counts as a P1 failure, disclosed).

## Seal fields
formula_ref: ../tail/TAIL-LEMMA-EC.md:89-108 ; ../tail/TAIL-LEMMA-EC.md:251-262
calibrated_on: 446a37f433
depends_on: 446a37f433, 2ad8985b8d
null_not_symmetry: lambda_2 enters the mollifier coefficients non-linearly (c = d * m); flipping its sign changes the bound, it is not a relabel or overall factor
target_form: absolute differences of normalised margins (floats), threshold 0.02; shares relative 5% or absolute 0.005
parameters: boxes = all those the blind seat reports (at least 10); configuration Table 3 fixed - it is the lemma's stated choice
instruments: compare_e5.py, verdict_e5.py, ../tail/tail_ec.py
tolerances: 0.02 in normalised margin (the smallest sweep margins near x = 5000 are about 0.14, so a 0.02 disagreement could not flip a certified box)
ceiling: exact agreement up to rounding (identical arithmetic in both implementations)
toy_model: our code reproduces the A45 weight-1 tail_cert.py in the template configuration (tail/ctl_port_out.txt)
