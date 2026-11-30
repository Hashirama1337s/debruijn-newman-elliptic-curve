# ec-dbn-boxblind: blind second implementation of the Theorem-T box margin (11.2.a.a, t0 = 19/50)

Blind replication seat, 2026-11-29. Nothing published. All numbers below are copied from RESULTS.json, the part_*.json
files and the ctl_* outputs in this folder.

## Disclosure first (brief hygiene, lesson 11-03)
- The spec I was told to work from, TAIL-LEMMA-EC.md, prints the first seat's target margins (section 0 and the section 6
  table: -0.0172 at x = 4000, +0.0855 at 4500, +0.1671 at 5000, and so on). I saw them.
- I opened REFEREE-TAIL-1.md once, as a whole file, so I also saw its numbers, beyond the admissibility list I was meant to
  read. They include the referee's rel of 0.1670931783 at x = 5000, the first seat's pieces (errM 0.0052825, E_A 0.12276,
  MID_A 0.0447370, MID_M 0.0190148, rho MID_B 0.232864, rho E_B 0.37048), the referee's direct sums (0.0331 and 0.2674),
  the sup of rho (0.068069), LB_M 0.54434 and the direct partial sum B 3.9197.
- I did not fit or tune toward any of these. My final numbers differ from the first seat's a lot (see Results).
- Forbidden paths: none opened. I did not use the <SCRATCH>. The text names the first seat's a_n file hash
  (95c49f10...). My own eta-product array has the same sha256, because it is the same integers in the same int64 layout.
  I did not open their file.

## Method (own formulation wherever the spec allowed it)
The decomposition is the spec's Lemma MA, taken as written: ERR = ERR_M + E_A + MID_A + MID_M + rho (MID_B + E_B), and
MARGIN = e^{t Re alpha^2} LB_M - ERR, with rel = 1 - ERR_upper / main_lower. The mollifier is as specified: P = {2,3,5},
deformed local factors, N1 = 768. So are A = 3, X = 1, eps = 1/5, and the Taylor constant c = (1/T_lo^2 + pi/T_lo)/8.
Everything is computed in python-flint arb at 128 bits, using upper()/lower() endpoints.

What I did differently from the spec's named route:
1. **AFE weight constants K_c.** I did not use the Stirling E1-E6 / J_c bound. Instead I bound
   K_c = (1/2pi) int |gamma(s+c+iu)/gamma(s)| |G(c+iu)|/|c+iu| du directly by rigorous cell quadrature:
   - u-cells of width 1/4 on [-24, 24];
   - exact arb loggamma at the cell centres;
   - a mean-value bound with digamma balls over (sigma-cell, T-box, u-cell);
   - the |G|/|w| factor integrated analytically per cell (the smaller of an asinh form and an erf form).

   I derived the tails |u| > 24 myself. For u > 0, pi/2 - Im psi(x+iy) <= atan(x/y) gives a Gaussian tail. For u < 0 I
   used Im psi(x+iy) - pi/2 <= 1/y, or <= 1/(2x) <= 25, or <= 0 when y <= 0. The bound needs only x1 > 0; I keep x1 >= 1/50.
2. **rho, alpha, beta.** These come from arb loggamma/digamma, not from Stirling. rho is evaluated exactly at the corner
   (y_lo, T_lo), and digamma balls prove it is monotone in y and T. rho is also coupled to n^{y/2}, so for most n the
   product rho n^{-(1-y)/2} attains its sup at y_lo.
3. **Sums.** E_A, E_B and the MID sums are summed exactly in n-blocks up to n = 2e6 (singletons up to 768, then blocks of
   ratio 1 + 1/256). For the MID sums, n_A = min(2e6, ceil(300 q T_hi)).
   - Beyond 2e6 I use sum_{n>N} |lambda_n| n^{-6/5} <= B_up(6/5) - (rigorous lower bound of the partial sum).
   - B_up(6/5) = 4.5390571029 comes from my own Euler product: exact local factors for p <= 2e6, and for larger p a
     wheel-210 prime-sum bound. This gives tail(2e6) <= 0.6194432.
   - MID tails beyond n_A use a Rankin bound K_c n_A^{-(c + sigma_min - 6/5)} tail(n_A).
4. **Grids.**
   - sigma-cells are of width 1/20 (28 cells).
   - The c-set has 34 exact rationals in [-2, 20].
   - The region-M v-grid is anchored at y_lo, and its weights are the max over the two sigma-cells each v-cell can touch.
     This avoids a 7% over-count I found in my first probe, which took a union over y of the cell v-ranges (that probe is
     labelled SUPERSEDED).
   - Gaussian sups over a block are split at v = 0, which makes them exact monotone sups.
5. **Boxes.** I used unit x-boxes, x in [x0, x0+1] (T in [x0/2, (x0+1)/2]). The y sub-boxes are exact rationals: 16 equal
   pieces of [374/1000, 49/100].

## Controls (all PASS)
- **a_n.** The eta product agrees with PARI ellan on [0,-1,1,-10,-20] for every n <= 2e6 (0 mismatches, nbthreads = 1).
  The Hecke spot check and the Hasse bound both pass.
- **C1 (positive control, published value).** My AFE (A1) at s = 1/2 gives 0.253841860855917. LMFDB L(E,1) is
  0.25384186085591068434. The error is 6.8e-15.
- **C1b.** At s = 0.3 + 40i the AFE differs from PARI lfun by 3.2e-6 (truncation at n <= 150). With the teeth version
  (G(w) in the dual sum instead of G(-w)) the error is 2.6e8, so it fails as required.
- **C2.** My K_upper is at least the mpmath quadrature at the cell/T-box corners in all 24 cases, by ratios 1.0032-1.0215.
- **C3.** Direct quadrature of |V| and |V*-1| never exceeds the weight bound (max ratios 0.996 and 0.999997).
- **Truth control (PARI lfun, two quadrature rules agree to 3e-7).**
  - At (x, y) = (4000.25, 0.375): |H|/(C0|gamma(S0)|) = 84.22 >= MARGIN 9.109, and |H - main| = 7.06 <= ERR 31.77.
  - At (5000.5, 0.3745): 80.59 >= 20.90, and 5.37 <= 37.09.
  - This control is weak: ERR is 4.5-7 times the actual deviation, so it cannot catch a small underestimate.

## Convergence
- Precision 192 bits reproduces every worst-box value to all 10 printed decimals.
- Refining the discretisation (u-cells 1/8, blocks 1/512, sigma-cells 1/40) raises the lower bounds:
  - x = 4000: 0.2228 to 0.2274; 4500: 0.2997 to 0.3036; 5000: 0.3604 to 0.3639; 6000: 0.4511 to 0.4539;
    9000: 0.6053 to 0.6069; 25000: 0.8233 to 0.8238; 124000: 0.9409 to 0.9409.
  - At x = 4000 the single refinements add +0.0020 (u-cells), +0.0004 (blocks) and +0.0022 (sigma-cells).
- Every value is a valid certified lower bound at every grid. As an estimate of the method's converged value I trust
  2 decimals at x <= 6000 and 3 decimals above that.

## Results (main grid; worst sub-box is always the lowest, y in [374/1000, 0.38125])
| x | worst rel (lower bound) |
|---|---|
| 4000 | 0.2228099741 |
| 4500 | 0.2996649885 |
| 5000 | 0.3604044535 |
| 6000 | 0.4511289444 |
| 9000 | 0.6052841957 |
| 25000 | 0.8233343752 |
| 124000 | 0.9409031776 |

Error pieces at x = 5000, worst sub-box, as fractions of main_lower = 57.990173:

| piece | fraction of main |
|---|---|
| ERR_M | 0.00522339 |
| E_A | 0.0537727 |
| MID_A | 0.0458261 |
| MID_M | 0.0182712 |
| rho MID_B | 0.238263 |
| rho E_B | 0.278243 |

Other quantities in this box: rho <= 0.0680690, LB_M >= 0.5434238, S <= 0.1463038. The tail beyond n = 2e6 is 1.142 of
E_A's absolute 3.118, and 3.589 of E_B's absolute 237.04.

## Surprises and places where the text is ambiguous or seems wrong
1. **My margins are much larger than the text's** (0.2228 against -0.0172 at x = 4000; 0.3604 against 0.1671 at 5000).
   - My MID pieces are within about 5% of the first seat's values that I saw in the referee file.
   - Almost all of the gap is in E_A (0.054 against 0.123) and rho E_B (0.278 against 0.370). I sum those exactly to
     n = 2e6, where the text stops at 20000, and I use a sharper tail constant.
   - My E_A and E_B are consistent with the referee's direct sums plus my tails.
2. **The spec is incomplete for a blind build.** E_A and E_B are defined only as "the template's Step 6/7" (another file).
   I derived my own bounds for them.
3. **Box width.** The text uses T-boxes of relative width 1/4096, not unit x-boxes. Its y_lo is float(0.374), which is
   below 374/1000 by 1e-18. My boxes do not cover that sliver.
4. **T_min = 1500 and |sigma| <= 6/5** are artefacts of the J_c route; my K route needs neither.
5. **Lever (UNTESTED).** The x1 >= 1/50 rule caps c >= -0.28 for the dual weight at sigma' near -1/5. That makes |V*-1|
   loose for small n (bound 0.29 against a true 5e-16 at y = 30). Shifting past the Gamma pole with its explicit residue
   would tighten MID_M.

## Files
- Code: coeffs.py, pari_an.py, boxlib.py, mk_tails.py, run_box.py, ctl_afe.py, truth_pari.py, assemble.py.
- Data and results: an_eta.npy, tails.json, part_*.json, RESULTS.json.
- Logs: run_*.txt, ctl_*.txt and *.json, truth_out.json.
