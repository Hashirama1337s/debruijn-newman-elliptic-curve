# BAR-E3-HIGHX - the walker sees zeros at the far end of the finite region (11.2.a.a, t = 19/50, x near 5000)

ECDBN lane lead, 2026-11-29. Analogue of BAR-A16 (the weight-1 record's release blocker), planned from the start here. Scale:
Polymath/Dobner z-scale (s = (1+iz)/2; classical 1/2).

## In plain words
A zero detector that never fires proves nothing. At the far end of the walked region we go around a small box that straddles the
real line, where zeros certainly sit; the walker must count exactly as many as an independent PARI computation finds. Then a
walk straight through one of those zeros must be refused.

## The PARI prediction (computed BEFORE this seal; files hashed in the seal)
pred_e3v3_1..14.gp (three grid points per piece, each piece <= 10 minutes): H_{19/50}(x) on the real axis for x = 4996, 4996.1, ..., 5000 (41 points) by the Gaussian average
H_t(x) = (4 pi t)^{-1/2} int e^{-v^2/(4t)} H_0(x - iv) dv with H_0(z) = Lambda_PARI(1 + iz/2)/2 (PARI 2.17.3 lfunlambda, direct, 40
digits; symmetric window |v| <= 10, trapezoid step 1/2, conjugate pairing of +-v), shares no code with cert_core_ec.py.
pred_e3v3_17.gp: H_{19/50}(5000 + i/2) the same way (full window; Lambda(s) = conj Lambda(2 - conj s) for Re s < 1; exact-zero accumulator), for the instrument check against the lab value
lab_H_5000_half.json (cert_core_ec.py, computed before this seal). A 7-point split (old_v2_7pt/) was stopped at 5
minutes because it would have overrun the 10-minute piece budget under load (disclosed; partial values kept there). Result summary: PRED_E3.txt (written in the sealing minute
from the PARI files by score_e3.py's parser).
Disclosed PARI instrument faults, all before any walk existed: (1) old_v1/ (lfuninit) returned 0.E-58; (2) old_check/ pieces 15
and 16 returned a real part 0.E-58 at 5000 + i/2. Cause of (2), and most likely of (1): the accumulator s = 0. is an inexact real
zero (absolute accuracy ~1e-38) that swallows values ~1e-1701. Fixed by s = 0 (piece 17). The grid pieces 1-14 start their sums
from a genuine L-value and are unaffected. Pre-seal values (PRED_E3.txt): n_PARI = 5; PARI vs lab at 5000 + i/2 agree to about 2e-18.

## Steps after the seal (each <= 10 minutes)
- E3-a: cert_wind_ec.py wind_high_e3 19 50 1/2 "4996,-1/2;5000,-1/2;5000,1/2;4996,1/2;4996,-1/2" 30 25 (in e3/, ECDBN_FORM=11a).
- E3-b: refusal walk cert_wind_ec.py refuse_e3 19 50 1/2 "49962/10,0;49963/10,0" 30 25 through the first PARI bracket
  (4996.2, 4996.3) (in e3/, log refuse_e3.log).
- E3-c: python score_e3.py.

## Predictions (score_e3.py, sealed)
- P0 (instrument check of the PARI method): |H_PARI(5000 + i/2) - H_lab| / |H_lab| <= 1e-15.
- P1: certified winding of H_{19/50} around [4996, 5000] x [-1/2, 1/2] = n_PARI, the number of sign changes on the 41-point grid
  (stated in PRED_E3.txt).
- P2: the winding enclosure is resolved (fractional part < 0.1, radius/2pi < 0.1).
- P3: the refusal walk stops with "cannot certify step" and writes no JSON.
- P4 (consistency of the PARI file): parity of n_PARI matches the signs of H at x = 4996 and 5000.
- n_PARI = 5 (PRED_E3.txt): brackets (4996.2, 4996.3), (4997.1, 4997.2), (4998.0, 4998.1), (4998.8, 4998.9), (4999.7, 4999.8);
  the box edges x = 4996 and 5000 are grid points with nonzero H, 0.2 or more from every bracket.
- FAILED: any of P0-P4 failing. A mismatch in P1 is investigated instrument-first (grid too coarse for a close pair, or walker),
  never re-scored.

## Seal fields
formula_ref: pred_e3v3_1.gp:1-8 ; ../cert/cert_core_ec.py:1-12
calibrated_on: 2ad8985b8d
depends_on: 2ad8985b8d, 4a8ce36e5e
null_not_symmetry: the refusal walk passes through a true zero of H_t; no relabel or symmetry makes it certifiable
target_form: winding integer = n_PARI exactly; P0 relative difference <= 1e-15
parameters: x-box [4996, 5000] (here) and [8996, 9000] (BAR-E4, winding 4 = blind 4); y = -1/2, 1/2
instruments: ../cert/cert_core_ec.py, ../cert/cert_wind_ec.py, score_e3.py, pred_e3v3_1.gp, pred_e3v3_17.gp
tolerances: grid step 1/10 in x (zero spacing about 0.84 at this height; a pair closer than 0.1 would be missed by the PARI grid and caught as a P1 mismatch)
ceiling: n/a (control)
toy_model: BAR-A16 of the weight-1 record (winding 5 = PARI 5 at x = 12500) and BAR-E4 here (winding 4 = blind 4 at x = 9000)
