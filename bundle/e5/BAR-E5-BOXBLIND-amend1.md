# BAR-E5-BOXBLIND-amend1 - scoring rule replaced before the blind folder is opened (amends 44115d1905)

ECDBN lane lead, 2026-11-29. Sealed before anything in <SEATS>/ec-dbn-boxblind/ is opened or listed. Reason
(coordinator, relayed): the blind seat built its own bounds for E_A and E_B (the lemma text only points to the template's Steps
6/7), so the parent bar's whole-margin agreement (P1, |difference| <= 0.02) and all-share agreement (P3) test the wrong thing;
the blind seat also saw the printed margins in the lemma text (disclosed by that seat). Known before this seal, from the
coordinator's note only (no values): the seat reports the worst subbox at x in {4000, 4500, 5000, 6000, 9000, 25000, 124000}
and error pieces at 5000; so the parent's P0 "at least 10 boxes" is replaced. Scale: z-scale, T = x/2, t = 19/50.

## Replaced predictions (verdict_e5a1.py; parent P4 null kept; parent P0-P3 withdrawn unscored)
- P0a: compare.json carries the frozen tail_ec.py hash (7885c596...), and at least 5 reported boxes have x >= 5000.
- A (sign agreement): on every reported box with x >= 5000, both our margin and the blind margin are > 0 (x < 5000 descriptive).
- B (shared derivation): where the blind seat reports them, the pieces ERR_M, MID_A, MID_M and rho MID_B (fractions of the main
  term; ours from tail_ec.box_margin detail: errM, MA, MM, MB) agree within max(5% relative, 0.005 absolute); at least 4
  comparisons.
- C (independent E_A, E_B): where the blind seat reports them, our E_A and rho E_B are >= the blind seat's (relative rounding
  slack 1e-9). Ours below theirs is FAILED (we would be tighter than an independent bound); at least 2 comparisons.
- P4 (kept): our wrong-lambda_2 mollifier differs from the blind margin by > 0.02, or gives no bound, on at least one box.
- FAILED: any of P0a, A, B, C, P4.

## Seal fields
formula_ref: ../tail/TAIL-LEMMA-EC.md:89-108 ; ../tail/TAIL-LEMMA-EC.md:251-262
calibrated_on: 446a37f433
depends_on: 446a37f433, 2ad8985b8d
null_not_symmetry: lambda_2 enters the mollifier non-linearly (c = d * m); its sign flip is not a relabel or overall factor
target_form: signs of normalised margins; piece fractions within max(5%, 0.005); E_A, E_B ordering
parameters: x = 4000, 4500, 5000, 6000, 9000, 25000, 124000 (as reported); pieces at x = 5000 (and any others reported)
instruments: compare_e5.py, verdict_e5a1.py, ../tail/tail_ec.py
tolerances: shared pieces max(5% relative, 0.005 of the main term); E_A/E_B ordering slack 1e-9 relative
ceiling: exact agreement of the shared pieces up to rounding
toy_model: our code reproduces the A45 weight-1 tail_cert.py in the template configuration (tail/ctl_port_out.txt)
