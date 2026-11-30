# Captions and sources: debruijn-newman-elliptic-curve

Drawn by `figures/make_figures.py` (run from the repository root: `python figures/make_figures.py .`). Every plotted
series and every number below is computed by that script from the shipped files named here; nothing is typed in. The
curves of Figure 1 use only de Bruijn's rule as the README states it ("if every zero lies within distance Δ of the
line, then after turning the dial by t every zero lies within √(Δ² − 2t)").

Modesty check: no figure mentions BSD or the Riemann hypothesis except to say that nothing here bears on them; none
implies a bound for any function other than the L-function of the curve 11a.

## Figure 1 (hero): `figures/heat-dial-ceiling.svg`

**Point.** The whole proof in one picture: the classical ceiling on how far zeros can sit from the line reaches zero at
t = 1/2; a computer proof cuts the ceiling at t = 0.38, so it reaches zero earlier, at 0.449938.

**Caption.** As in README.md under "In plain words".

**Alt text.** Line chart of a ceiling (0 to 1) against heat dial t (0 to 0.53). The green curve starts at 1, drops
vertically at t = 0.38 from 0.49 to 0.374, then falls to zero at t = 0.449938; the grey dashed classical curve reaches
zero at 0.5. A side panel lists both end points.

**Sources.**
| plotted item / number | file | field / how |
|---|---|---|
| classical start Δ = 1 | `bundle/THEOREM-EC.md` | text "With Delta = 1 and t = 19/50" (Step 1′) |
| t = 0.38 = 19/50 | the 50 walk files `bundle/e2/run/<piece>.json` (names in `bundle/e2/pieces_e2.txt`) | `t` (all equal "19/50"; asserted) |
| inner edge 0.374 = 187/500 | same walk files | smallest y among the `path` end points |
| ceiling 0.4899 at t = 0.38 | computed: √(1 − 2·19/50) = 0.4898979 (printed rounded up: it is a ceiling) | |
| bound 0.449938 | computed: 19/50 + (187/500)²/2 = 224969/500000; asserted to appear in `bundle/THEOREM-EC.md` | |
| walks hold | `bundle/e2/run/combine_a.json` | `holds` true, `winding_zero_certified` true, `pieces` 50 (asserted) |

## Figure 2: `figures/zero-free-band.svg`

**Point.** Where the computer proof lives: a walked rectangle up to x = 5000 and a far-region strip beyond it, both
inside the band that de Bruijn's rule leaves open.

**Caption.** As in README.md under "The computer step" (first figure).

**Alt text.** As in the README's image line.

**Sources.**
| plotted item / number | file | field / how |
|---|---|---|
| the green rectangle [0, 5000] × [0.374, 0.5] and the 50 walk segments with their hand-over ticks | `bundle/e2/run/<piece>.json` | `path` end points |
| 50 walks, 73,995 evaluations, winding 0 | `bundle/e2/run/combine_a.json` | `pieces`, `points` (equal to the sum of the walks' `points`; asserted), `winding_zero_certified` |
| tail strip from x = 5000, y from 0.374 to 0.49 | `bundle/tail/e1/seg_01.jsonl` | first box: 2·`T_lo` = 5000 (asserted equal to the walk's right edge), `y_edges` first and last |
| 694 boxes | `bundle/tail/e1/seg_01..11.jsonl` | line count; asserted equal to `boxes` in `bundle/tail/e1/verdict_e1.json` |
| de Bruijn edge 0.4899 | computed as in Figure 1 | |
| written bound beyond 2·10¹² | `bundle/tail/step10_ec_out.json` | `RESULT` true (asserted) |

## Figure 3: `figures/tail-margin.svg`

**Point.** The far-region estimate never comes close to failing: every one of the 694 boxes has a certified margin
above zero, the smallest 0.12429.

**Caption.** As in README.md under "The computer step" (second figure).

**Alt text.** As in the README's image line.

**Sources.**
| plotted item / number | file | field / how |
|---|---|---|
| each step: x range and height | `bundle/tail/e1/seg_01..11.jsonl` | x from 2·`T_lo` to 2·`T_hi`; height = smallest of the 16 `rel_lower` values |
| the chain is contiguous | same | asserted: each box's `T_hi` equals the next box's `T_lo` |
| smallest margin 0.12429, box x from 6,422 to 6,623 | `bundle/tail/e1/verdict_e1.json` | `min_subbox_margin` 0.124299122 (printed rounded down) and `worst_box` [3211.118..., 3311.466...] times 2 (end points printed rounded outward); asserted equal to the minimum over the plotted steps |
| spikes at segment starts | `bundle/tail/e1/seg_*.jsonl` | the first box of each segment is narrower (`w`), which gives a larger margin |
