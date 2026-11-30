# ECDBN barrier route: design and feasibility (design seat, 2026-11-29)

NOT sealed, NOT refereed, nothing published. It scores no test. Twin folder not read. The only files written are in barrier/.
Labels: **PROVED** (a written proof exists, here or in an opened source; "cited" = rests on that source, referee pending),
**NUMERICAL** (unsealed probe on this machine, midpoints of the certified evaluator, or a timing), **UNTESTED** (reasoning only).
Scale: Polymath/Dobner z-scale throughout (H_0(z) = C xi((1+iz)/2), classical bound 1/2).
Target: Lambda(11.2.a.a) <= t0 + y0^2/2 = 0.449938 with t0 = 19/50, y0 = 0.374.

## 0. In plain words
The current plan is like inspecting a whole wall to show it has no crack, today, at t0. The barrier method inspects a thin
strip of that wall at every moment from 0 to t0 (a fence that cracks cannot cross), and inspects the rest of the wall only at
time 0, where the check needed is much weaker than full RH. For zeta that time-0 check was free (Platt's published RH
verification). **For 11a it is not free: nobody has published a certified check to the height we need.** So we would have
to do it ourselves. The cheapest way is counting sign changes on the real line plus Turing's method. That costs about 2-3
core-hours, the fence costs 0.2-0.8, and the 14 core-hour walk goes away. The saving is real (about 4x) but small in wall time
(about 1.5 h on 9 cores), and it needs new code plus a new written proof. It pays off for Delta and for a family of curves.

## 1. The exact Polymath criterion (arXiv:1904.12438 v2, opened this seat; PDF text extracted locally)

Locations: Theorem 1.2 (p. 2); Proposition 3.1 (pp. 12-14); Theorem 3.2 = de Bruijn's Theorem 13 (p. 14); Proposition 3.3
and its proof (pp. 15-16); the "larger and simpler" barrier box (p. 3); the parameters used (section 8, p. 37:
t0 = 0.2, y0 = 0.2, X = 6x10^10 + 83952 - 0.5, with condition (i) taken from Platt's RH verification, section 8.2 p. 38).
Lab copyright rule: one verbatim quote per write-up. Everything else below is restated in our notation with its page number.

The one quote, Prop. 3.3(i), p. 15: "There are no zeroes H0(x + iy) = 0 with 0 ≤ x ≤ X and"
(it continues with sqrt(y0^2 + 2 t0) <= y <= 1).

**Criterion (Prop. 3.3 + Thm 3.2, restated).** Let t0, X > 0, 0 < y0 <= 1, Y(t) := sqrt(y0^2 + 2(t0 - t)), w := sqrt(1 - y0^2). If
- (i) H_0(x+iy) != 0 for 0 <= x <= X, Y(0) <= y <= 1;
- (ii) H_t0(x+iy) != 0 for x >= X + w, y0 <= y <= sqrt(1 - 2 t0);
- (iii) H_t(x+iy) != 0 for X <= x <= X + w, Y(t) <= y <= sqrt(1 - 2t), for every 0 <= t <= t0;

then H_t0 has no zero with y >= y0, and Lambda <= t0 + y0^2/2. Theorem 1.2(i), stated for zeta (no zeros with
(1+y0)/2 <= sigma <= 1, 0 <= T <= X/2), is a weaker-looking form. The paper notes that Prop. 3.3(i) follows from it (p. 16, last
lines of the proof). **Condition (i) is NOT RH.** It asks only for a zero-free band next to the edge of the strip.

Our numbers (NUMERICAL, exact formulas): Y(0) = sqrt(0.899876) = 0.948618. So (i) is "L(s,11a) != 0 for 0.97431 <= Re s <= 1,
0 <= Im s <= X/2". w = 0.927429. sqrt(1 - 2 t0) = 0.489898. The barrier band at time t is y in [sqrt(0.899876 - 2t),
sqrt(1 - 2t)]: height 0.0514 at t = 0 and 0.1159 at t = t0. Its squared top minus squared bottom is constant (0.100124).
The paper also allows the simpler box [X, X+1] x [y0, 1] x [0, t0] (p. 3). We should NOT use it: the curved band stays about
0.95 away from the real zeros at small t. (In the probe the two boxes gave similar |H|/|H''| at x = 5001, but the curved band
is also shorter.)

**Hypotheses the proof actually uses, and their status for 11a (Dobner's degree-2 setting):**

| # | used in Polymath section 3 | 11.2.a.a | label |
|---|---|---|---|
| P1 | H_t even and real on R (Phi even, real) | Phi(-u) = Phi(u): Lean L4 (f1625618de) | PROVED |
| P2 | Phi > 0, so H_t(iy) > 0: no zeros on the imaginary axis (left edge x = 0) and H_t(0) != 0 (Hadamard) | f(iy) = q prod(1-q^n)^2(1-q^{11n})^2 > 0 for q = e^{-2 pi y} in (0,1), so Phi(u) = 2e^{2u} f(ie^{2u}/sqrt11) > 0 | PROVED (one line) |
| P3 | H_t entire of order 1 (zero count O(R^{1+o(1)})), Hadamard product with paired factors | Phi decays like exp(-2 pi e^{2abs(u)}/sqrt11), the same argument as for zeta | PROVED (cited; same proof) |
| P4 | backward heat equation dH/dt = -H'' (differentiate under the integral) | the same, from the decay of Phi | PROVED (cited) |
| P5 | no zeros of H_0 with abs(y) > 1 (the strip) | Euler product plus Hasse, functional equation (PHASE1 row 4) | PROVED (cited, Hasse not opened) |
| P6 | de Bruijn Thm 13: no zeros above y0 at t0 implies none above sqrt(y0^2 - 2(t - t0)) later; also y_k < sqrt(1-2t) < 1 for t > 0 | Dobner Thm 3, already in the chain (PHASE1 row 5) | PROVED (cited) |
| P7 | Prop 3.1(ii): repeated zeros split along Hermite roots; only Taylor expansion plus P4 | generic | PROVED (cited) |
| P8 | translation of (i) to L: zeros of H_0 = zeros of xi = zeros of L in the strip | gamma(s) = q^s Gamma(s + 1/2) has no zeros | PROVED |

The transfer is a literal re-run of pp. 12-16 with P1-P8. A proof seat should still write it out for 11a and a referee
should read it (UNTESTED as a lab document).

## 2. Does zero dynamics need anything special for GL(2)?
- **Simple zeros: not needed.** Prop. 3.1(ii) (Hermite splitting) covers repeated zeros. The proof of Prop. 3.3 first shows
  that a repeated zero cannot be the first one to reach the moving floor Y(t). PROVED (cited, read in full).
- **A zero at the centre: harmless for this criterion, and absent for 11a.** P2 gives H_t(0) > 0 for every t, so L(1, 11a) != 0
  falls out of Phi > 0 (consistent with rank 0). A central (real) zero would sit at y = 0 < Y(t), so it adds only a non-positive
  term to the drift sum. It would change only the Hadamard bookkeeping (a z^{2m} factor). PROVED (11a); UNTESTED as a written
  general remark.
- **The one GL(2) point to watch is P2 for curves that are not eta quotients.** The left edge x = 0 is excluded only because
  Phi > 0. For a general rank-0 newform, f(iy) > 0 for all y > 0 is not automatic. Check it per form: it is a 1-D certified
  check on y >= 1/sqrt N, by Fricke symmetry. If it fails, add a second thin barrier on the imaginary axis,
  H_t(iy) != 0 for Y(t) <= y <= sqrt(1-2t). That check is 2-D in (y, t) and cheap. 11a and Delta: PROVED positive (eta products).
- The conductor, the weight and the gamma shifts (mu = 1/2) enter nowhere in pp. 12-16. They enter only through P5 and P6,
  which are already in our chain.

## 3. Cost of each piece (probes in barrier/probe/; every run under memcap 8; each <= 10 min; NUMERICAL)
No PARI was used. All timings come from cert_core_ec at xb = 5050 (36,865 nodes, c = 30) on one core.

| probe | result |
|---|---|
| t = 0 walk, 10 units at y = 0.9486 and at y = 1 (x = 5001) | 82 points each = **8.2 points/unit, the same density as the t0 walk** (walker logs w0_*.txt) |
| barrier slices, full band boundary at X = 5001, t = 0, 19/100, 19/50 | 22-23 points per slice, winding 0 each (radius below 3e-26), 42 s each including a 19 s block build (wb_*.txt) |
| slab size (probe_tslab.py): min over band boundary of abs(H)/abs(H''), t = 0, 0.095, 0.19, 0.285, 0.38 | 0.068-0.070 at every t, so a first-order slab is dt of about 0.034 (dH/dt = -H''), about 11 slabs. The ratio is flat in t because it is set by abs(alpha)^2, about 14 (see item 5 of section 7) |
| real-axis signs (probe_signs.py), t = 0, [5001, 5011], spacing 0.25 | K = 0 evaluation 0.33 s/point (K = 12: 0.60 s); 10 certified sign changes, 0 unsure, against 11.4 from the RvM main term (dense spots need refinement) |
| phase normalisation (probe_phase.py; curiosity, see section 7) | 12-term Taylor step for G = H e^{-cz} against H: 2.1x longer (t0, y = 0.374), 2.7x (t0, y = 0.5), 4.6x (t = 0, y = 0.95); remainder ignored |

**Key finding (NUMERICAL):** the walker's step is set by the smooth gamma phase (abs(H'/H) of about 3.7 at x of about 5000),
not by the zeros. A 2-D walk at t = 0 near y = 1 therefore costs exactly what the t0 walk costs. Doing piece (i) as a
thin-rectangle walk [0, X] x [0.9486, 1] gives **no saving**: about 14 core-h, the same perimeter at the same density.

**Piece (i), done by sign changes plus Turing (recommended form).** Count real zeros of H_0 on [0, X] by certified signs.
Then prove the list complete with Turing's method for degree 2. Palojarvi-Zhao arXiv:2508.03023 is titled on exactly this; the
tail seat opened it only for Lemmas 3.1-3.3, and its Turing theorem is NOT opened (UNTESTED as an input). The cost scales like
sum over points of (cost per point, which grows with x). That is about 4 points/unit at x = 5000 and 1.33 core-s/unit, against
about 9.8 core-s/unit for the two-edge walk. That gives **(i) about 2-3 core-h** on the cost-model scale (14.2 core-h for the
walk), counting about 1.5x for refinement near close zero pairs and the block builds. NUMERICAL estimate.
This proves more than (i) needs: all zeros of L(s, 11a) with 0 < Im s <= 2500 are on the line and simple. Is that new?
- HIK (arXiv:2408.00187, section 7, opened) verify RH only for Delta to height 84 and for 37a to height 90. They do not cover
  11a, and their cost grows like (T log T)^2 zeros, so they cannot reach 2500.
- The LMFDB page for 11a lists 10 zeros with no statement about rigour.
- Buthe (arXiv:1308.6704, opened) gives a completeness method for elliptic curves but no 11a height.

So (i) has to be our own work. NUMERICAL (search, not a full prior-art gate).

**Piece (ii), the barrier.** We need about 11 slabs at the first-order size. A rigorous slab rule (bound H'' over the slab, or
use a t-ball in the node weights, safety factor 2-4) needs 20-45 slabs. Each slab is a winding at its start (about 22 points)
plus a boundary check valid for all t in the slab (estimate 2x the points) plus one block build per t (15-19 s). That is about
60-70 s per slab, so **(ii) about 0.2-0.8 core-h**. NUMERICAL estimate, UNTESTED rule. Per slab use the box
y in [Y(t_{k+1}), sqrt(1 - 2 t_k)], which contains the curved band for every t in the slab. Logic per slab: winding 0 at t_k,
and H_t != 0 on the box boundary for all t in the slab, so the zero count stays 0 (continuity, Rouche). UNTESTED as code;
PROVED as logic (argument principle and Hurwitz).

**Piece (iii), the tail.** Unchanged: TAIL-LEMMA-EC Theorem T, swept from X + w. y in [float(0.374), 0.49] covers
[0.374, 0.4899]. Same cost in both routes (BAR-E1, about 2-3 core-h). X = X_T - 0.93, with X_T = 5000 by the BAR-E0 0.15-rule
(margins NUMERICAL spot boxes, sweep pending).

| route | region work | shared work | total (NUMERICAL) |
|---|---|---|---|
| walk (current) | about 14 core-h (cost model; this probe's isolated timings suggest about 7-14) | tail 2-3 | about 16-17 |
| barrier | (i) 2-3 + (ii) 0.2-0.8 | tail 2-3 | about 5-7 |
| walk with phase normalisation (section 7, UNTESTED rigour) | about 5-7 | tail 2-3 | about 8-10 |

The development cost is not in the table. The barrier route needs: a Turing completeness bound for L(s, 11a) (written,
refereed), a certified sign counter with refinement, slab code (t-ball or Taylor-in-t), a lab write-up of Prop. 3.3 for 11a,
and two new BARs. That is probably more than the 10 core-h it saves on 11a.

## 4. Value of a second, independent route (same theorem)
- It shares the evaluator (cert_core_ec), the tail lemma, and the walker (if the slices reuse cert_wind_ec). The sign-change
  piece uses only the evaluator.
- What it independently guards: the long-edge coverage and the chain of about 80 checkpointed pieces in the t0 walk, the combiner,
  and the "direct" logic. It replaces them with de Bruijn plus zero dynamics.
- What it does NOT guard: the evaluator and Tail Lemma A. Those are the referee's top risk (TAIL-LEMMA-EC section 11; PHASE1
  section 8).
- So the gain in confidence is **modest**. The blind replicator, BAR-E3 and two A45 reads already cover the walker. The
  stronger by-product is a certified "GRH for 11a up to height 2500, all zeros simple" (UNTESTED as new; prior-art gate needed).
  That should ride inside the flagship, not ship as a piece on its own (no piecemeal publishing).
- To make the second route genuinely independent, piece (i) would need a different evaluator, for example a rigorous smoothed
  AFE on the line, built from Lemma A's machinery. UNTESTED.

## 5. Scaling
Both routes cost about X_T^2 (number of points times cost per point, both growing with x), so the barrier gains a constant
factor of about 3-5x, not a better exponent. (The (i) density of about 4 points/unit is against 16.4 for the two walk edges,
and K = 0 evaluations cost 0.55 of K = 12 ones.)
- **Delta** (walk 200-300 core-h at X_T of about 15-20k, PHASE1 estimate): zero density in the z-scale is
  (1/2 pi) log(x/4 pi), about 1.17/unit at 20k, close to 11a's. Scaling the 11a (i) figure by (X_T/5000)^2 gives
  **(i) about 18-48 core-h, (ii) about 1-3 core-h, total about 20-50 core-h against 200-300**. UNTESTED (Delta's tail start
  is itself only an estimate). That moves Delta from "several evenings" to "one or two". HIK's Delta RH (height 84) does not help.
- **Family of small-conductor rank-0 curves:** per curve the walk costs about 14-57 core-h (X_T 5-10k, if the tail start is
  similar; UNTESTED). The barrier route costs about 3-12 core-h plus one Phi > 0 check per curve (section 2). For 10 curves
  that is about 140-570 against about 30-120 core-h. The per-curve "GRH to height X/2" lists come as a by-product. Non-eta
  forms also need PHASE1 row 6' (evaluator) whichever route is taken.

## 6. Verdict: **WORTH IT ONLY FOR Delta/FAMILY**
- 11a alone: run the planned walk. The barrier saves about 10 core-h (about 1 h of wall time on 9 cores) and costs new
  proofs and code. NUMERICAL costs, UNTESTED development estimate.
- If Delta or a family is on the roadmap: build the barrier route **on 11a as the pilot**. There it can be checked against the
  walk (same theorem, two routes). Then it carries Delta at about 5x lower cost. Order: Turing for degree 2 (open PZ 2508.03023's
  Turing theorem, or Booker 2006) -> sign counter -> slab code -> Prop. 3.3 write-up and referee -> BARs.
- Do the decisive 10-minute test first (section 7, item 1). If phase normalisation makes the walk 2-3x cheaper, the barrier's
  advantage on Delta shrinks to about 2x and the verdict for Delta must be re-checked.

## 7. Better pass ("now make it better") and curiosities (all UNTESTED unless marked)
What a hostile reader attacks first: "you replaced a 14 core-h walk by a time-0 check that is itself a length-X scan". Right.
The first draft of this design costed (i) as a thin walk, and the probe showed that saves nothing (8.2 points/unit at t = 0,
NUMERICAL). Changes made:
1. **(i) re-cast as real sign changes plus Turing.** It uses real-valued signs, K = 0 evaluations and about 4 points/unit
   instead of about 16. This is what makes the route cheaper at all.
2. **Use the curved band, not Polymath's simpler box.** It is shorter, and at small t it stays about 0.95 from the real zeros.
3. **Phase normalisation (a lever for EVERY walk, both routes, Delta and the family).** The step is limited by the gamma
   phase. Walk G = H e^{-cz} with c the local mean of H'/H, changed per segment. Along a segment arg H = arg G + Im(c dz)
   exactly, and e^{-cz} has no zeros. The probe gives 2.1-2.7x longer steps at t0 (4.6x at t = 0), with the Taylor remainder
   ignored. The rigorous Cauchy remainder picks up a factor of about e^{abs(c) rc} (about 250 at rc = 1.5); probably fine at
   order 13, but untested. This may matter more than the barrier itself for the 11a budget.
4. **Chirp-z / NUFFT lever.** The evaluator is a node sum sum_k A_k e^{i z w_k} on a uniform grid w_k = kh + i theta. At
   equally spaced x (exactly what the sign counter uses) this is a chirp-z transform: O(N log N) per block instead of O(N) per
   point. With rigorous ball FFT error bounds, piece (i) could drop from hours to minutes. Not checked whether python-flint
   exposes a rigorous acb DFT.
5. **Slab normaliser.** Divide by the explicit main factor e^{t alpha(z)^2} (Polymath used a similar normalising factor B_t)
   before the slab test. It removes the smooth abs(alpha)^2, about 13, from dH/dt and would cut the slab count several-fold.
6. **Barrier placement.** Choose X where abs(H) on the band is large, as Polymath did (section 8.1), with a short scan near
   X_T.

Next decisive probe (10 min): a rigorous-remainder version of probe_phase on 50 units at t0. If the gain holds at about 2x or
more, re-cost both routes before any BAR is drafted.

## Files (barrier/probe/)
probe_tslab.py -> tslab_5001.txt; probe_signs.py -> signs_5001.txt; probe_phase.py -> phase_t0.txt, phase_t0end.txt,
phase_t0end_top.txt; walker runs (cert/cert_wind_ec.py, unchanged, c = 30) -> w0_y9486.*, w0_y1.*, wb_t0.*, wb_t19_100.*,
wb_t0end.* (.txt log, .json result, .ckpt.jsonl). Sources opened: arXiv:1904.12438 v2 (sections 1, 3, 8), arXiv:2408.00187
(section 7), arXiv:1308.6704 (abstract plus text search), the LMFDB 11a L-function page.
