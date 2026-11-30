# REFEREE-THEOREM-1: final hostile referee on THEOREM-EC.md (Lambda(11.2.a.a) <= 0.449938, z-scale); 2026-11-29

Referee seat. THEOREM-EC.md sha256 396d0b53db361b3edfc4125b56c4ec03f8f533d713c580f20c64055864d9fa4f (matches the brief).
All 36 hashes in its table match the files. No author file edited. My scripts and outputs are in the <SCRATCH>,
folders refthm1_e1/, refthm1_e2/, refthm1_misc/ (every Python run under memcap 8; peak 0.44 GB).

## In plain words
The proof holds together. The heat-dial argument is used exactly as the opened source states it. The near region and the
far region meet with no gap at any edge, and the float edges fall on the safe side. I re-ran one near-region walk and the
tightest far-region box: both came out digit for digit the same as the sealed runs. The ported evaluator and the new
combiner have no mathematical error. What needs fixing is labels, a citation list, a novelty sentence and one combiner
hole that this run never hit.

## Verdicts

**1. Assembly logic: CORRECT.**
- Dobner arXiv:2005.05142v2, Thm 3, p. 9 (OPENED, text layer). Hypotheses: phi integrable, conjugate-symmetric,
  "O(e^{-|u|^b}) for some b > 2". Conclusion: "all the roots of G_t lie in the strip |Im z| <= (max(Delta^2-2t,0))^{1/2}".
  Step 5 matches p. 11: "applying Theorem 3 with phi(u) := e^{t0 u^2} Phi_F(u), we may conclude t in Z".
- Phi is real, even (Step 0) and decays doubly exponentially, and e^{(19/50)u^2} Phi decays the same way.
- Both uses have t > 0: from t = 0 with Delta = 1 the top is sqrt(1 - 38/50) = sqrt6/5 = 0.4898979; from t = 19/50 with
  Delta = 0.374 the bound is 0.449938.
- Cover:
  - E2 is the closed box [0, 5000] x [374/1000, 1/2] (winding 0, plus the cone condition on the boundary).
  - E1 covers T in [2500, 10^12] x [float(0.374), float(0.49)]. My own audit: 694 boxes chain 2500 -> 1e12 exactly,
    smallest lower end 0.124299122.
  - Step 10 starts at exactly T_hi = 1e12.
  - Exact rationals: float(0.374) = 3368692521273131/2^53 < 374/1000; float(0.49) = 2206763817411543/2^52 < 49/100,
    and its square is > 24/100.
  - x = 5000 and y = 0.374 are covered twice. x < 0 and y < 0 follow from H(-conj z) = conj H(z) and evenness.
- Fix (wording): in Step 1, derive entireness and finite order from the Fourier representation (Phi decays doubly
  exponentially on both sides). No Hecke citation is needed for that.

**2a. Evaluator port: CORRECT WITH FIXES.**
- Diff against the A45 cert_core.py: only CHG-a..d. The walker differs only in its import.
- Verified:
  - the Mellin weight e^{ku} (re-derived for any k; gives C_0 = q^{1/2});
  - the evenness algebra;
  - C = 11^{-1/2} S^4: |eta|^2 |eta(11 tau)|^2 <= S^4 11^{-1/2} Im(tau)^{-1}, S by SL2(Z)-invariance of |eta| y^{1/4},
    maximum of e^{-pi y/12} y^{1/4} at y = 3/pi >= sqrt3/2;
  - the q-side bound: q^{(2+22)/24} = q, |1 - q^n| <= e^{|q|^n}, r^11/(1-r^11) <= r/(1-r), so |f| <= r e^{4r/(1-r)};
  - the tail log-derivative -4 pi Y (1 + 4r/(1-r)^2) <= -4 pi Y;
  - the quadrature strip (pi/4 - 3 delta, pi/4 - delta) lies inside the strip where Phi is analytic.
- Trefethen-Weideman SIAM Rev. 56 (2014) Thm 5.1, p. 400 (OPENED): "|I_h - I| <= 2M/(e^{2 pi a/h} - 1)". This equals the
  code's qerr.
- Numeric sanity (mine): max |f| Im(tau)/C over 42 sample points = 0.974022 <= 1, with C = 0.107780760497.
- Fixes:
  - (i) Add mpmath 1.3.0 iv (the majorant integrals) and libm sin (cosmin, cosp) to the instrument assumptions. The A45
    record listed iv; this one omits it.
  - (ii) cauchy_bound uses float theta and the float contour pi/4 - dp. Its relative offsets, about 1e-12 or less by my
    estimate, are absorbed by the 0.98 cone factor and the >= 1% slack of each 0.01 Riemann cell. State this.

**2b. E2 combiner: CORRECT WITH FIXES.**
- Logic verified:
  - the sub-segment rule is identical to the walker's;
  - checkpoint done = 1..n, each end is checked, npts rises by >= 2 per sub-segment, and the last checkpoint equals the
    JSON;
  - one hash header per invocation;
  - coverage with exact rationals;
  - |A| + R < pi, with R inflated by (1 + 54 * 2^-52)(1 + 2^-50).
- My independent re-implementation: 50 pieces, 73995 points, 402 sub-segments, all edges tiled, argsum 1.505822e-53,
  radius 6.338765e-07, no resume lines.
- Fixes:
  - (i) A piece is classified by its first and last points only, so a multi-point path with a detour would pass. Assert
    len(pts) == 2 and add an N7 detour negtest. All 50 sealed paths have 2 points, so this run is unaffected.
  - (ii) ECDBN_FORM is not recorded in the JSON or logs. run_e2.sh sets 11a, the default is 11a, and my e2_right re-run
    gives the same 36865 nodes. Record it from now on.
  - (iii) "Trusts nothing a walk declares" overstates. The combiner checks structure and consistency, not step arithmetic.

**3. Citations and root number: CORRECT WITH FIXES (labels).** OPENED by me:
- DLMF 27.14.14: "eta((a tau+b)/(c tau+d)) = eps (-i(c tau+d))^{1/2} eta(tau)". With a = 0, b = -1, c = 1, d = 0 and
  s(0,1) = 0 this gives eps = 1. DLMF 23.18.5 gives the same, principal value.
- LMFDB L-function 2-11-1.1-c1-0-0: "Lambda(s)=11^{s/2} Gamma_C(s+1/2) L(s)" "= Lambda(1-s)"; sign 1; rank 0.
- Deligne, Weil I, Theoreme (8.2), p. 302 (Numdam text layer, OCR): "les racines ... sont de valeur absolue p^{(k-1)/2}".
- Hasse: encyclopedia page only: "proven by Helmut Hasse in 1933, ... published ... in 1936". Hasse 1936
  (doi:10.1515/crll.1936.175.193) NOT opened.
- Root number +1, checked independently:
  - Step 0 algebra plus DLMF;
  - my raw q-series check: Phi(-u) = Phi(u) to relative 1.6522e-51, 6.4555e-51, 8.0382e-51 and 1.3668e-48 at
    u = 0.05, 0.2, 0.5, 0.9;
  - PARI: ellrootno 1, lfunrootres 1, Atkin-Lehner -1;
  - Hasse holds for p <= 4000 (0 violations; sanity only).
- Fixes:
  - Relabel "Hecke's functional equation (STANDARD)": Step 0 plus the Mellin identity derive it from DLMF 27.14.14, so
    it is PROVED-CITED.
  - Mark Deligne 8.2 OPENED in Status. Step 1 already says so; the Status line says "not opened".
  - Drop Hasse (Deligne suffices) or cite Hasse 1936 as not opened.

**4. Normalisation: CORRECT.**
- Dobner eq. (6) (OPENED) uses the same e^{tu^2} kernel and s = (1+iz)/2.
- Lambda_PARI(s + 1/2) = 2 q^{1/2} xi(s), re-derived.
- The scale of Andrade-Chang-Miller: substituting u -> u/2 turns t into t/4, so 0.449938/4 = 0.1124845.
- The tail lemma and the walker share T = x/2 and s0 = (1-y)/2 + iT.

**5. Status honesty: CORRECT WITH FIXES.**
- (a) Fix the Deligne/Hasse label clash in Status.
- (b) Make the instrument-assumption list complete (2a(i)).
- (c) Novelty. Keep "no first beyond the floor", and add:
  - the floor dates: arXiv API to 2026-11-04, Zenodo to the morning of 2026-11-29;
  - the 11-29 Zenodo check. Zenodo 24653132 (OPENED, ch. 21) gives only "0 <= Lambda_Delta <= 1/8", the classical bound
    in its x-scale. Zenodo 24664488 (ABSTRACT) bounds zeta only.
  - what is not covered: Zenodo 24653129, sections I.15.1.5-6, NOT opened; arXiv 11-04..11-29 seen only through
    SNIPPET-level searches, with no newform hit.
- (d) Disclose: E2 ran 6 walkers at once. Doctrine #40 caps this at two, and the bar left the count "pending the
  coordinator's ruling"; no ruling is logged.
- (e) The pinned evaluator's docstring still says "not refereed". Leave the file unchanged and note this in the theorem.

**6. Re-runs: CORRECT (exact reproduction).**
- E2 piece e2_right:
  - argsum -0.070934022148471495249779625248482914507410826470687380815127 and argrad 2.4949904154527424e-28, both
    identical to the sealed run;
  - 4 points, 36865 nodes, 16 s.
- E1 worst box [3211.1182808876038, 3311.4657271653414]: all 16 lower ends identical to the sealed record, minimum
  0.124299122, 10.7 s.

## What blocks release
Nothing in the mathematics or the certificates. Before release:
- the label, citation and novelty fixes (3, 5a-c);
- the combiner's two-point assertion (fixed, or disclosed);
- the owner's explicit yes.

The review stays AI-only; say so.

## Overall: ACCEPT WITH FIXES

## Single next strike
Write THEOREM-EC v2 with the fixes and floor dates. Run a two-point-asserting combiner, with an N7 detour negtest, on the
existing e2/run outputs under a sealed amendment; this costs seconds.
