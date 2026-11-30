# Clean-room rebuild

Moki & Julio (AI-assisted). Supplementary bundle of version 1.0 of the note, November 2026.

## In plain words
We cloned the repository into an empty folder on the same PC and ran the documented commands only:
`python tools/check_pins.py`, then `python tools/reproduce.py <new folder>`. Every file matched its fingerprint, and all
17 comparisons of the re-run passed: the coefficient array came out bit for bit; the checker of the 50 stored walks, its
negative tests and the amendment verdict came out byte for byte; two edges of the near rectangle, the low control and the
high control were walked again from scratch and gave the same numbers to every digit; the far-region segment that holds
the smallest margin and the bound beyond x = 2·10¹² were computed again and agree to every digit; the figures were
redrawn byte for byte.

**A first pass failed, and is on record.** On this machine git converts line endings on checkout by default. The first
clone therefore had different bytes from the shipped files: `check_pins.py` reported 464 mismatches, the hardened
combiner rejected the run (it checks the hash of the run script `e2/run_e2.sh`), and the figure step stopped. Nothing in
the mathematics was involved. We added a `.gitattributes` file (`* -text`) so that every clone gets the files byte for
byte, re-cloned, and ran the pass below from scratch.

**Not re-run:** the other 48 walks of the near region (14.24 CPU-hours) and the other 685 boxes of the far region (about
2 hours on two cores; their box times sum to 3.45 hours); they are shipped as stored outputs, which steps S2 and S10 re-check. Also not re-run: the PARI/GP
predictions of the controls, the blind seats' programs and the Lean files.

## Set-up
- Fresh `git clone` of the staged repository (commit 1716d1d) into an empty folder outside the lab tree; nothing from the
  lab tree was used by the commands.
- Python 3.11.9 with gmpy2 2.3.1 (MPFR 4.2.2, MPC 1.4.0), mpmath 1.3.0, python-flint 0.9.0, numpy 2.4.4 and matplotlib
  3.11.0. These were the machine's installed packages at exactly the versions of `bundle/README.md`; they were not freshly
  installed from PyPI for this rebuild. One process at a time, single-threaded, under the lab's 8 GB memory cap.
- Commit 1716d1d differs from the release commit only in documents (README, NOTE, CITATION.cff, bundle/README.md,
  bundle/STATUS.md, bundle/seals/SEALS.md, this page and MANIFEST.sha256), edited after the referee round; no program,
  result file or figure changed after it.

## Results (literal output of `tools/check_pins.py`, then of `tools/reproduce.py`)
`check_pins: ALL MATCH (636 pins, 1 of them REDACTED and verifiable against the lab ledger only; 42 patched files)`

| step | compared with (shipped) | result | sha256 produced | sha256 shipped | seconds |
|---|---|---|---|---|---|
| S1 | `probe/an_11a_eta.npy (not shipped; pinned in THEOREM-EC.md)` | IDENTICAL | 070da475d7891268 | 070da475d7891268 | 3 |
| S2 | `bundle/e2/run/combine_a.json` | IDENTICAL | 3908a7f3c3124b0d | 3908a7f3c3124b0d | 0 |
| S3 | `bundle/e2/negtest_a.json` | IDENTICAL | ee21ccbc9fde112c | ee21ccbc9fde112c | 3 |
| S4 | `bundle/e2/verdict_e2a.json` | IDENTICAL | fda143ed2c9e0742 | fda143ed2c9e0742 | 0 |
| S5 | `bundle/e2/run/e2_right.json` | IDENTICAL-CANONICAL | 75333fa5d444b988 | 75333fa5d444b988 | 17 |
| S5 | `bundle/e2/run/e2_right.ckpt.jsonl` | IDENTICAL-CANONICAL | 5b52f038754bf303 | 5b52f038754bf303 | 0 |
| S6 | `bundle/e2/run/e2_left.json` | IDENTICAL-CANONICAL | 4a0f574a885f47fe | 4a0f574a885f47fe | 1 |
| S6 | `bundle/e2/run/e2_left.ckpt.jsonl` | IDENTICAL-CANONICAL | d62ad92e585e6832 | d62ad92e585e6832 | 0 |
| S7 | `bundle/e2/low/wind_low_e2.json` | IDENTICAL-CANONICAL | a0f6afa243887b0c | a0f6afa243887b0c | 1 |
| S8 | `bundle/tail/step10_ec_out.json` | IDENTICAL | ccd5fefb7f2cb714 | ccd5fefb7f2cb714 | 3 |
| S9 | `bundle/tail/e1/seg_03.jsonl` | IDENTICAL-CANONICAL | 02f8a8aacf80d8d4 | 02f8a8aacf80d8d4 | 95 |
| S10 | `bundle/tail/e1/verdict_e1.json` | IDENTICAL | d963fc5bec84d7a2 | d963fc5bec84d7a2 | 0 |
| S11 | `bundle/e3/wind_high_e3.json` | IDENTICAL-CANONICAL | 6be2bc8a61bee028 | 6be2bc8a61bee028 | 87 |
| S11 | `bundle/e3/score_e3.json` | IDENTICAL | d407b228d325610b | d407b228d325610b | 0 |
| S12 | `figures/heat-dial-ceiling.svg` | IDENTICAL | 5ba5583abd4ff276 | 5ba5583abd4ff276 | 2 |
| S12 | `figures/tail-margin.svg` | IDENTICAL | 3b3b9b02aa13f392 | 3b3b9b02aa13f392 | 0 |
| S12 | `figures/zero-free-band.svg` | IDENTICAL | 1032531018f60ee1 | 1032531018f60ee1 | 0 |

`reproduce: ALL PASS (17 comparisons)`

IDENTICAL means byte for byte. IDENTICAL-CANONICAL means equal after removing run-time values only (the `secs` keys of
the walks and of the sweep; `tools/canon.py`); the sha256 columns are then those of the canonical forms. Every argument
sum, radius, margin, count and hash agrees. S9 re-ran the 9 boxes of segment 3, which include the box with the smallest
margin (0.124299122, x from 6,422 to 6,623); S11 re-walked the high control (winding 5) and the refusal walk, which
again stopped with "cannot certify step".
