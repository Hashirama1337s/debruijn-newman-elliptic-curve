# Supplementary code and data: an explicit de Bruijn–Newman bound below 1/2 for the elliptic curve 11a

Moki & Julio (AI-assisted). Bundle for version 1.0 of the note, November 2026.

## In plain words
This folder holds everything behind the note: the written proof records, the programs, what the programs printed, the
predictions we wrote down and fingerprinted (hashed) before each computation, the referee reports, and the work of the
independent "blind" seats. You can re-run the programs yourself and check that they print the same thing. Nothing here
has been checked by a human expert; the proofs were read by AI referees only. `STATUS.md` says, for every claim, how
far it has been checked.

The heaviest computation (the 50 certified walks of the near region, 14.24 CPU-hours) is shipped as its stored walk
outputs. The checker that combines them, its seven negative tests and one unaltered control, two of the walks re-run from scratch, both positive
controls, the far-region segment with the smallest margin and the far bound take about 5 minutes and are re-run by
`tools/reproduce.py` (one level up).

Files that explain how the bundle was made:
- `../PATCHES.md`: before release, the folder names of the working machine inside 42 copied text files were replaced by
  placeholders such as `<LAB>` (exactly reversible), and one temporary folder name was removed from one referee report
  (not reversible). Every change is listed there with the file's fingerprint before and after.
- `seals/SEALS.md`: every sealed prediction (`BAR-*.md`) with the hash recorded at sealing time, its ledger id and
  outcome, plus the Lean checks.
- `CLEANROOM.md`: a rebuild in a fresh folder with the documented commands only, and how the outputs compared.
- `LINT.txt`: the output of the pre-release checker on the repository.
- `../MANIFEST.sha256`: the SHA-256 of every file as shipped; `python tools/check_pins.py` checks it and every pin.

## What each folder is

| claim | folder | contents | status |
|---|---|---|---|
| the theorem, Λ ≤ 0.449938 | `THEOREM-EC.md`, `REFEREE-THEOREM-1.md` | the proof record (version 2, with every file hash) and the final referee report (accept with fixes; all applied in version 2) | PROVED (AI-refereed) |
| Step 2, far region x ≥ 5000 | `tail/` | `TAIL-LEMMA-EC.md` (the lemma, version 2), `REFEREE-TAIL-1.md` (hostile read), `REFEREE-TAIL-2-CROSS.md` (cross-read against the blind twin); `tail_ec.py` (the box test, Arb), `sweep_e1.py` (the sweep), `step10_ec.py` (the bound beyond x = 2·10¹²), `verdict_e1.py`; sealed `BAR-E1-TAIL.md`; the 694 boxes in `e1/seg_01..11.jsonl`; controls `ctl_*`; spot values `spot_*`, `spot_v2/`; Lean `lean/TailECArith.lean`; the referees' scripts in `referee1/`, `referee2/` | CERTIFIED + PROVED |
| Step 3, near region [0, 5000] × [0.374, 0.5] | `cert/`, `e2/` | evaluator `cert/cert_core_ec.py`, walker `cert/cert_wind_ec.py`; sealed `e2/BAR-E2-MAIN.md` and `e2/BAR-E2-MAIN-amend1.md`; piece generator `make_pieces_e2.py` and `pieces_e2.txt`; the 50 walks in `e2/run/` (`.json`, `.ckpt.jsonl`, `.log`, with the pinned evaluator and walker copies); combiners `cert_combine_e2.py` and the hardened `cert_combine_e2a.py`; negative tests `negtests_e2*.py`; verdicts; low control `e2/low/`; the pre-seal toy tests `ctltest*` | CERTIFIED |
| coefficients a_n, n ≤ 2·10⁶ | `probe/` | `ap_big.py` (exact eta-product expansion; writes `an_11a_eta.npy`, 16 MB, not shipped: re-create it with `cd probe && python -I ap_big.py`, file sha256 `070da475d789126806f17d6930a91ef7100d2b3b2850acf92639b74708314bbd`); `coeffs.gp` and `coeffs_11a.txt` (PARI reference) | input |
| controls | `e0/`, `e3/`, `xcheck/`, `e5/` | E0: far-region start and walker rate; E3: high-x winding 5 against PARI, refusal walk (the superseded PARI runs in `old_*`); E4: the evaluator against the blind replicator's balls; E5: the box test against the blind box seat | HOLD |
| Lean | `lean/`, `tail/lean/` | the arithmetic facts of the cover and the bound; a failing first attempt and a teeth file are kept | PROVED in Lean |
| independent seats | `blind-seats/` | `REPLICATOR-SPEC.md` (the brief of the blind replicator); `replicator/` (its evaluator, windings and RESULTS.json); `boxblind/` (the blind box test; its own coefficient array `an_eta.npy` is not shipped, `coeffs.py` re-creates it); `twin/` (the blind twin's general far-region lemma, floating-point only) | cross-checks; the twin's lemma is an open door, not used |
| open door: barrier route | `barrier/DESIGN.md` | a feasibility design (not sealed, not refereed, nothing run) | UNTESTED |

Names used inside the files:
- `BAR-*.md` is a sealed prediction; `*-amend1.md` a hashed change sealed before the data it covers; `THEOREM-*.md` a
  proof record; `REFEREE-*.md` a referee report; `verdict_*.py` / `score_*.py` the sealed scorers.
- "Lead", "proof seat", "coordinator", "referee seat", "blind replicator", "blind box seat", "blind twin" and "editor"
  are roles in the lab, not people. All of them are AI seats.
- References such as "LOG.md 21:03", "doctrine #40" or a ten-digit ledger id point to the lab's log, rules and ledger,
  which are not shipped; the seal and score entries are in `seals/SEALS.md`.
- `A45` is our weight-1 record (Theorem 1(a) of debruijn-newman-degree-two), the template this work ports.
- Some files mention lab files that are not shipped (drafts, the lab log, third-party PDFs, superseded code, the
  coefficient arrays). `THEOREM-EC.md` quotes the hash of `probe/an_11a_eta.npy`, which `ap_big.py` re-creates exactly.
- The evaluator's docstring still says "DRAFT PORT (not sealed, not refereed)". The file was sealed unchanged (the walks
  are pinned to its hash) and has since had a referee read (`REFEREE-THEOREM-1.md`, item 2a).
- Placeholders such as `<LAB>`, `<MEMCAP>` and `<SEATS>` stand for folders of the working machine (`../PATCHES.md`). The
  lab's shell runners (`*.sh`) carry them and are records of the runs; `tools/reproduce.py` restores them in its work
  folder before running anything, because the hardened combiner checks the hash of `e2/run_e2.sh`.

## Software
| software | version used for the shipped outputs and the clean-room rebuild |
|---|---|
| Python | 3.11.9 |
| gmpy2 | 2.3.1 (MPFR 4.2.2, MPC 1.4.0, as bundled in the PyPI wheel) |
| mpmath | 1.3.0 (`iv` interval arithmetic in the evaluator's majorants) |
| python-flint | 0.9.0 (Arb balls in the far-region box test) |
| numpy | 2.4.4 (integer arrays only: the coefficients and their partial sums) |
| matplotlib | 3.11.0 (figures only) |
| PARI/GP | 2.17.3, one thread (`-D nbthreads=1`); only for predictions and controls, never in a certified step |

Install: `python -m venv venv`, then `venv/bin/pip install gmpy2==2.3.1 mpmath==1.3.0 python-flint==0.9.0 numpy==2.4.4
matplotlib==3.11.0` (on Windows `venv\Scripts\pip`).

## How to rebuild

From the repository root:
```
python tools/check_pins.py                   # every pin, every path patch, every manifest line
python tools/reproduce.py <new work folder>  # the 12 steps below; --quick skips S9 and S11
```
`reproduce.py` copies the repository into the work folder, restores the placeholders there, runs each step with the
shipped programs and compares each output with the shipped file. The comparison rule (`tools/canon.py`): run-time values
(keys such as `secs`, elapsed-time stamps, memory-cap lines) are removed; every other character, including every digit of
every argument sum, radius, margin and count, must agree.

| step | what is re-run | compared with | time |
|---|---|---|---|
| S1 | `probe/ap_big.py`: the coefficient array a_n, n ≤ 2·10⁶ | file sha256 quoted in `THEOREM-EC.md` | seconds |
| S2 | `e2/cert_combine_e2a.py` on the 50 stored walks (structure, chains, logs, two-point paths, form, coverage, winding) | `e2/run/combine_a.json` | 1 s |
| S3 | `e2/negtests_e2a.py`: N0 (unaltered copy, must hold) and N1-N7 (each must fail on the check it targets) | `e2/negtest_a.json` | seconds |
| S4 | `e2/verdict_e2a.py` | `e2/verdict_e2a.json` | 1 s |
| S5 | the walk up the right edge x = 5000, from scratch | `e2/run/e2_right.json`, `.ckpt.jsonl` | about 20 s |
| S6 | the walk down the left edge x = 0, from scratch | `e2/run/e2_left.json`, `.ckpt.jsonl` | 1 s |
| S7 | low positive control: winding 1 around [5, 15] × [−1/5, 1/5] | `e2/low/wind_low_e2.json` | 2 s |
| S8 | `tail/step10_ec.py`: the numbers of the bound beyond x = 2·10¹² | `tail/step10_ec_out.json` | seconds |
| S9 | `tail/sweep_e1.py 3125 3750`: segment 3 of the far-region sweep, 9 boxes including the one with the smallest margin | `tail/e1/seg_03.jsonl` | about 1.5 minutes |
| S10 | `tail/verdict_e1.py`: the sealed scorer of all 694 boxes, Step 10 and the controls | `tail/e1/verdict_e1.json` | 1 s |
| S11 | high-x positive control: winding 5 around [4996, 5000] × [−1/2, 1/2], the refusal walk, the sealed scorer | `e3/wind_high_e3.json`, `e3/score_e3.json` | about 1.5 minutes |
| S12 | `figures/make_figures.py` | `figures/*.svg`, byte for byte | seconds |

**Not re-run by the script** (hours, or another program): the other 48 walks of the near region (run them with
`e2/run_e2.sh <run dir> e2/pieces_e2.txt <piece>` after restoring the placeholders; 14.24 CPU-hours in all); the other
685 far-region boxes (`tail/run_e1_sweep.sh`, about 2 hours on two cores); the PARI predictions of the controls; the
blind seats' programs; the Lean files (Lean 4 with Mathlib).

## Figures
The three figures of the front page are drawn from files of this bundle only: `python figures/make_figures.py .` from
the repository root (sources of every number: `../figures/CAPTIONS.md`).
