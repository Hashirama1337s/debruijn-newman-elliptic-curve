# REFEREE-TAIL-2-CROSS: right-tail lemma, proof seat (A) against blind twin (B), 11.2.a.a, t = 19/50

Referee seat, 2026-11-29. UNSEALED-OK (cross-derivation, nothing scored). No author file edited. Scripts and raw outputs:
[a temporary folder of the working machine; name removed]
(refA.py, refB.py, refAD.py, refTruthN.py, refTruth.py and their .json/.jsonl outputs). All runs under memcap 8, peak 1.07 GB.
External sources: none opened by me; every check is against the two derivations, their code and the blind seat's RESULTS.json.

## In plain words
Both seats describe the same function, on the same scale and over the same strip, so nothing breaks at the base. A starts
30 times lower than B because it uses the curve's actual coefficients and a mollifier. Its error accounting is not smaller.
When I fed A's own machinery the worst-case coefficients that B has to allow, A's margin at x = 6000 came out at -5.75,
against B's -5.82: the same, to within the different ways they lose slack. A's lower bound sits below the independently
certified value at 4 of 4 points. The full complex deviation from A's main term uses 8-26% of A's error budget.

## 1. Normalisation: CORRECT (no blocker)
- Phi: A has 2 e^{2u} f(i e^{2u}/sqrt11), so int Phi e^{izu} = q^{1/2} xi. B has 2 (2pi)^{1/2} 11^{-1/4} e^{2u} f(...), which is A's Phi / q^{1/2}, so H_0 = xi.
  The two differ only by a positive constant. I re-derived B's Phi from Hecke's integral.
- Scale: both use s = (1+iz)/2, T = x/2 and s0 = (1-y)/2 + iT. The heat kernels match exactly under sigma = sigma0 + v/2, because (pi t)^{-1/2} dsigma = (4 pi t)^{-1/2} dv.
- Strip: t = 19/50 = 0.38 in both. A covers [float(0.374), 0.49], which contains B's [0.374, sqrt(0.24) = 0.48990].
- Root number: 11.2.a.a has Fricke sign -1, so its root number is +1, which meets B's hypothesis.
- Certified values: the blind seat's readout is q^{1/2} xi, the same as A's C_0. Lab and blind values agree, e.g. log|H(6000+0.49i)| = -4701.6980 in both.

## 2. Shared skeleton
| step | A | B | agree? |
|---|---|---|---|
| heat-kernel representation | 4.1 | S1 | identical |
| Stirling | DLMF 5.11 n=1, plus a psi remainder | DLMF 5.11, S-up/S-low | same source and constants |
| saddle / main term | Taylor of log gamma, c = (1/T^2+pi/T)/8, centred at psi | Lemma G, centred at log w | same main size: n=1 is 1.0 vs 1.0000498 (truth 1.0001394) |
| saddle error at x=6000, n=1 | TAY' = 1.424e-3 (true 3.71e-4) | eta_1 = 1.256e-3 (true 1.42e-4) | both valid for n = 1..12 (my quadrature) |
| AFE | own proof; G = e^{w^2/9 - i pi w/2}, middle strip only, cancels e^{+-pi u/2} | IK 5.3 cited from memory (GAP-3), G = e^{0.789 w^2} on the whole line, no cancellation | different weights, both valid |
| phase | absolute values; loses e^{t (Im alpha)^2} ~ 1.264 per term | kept by completing the square | **different** |
| coefficients | exact a_n; Rankin B(6/5) <= 5.26882 | d(n) sieve to 2e6, Dirichlet + Abel | no overlap |
| extending to all x | none: box criterion, sweep pending (G1) | monotone in T and y (S10) | **different scope** |

Places where they say different things about the same quantity:
- (a) Phase. B is tight per term. At x = 6000, n = 2, B's bound is 0.246706 against a true |I_2| of 0.246425, while A's kernel is 0.32471.
- (b) Whether the tail is proved:
  - A's "positive from ~4,100" interpolates between two spot boxes (-0.0172 at 4000, +0.0855 at 4500), each 1/4096 wide, and is not a tail theorem.
  - B's X0 = 124,000 is a monotone statement. I replicated its margin, +0.010637 at x = 124,000. B's numbers are floats (GAP-2), and I did not check its monotonicity proof (S10).
- (c) Name clash: A's Lemma M is the mollifier; B's Lemma M is monotonicity. Rename one before any merged write-up.
- (d) Scope at the common box: B's own hypothesis needs T0 >= 4000, i.e. x >= 8000. At x = 6000 B's functional was evaluated for comparison only.

## 3. Consistency of the gap: CORRECT, explained by form data, no missing term found
Common box: x = 6000, y = 0.374, t = 19/50. All values are relative to the n = 1 main term; A's are divided by e^{t Re alpha^2} = 137.30.

| piece | B (Deligne) | A's machinery with d(n) weights, N1 = 1 | A's machinery, exact a_n, N1 = 1 | A, Table 3 (D2) |
|---|---|---|---|---|
| n = 1 error | 0.00126 | 0.00142 | 0.00142 | n/a |
| A side (n >= 2) | 4.170 | 5.083 (+0.073 tail past 2e6) | 1.079 | 0.0597 + 0.0254 + 0.0068 + 0.0024 |
| B side | 2.646 | 1.581 (+0.016) | 0.287 | 0.2944 |
| margin | **-5.821** | **-5.754** | -0.367 (A's code: -0.414) | **+0.309** point / +0.289 box |

- Positive control: my float re-implementation of A's kernels reproduces A's own N1 = 1 run. errM agrees exactly. MA, MB and EB agree to 0.3%; EA and EB are 4% lower. They should come out lower, because A's arb code bounds the n > 20000 tail with a tangent while I summed every term to 2e6.
- Decomposition of the gap at x = 6000:
  - Deligne-only, the two frameworks are equal: -5.75 against -5.82.
  - The exact coefficients add about +5.3 (to -0.414 in A's code).
  - The mollifier and the glued main term add about +0.7.
- The 30x reach is therefore all form data, as A says. It is consistent with B's claim that a Deligne-only X0 "cannot drop much".
- **FLAG (the brief's literal rule; benign).** On form-free terms, B is smaller than A in these places:
  - A-side kernels, n = 2..12: e.g. n = 2 is 0.24671 for B against 0.32471 for A.
  - The B-side kernel at n = 1: 0.06367 against 0.09009.
  - The n = 1 saddle error: 1.256e-3 against 1.424e-3.
  - The aggregate A side: 4.170 against 5.083.

  The cause is (a). B keeps the Gaussian phase e^{-t(Im alpha)^2}, and A uses absolute values. A's kernels lie above the truth (n = 2: 1.318x), so A is the looser seat, not a seat missing a term. The opposite direction does hold on the B side: B's 2.646 is at least A-machinery's 1.581. Where they split, B spends 1.114 on n in [1000, 10^4], against A-machinery's 0.306.

## 4. Truth check: CORRECT (4/4)
The true values are the blind seat's F2 Arb balls, which are independent of the lab code. Columns: log of the lower bound on |H|; log|H|; complex deviation from e^{t alpha^2} D(s''); A's error budget ERR.

| point | A lower bound (point / BAR-E0 subbox) | log|H| blind | deviation / ERR |
|---|---|---|---|
| 6000 + 0.49i | -4702.3610 / -4702.4054 | -4701.6980 | 2.464 / 29.78 = 0.083 |
| 6500 + 0.374i | -5095.9343 / -5095.9883 | -5093.9351 | 14.89 / 56.57 = 0.263 |
| 9000 + 0.374i | -7058.3241 / -7058.3518 | -7056.9201 | 19.09 / 72.37 = 0.264 |
| 9000 + 0.49i | -7057.4526 / -7057.4796 | -7056.4448 | 7.872 / 38.91 = 0.202 |

The check uses the complex deviation, which is stronger than A's own check on the modulus. At 6500 the bound is loose mainly because LB = 0.571 while |D| = 1.416, i.e. the mollifier is conservative.

## Verdicts
1. Normalisation: CORRECT.
2. Skeleton: CORRECT WITH FIXES. Fix: in both documents, state the phase difference and the scope difference (spot boxes vs monotone tail), and rename one of the two Lemma Ms.
3. Gap: CORRECT. One benign flag, recorded above.
4. Truth: CORRECT.

## What blocks release
Nothing in this cross-check blocks release. The standing blockers are the authors' own gaps:
- A: G1, the sweep. Theorem T has no monotonicity, so the sweep must reach 10^12. Its cost is not estimated anywhere.
  - UNTESTED estimate: ~81,000 boxes of width T/4096 at ~10 s each is ~225 h, unless boxes widen with x.
- A: G3, Lean not run.
- B: GAP-2 (floats) and GAP-3 (the AFE and de Bruijn cited without being opened). A's §4.5 proof of A1 covers B's even-G AFE as a special case.

## Single next strike
Use the two lemmas together:
1. Interval-certify B's monotone Deligne-only margin at x = 124,000 (or Variant H at 44,300), with a referee pass on its S10.
2. Run A's BAR-E1 sweep only on [5,000, 124,000]. That is about 13,000 boxes, roughly 37 h at the current width (UNTESTED), and fewer if boxes widen.

This replaces a sweep to 10^12 with a bounded one.
