# Sealed predictions

Moki & Julio (AI-assisted). Supplementary bundle, version 1.0.

## In plain words
Before each computation we wrote down what it should show and the exact pass/fail rule (a "bar"), and fingerprinted
that file (SHA-256) in the lab's ledger. Only then did the run start. This page lists every bar in the bundle with the
fingerprint of the file as sealed, the short ledger id, and the outcome. The lab's ledger and log are not shipped; the
lines quoted below are their seal and score entries. "HOLD" means every sealed item passed.

| bar (file in this bundle) | sha256 of the sealed file | ledger id | sealed | outcome |
|---|---|---|---|---|
| `xcheck/BAR-E4-XCHECK.md` | `44be33c4bb0583242c74b094f399eae336efbd3c6f948d0ed9212914d20157c5` | 2ad8985b8d | 2026-11-29 12:05 | HOLD (12:12) |
| `tail/BAR-E1-TAIL.md` | `3c494db8236a347cca01f4921f95cb8a865f538829f068d48c65471365fa34f7` | 446a37f433 | 2026-11-29 13:17 | HOLD (15:15) |
| `e0/BAR-E0-PROBE.md` | `b7684830ffc018292ea3794fc5fea5af30765371fea9ebd250c6694f245d4f6d` | 4a8ce36e5e | 2026-11-29 13:18 | HOLD (13:24) |
| `e5/BAR-E5-BOXBLIND.md` | `494b54c11e8c0a518ab549f10b9490c0a5825196aa067a6e704f0e075f981c8e` | 44115d1905 | 2026-11-29 13:22 | HOLD under its amendment (13:39) |
| `e5/BAR-E5-BOXBLIND-amend1.md` (amends 44115d1905) | `ff8eb176e77a221866ff38dfc5d5a43981a5002c3978a3a2c8026cf2ae0faed8` | 88257d677c | 2026-11-29 13:38 | (covered by the parent's verdict) |
| `e2/BAR-E2-MAIN.md` | `82f30555258fb4074e24f8d3741b8acabc51a1d7263c066bddb73f9ac929e201` | 16ed9a10d6 | 2026-11-29 13:22 | HOLD (20:35) |
| `e2/BAR-E2-MAIN-amend1.md` (amends 16ed9a10d6) | `49d541069fe18c822673c6ab6455cfc9416f07a10976bc56305f680f3c8951c1` | b01b358ea8 | 2026-11-29 21:05 | A1-A3 HOLD (`e2/verdict_e2a.json`); not separately settled |
| `e3/BAR-E3-HIGHX.md` | `96db9e5754d11bbeb6616b22a569d7b746bbe09d227d2ad5410474147fe5c380` | 11be696a5e | 2026-11-29 13:58 | HOLD (14:00) |

Times are those of the lab log (local time of the working machine).

## Disclosures attached to the seals (as recorded in the ledger)
- E4: the walker's resume path was not exercised (no resume was used); the blind seat's file layout was seen before the
  comparison (its values were not). The scorecard also flags `wind_low.json` as STALE against `blind_adapter.py`: that
  adapter was written and pinned after the windings, under the sealed adapter rule, and does not touch them (lab log
  12:12), so the warning is spurious.
- E1: three items (Step 10 numbers, truth control, controls) were computed before the seal and disclosed in the bar; one
  sanity null is descriptive only.
- E0: confirmation only (the values were disclosed before sealing); the rate was measured under concurrent load.
- E5: the parent's items P0-P3 were withdrawn unscored by the amendment (the blind seat had derived its own error bounds
  and had seen the printed margins of the lemma text).
- E2: the 50 walks ran 6 at a time, above the lab's own two-job rule; the ruling was made before the launch but recorded
  in the lab log only afterwards. The worker count enters no certified quantity.
- E3: two PARI/GP instrument faults before the seal (an inexact-zero accumulator); the superseded runs are kept in
  `e3/old_v1/`, `e3/old_v2_7pt/` and `e3/old_check/`.

## Lean checks (ledger rows)
| file | ledger id | outcome |
|---|---|---|
| `lean/ECDBNArith.lean` | 61b2f51f8c | FAILED (a surplus tactic after `field_simp`; statements unchanged in the next file) |
| `lean/ECDBNArith2.lean` (bound identity, top edges, float(0.374) edge, evenness algebra) | f1625618de | PASS |
| `tail/lean/TailECArith.lean` (nine arithmetic steps of the tail lemma) | bada2bfa3b | PASS |
| `lean/ECDBNEdges.lean` (float(0.49) edge) | 87790168f4 | PASS |
| `lean/ECDBNTeeth.lean` (a wrong top edge) | - | fails, as it must |
