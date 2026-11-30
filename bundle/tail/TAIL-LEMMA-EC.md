# TAIL-LEMMA-EC: the right tail of H_{19/50} for L(s, 11.2.a.a), with Lemma EM, Lemma A and the glued Lemma MA

Status: written 2026-11-29 by the ECDBN proof seat; v2 2026-11-29 by the lane lead, applying every fix of REFEREE-TAIL-1
(hostile, CORRECT with paperwork fixes) and REFEREE-TAIL-2-CROSS (cross-check against the blind twin, CORRECT); the change
list is section 13. NOT sealed, nothing published or sent. v1 is kept unchanged as TAIL-LEMMA-EC_v1_preref.md.
Naming: this file's mollifier lemma is called Lemma EM (Euler mollifier); in v1 it was "Lemma M", which clashed with the
blind twin's monotonicity lemma (REFEREE-TAIL-2 item 2(c)).
Labels: PROVED (full proof below), PROVED-CITED (proof below resting on an opened source, quoted), GAP (missing or not
checked; section 9). NUMERICAL means a rigorous Arb evaluation on the stated boxes only (not a sweep).
Scale: Polymath/Dobner z-scale, H_0(z) = xi((1+iz)/2) up to a positive constant; classical bound 1/2. In the x = z/2 scale
of Andrade-Chang-Miller every Lambda is 4 times smaller. Scope: a tail statement for one heat time; it proves neither RH
nor GRH nor BSD for this curve.

## 0. In plain words, and the results

Far out on the line the heat-flowed function is a bell-curve average of the completed L-function. The weight-1 template
won by letting the first term "1" of the Dirichlet series beat everything else, which only works from x of about 31,000
for this curve. Three upgrades make it work much earlier. Lemma EM multiplies the main sum by the inverse Euler factors at
2, 3, 5 (Polymath15's mollifier), so the large coefficient lambda_2 = -sqrt2 no longer fights the "1". Lemma A replaces
the crude convexity bound in the middle of the critical strip by an explicit smoothed approximate functional equation,
7.6-9.7 times tighter at the strip centre. Lemma MA glues the two by an exact identity: for the first N1 terms, the "1"-part of the dual sum of the functional
equation has the same integrand as the main Dirichlet series, so the mollified main sum is integrated in closed form up to
v_B instead of being cut at v_A. The cut-off loss does not vanish: it moves to the smaller pieces MID_M and TM' at v_B
(MID_M is 0.0197 of the main term at x = 5000).

| item | result |
|---|---|
| Theorem T | box criterion: MARGIN(box) > 0 implies H_{19/50} has no zero in the box (PROVED, sections 3-4) |
| tail start from proven constants (spot boxes; Table 3 constants, worst y-subbox) | MARGIN < 0 at the spot box x = 4000 (-0.0172) and > 0 at x = 4500 (+0.0854); no claim in between. BAR-E0 0.15-rule passes at X = 5,000 (all 16 y-subboxes at 5000, 5500, 6250, 7500, 10000: +0.1670, +0.2335, +0.3136, +0.4120, +0.5381; lower ends rounded down, spot_v2/spot_D2.json). NUMERICAL (spot), sweep = BAR-E1 |
| without gluing (D1 = Lemma EM + Lemma A, the lead's literal design) | 0.15 reached between the spot boxes 9000 (+0.1271) and 9500 (+0.1733) |
| Lemma EM only (convexity middle; fallback rung 1) | -0.0083 at 20000, +0.0914 at 22000, +0.1548 at 23500 (spot boxes) |
| plain port of the weight-1 lemma | -0.0045 at 30000, +0.0137 at 31000 (spot boxes) |
| Palojarvi-Zhao at mu = (1/2, 3/2) | HOLDS as stated (section 5); no direct Phragmen-Lindelof proof needed |
| Step 10 (all T >= 10^12) | 1 - P1 - P2 >= 0.99999999994 > 0.23354 >= P3 + ... + P7 (PROVED-CITED; step10_ec_out.json) |

Compute consequence (lead's cost model 2.05e-3 X_T^2 core-seconds): X_T = 5,000 gives about 14 core-hours for the walker,
against 46 at the planned 9,000. The sweep itself (BAR-E1) costs about 3 core-hours (lead's width probe, tail/sweep_probe.py).

## 1. Notation and constants

| symbol | value / definition |
|---|---|
| f | 11.2.a.a = eta(z)^2 eta(11z)^2, a_n in Z, a_1 = 1, a_11 = +1 |
| lambda_n, L(s) | a_n n^{-1/2}; L(s) = sum lambda_n n^{-s} (Re s > 1) |
| mu, q, gamma, xi | mu = 1/2; q = sqrt(11)/(2 pi) = 0.52785...; gamma(s) = q^s Gamma(s + 1/2); xi = gamma L |
| t, eps | t = 19/50, eps = 1/5 |
| box | T = x/2 in [T_lo, T_hi], y in [y_lo, y_hi], y-range [float(0.374), 0.49] (float(0.374) < 374/1000) |
| s0, S0, s_v, S_v | s0 = (1-y)/2 + iT, S0 = 1 - s0, s_v = s0 + v/2, S_v = 1 - s_v = S0 - v/2 |
| w(v), W | w(v) = W e^{-v^2/(4t)}, W = (4 pi t)^{-1/2} |
| v_A, v_B | v_A = y - 1 - 2 eps = y - 7/5, v_B = 1 + y + 2 eps = y + 7/5 |
| a0, c, a | a0 = 1/(4t) = 25/38; c = (1/T_lo^2 + pi/T_lo)/8; a = a0 - c |
| x1, x2 | x1 = (1-y)/2 + mu = 1 - y/2, x2 = (1+y)/2 + mu = 1 + y/2 |
| alpha, beta | alpha = -g'(S0)/2, beta = g'(s0)/2, g = log gamma, g' = log q + psi(. + 1/2) |
| rho | |gamma(s0)| / |gamma(S0)| |
| b_n, b'_n | b_n = Re alpha + (log n)/2, b'_n = Re beta - (log n)/2 |
| d_n, s'' | d_n = lambda_n e^{t (log n)^2 / 4}; s'' = S0 - t alpha |
| G4 integral | Gint(b; v1, v2) := W int_{v1}^{v2} e^{-a v^2 + b v} dv (exact erf form, section 4.4) |
| F(a, b) | W sqrt(pi/a) e^{b^2/(4a)} (full Gaussian mass) |

Table 3 (the constants behind every margin quoted): N = 20000 exact terms in E_A, E_B; N1 = 768; mollifier primes
P = {2, 3, 5}, "deformed" local factors (section 4.6); AFE weight width A = 3, split X = 1, T_min = 1500; c-set C =
{-1.5, -1.25, -1, -0.8, -0.65, -0.5, -0.4, -0.3, -0.25, -0.2, -0.15, -0.1, 0.1, 0.15, 0.2, 0.3, 0.4, 0.5, 0.65, 0.8, 1,
1.25, 1.5, 2, 2.5, 3, 3.5, 4, 5, 6, 8, 10, 12, 16}; sigma sub-ranges with endpoints -1/5, 0, 3/20, 3/10, 9/20, 3/5, 4/5,
1, 6/5; x1min = 1/50; n-blocks: singletons up to 768, then [n1, floor(n1 (1 + 1/256))]; n_A = min(2e6,
ceil(200 max(X, 1/X) q T_hi)); Rankin exponent sigma_B = 6/5 (rounded down); B(6/5) <= 5.26883 (upper end 5.2688233, rounded up).

## 2. Sources (each opened in this seat; one decisive quote, at most 15 words)

| # | source | what is used | decisive sentence (quoted) |
|---|---|---|---|
| S1 | DLMF 5.11, eqs. 5.11.1-5.11.2 and section 5.11(ii) (dlmf.nist.gov/5.11) | Stirling for log Gamma and psi with remainder: n = 1 terms, factors sec^2, sec^3 of (ph z)/2 | "the remainder terms are bounded in magnitude by sec^{2n}(ph z/2) for (5.11.1), and sec^{2n+1}(ph z/2) for (5.11.2)" (formulas rendered) |
| S2 | DLMF 5.6.6 (dlmf.nist.gov/5.6) | |Gamma(x + iy)| <= Gamma(x), x > 0 (Lemma A region II) | "|Γ(x+iy)| ≤ |Γ(x)|" |
| S3 | P. Deligne, La conjecture de Weil I, Publ. Math. IHES 43 (1974), Theoreme 8.2 (Numdam PDF) | |a_p| <= 2 p^{1/2} for p != 11 (k = 2, N = 11, primitive newform) | "les racines de l'equation ... sont de valeur absolue p^{(k-1)/2}" (OCR; polynomial T^2 - a_p T + eps(p) p^{k-1} elided) |
| S4 | N. Palojarvi, T. Zhao, arXiv:2508.03023 v2 (2026-08-08), section 1.2, Lemmas 3.1-3.3 | convexity bound in the strip (E_M above the Lemma A range and Step 10) | "Assume that μj∈ℂ with Re(μj)≥−1/2." (Lemma 3.2) |
| S5 | D.H.J. Polymath, arXiv:1904.12438 v2, section 8.5 (p. 51) | Euler mollifier idea and its phase-free bound | "To damp out this oscillation, we introduce an 'Euler mollifier'" |
| S6 | A. Pearce-Crump, arXiv:2609.39706 v2, Lemma 2.1 (degree-2 AFE with G(u) = e^{u^2}, proof in full) | the contour-shift mechanism of the smoothed AFE (our A1 is proved in full; IK Thm 5.3, not opened, is the textbook form) | "Let G(u)=e^{u^2}, which is even and holomorphic, equals 1 at u=0" |
| S8 | LMFDB knowl cmf.hecke_operator (lmfdb.org/knowledge/show/cmf.hecke_operator), opened 2026-11-29 by the lead | Hecke multiplicativity and recursion (Step 9): coefficient formula a_m(T_n f) = sum_{d mid (m,n)} chi(d) d^{k-1} a_{mn/d^2}(f) and, for a normalised eigenform, T_n f = a_n f | "If we normalize such an eigenform ... so that a_1=1, then ... T_n f = a_n f" |
| S7 | LMFDB newform 11.2.a.a (lmfdb.org) | identification: eta(z)^2 eta(11z)^2 spans S_2^new(Gamma_0(11)), dim 1; Atkin-Lehner sign -1 at 11; analytic rank 0 | "This newform subspace is the entire newspace S₂^new(Γ₀(11))." |

Divisor sums: not needed. The 11a lemma never uses |lambda_n| <= d(n) beyond the local bound e_p <= (1 - u)^{-2} of Step 9,
which is Deligne (S3) plus the Hecke recursion. Hecke multiplicativity (G2, CLOSED in v2): f = 11.2.a.a is a normalised
eigenform of every T_n on S_2(Gamma_0(11)) (S7: it spans the newspace, dimension 1), so by S8, a_m a_n = a_m(T_n f) =
sum_{d | (m,n)} chi(d) d a_{mn/d^2} with chi the trivial character mod 11 (chi(d) = 0 when 11 | d). Hence a_{mn} = a_m a_n for
(m, n) = 1; a_p a_{p^j} = a_{p^{j+1}} + p a_{p^{j-1}} for p != 11; a_{11^{j+1}} = a_11 a_{11^j}. Dividing by n^{1/2} gives the
lambda-recursions of Step 9.

## 3. Statements

**Theorem T (box criterion).** Let B = [T_lo, T_hi] x [y_lo, y_hi] with T_lo >= T_min = 1500 and 0 < y_lo <= y_hi < 1,
and let MARGIN(B) be the quantity of section 4.8 (built from Table 3 or any other admissible choice of the free
parameters N, N1, P, m, A, X, C, sub-ranges, blocks). Admissible means (REFEREE-TAIL-1 item 1): N1 <= N; every c in C
is non-zero and is used on a sigma sub-range only where x1(c) = sigma + 1/2 + c >= 1/50; the sigma sub-ranges tile
[-1/5, 6/5] with exact rational endpoints, so |sigma| <= 6/5; T_lo >= T_min; T_min/A^2 > pi/2 (Region II of A3, via G3);
the Lemma EM sum S < 1 strictly (the code requires a positive numerator); the n-blocks tile [1, n_A]; and the Lemma A
weights are built for a T-box containing B (asserted in code, fix 6(e)). If MARGIN(B) > 0 then H_{19/50}(2T + iy) != 0 for all
(T, y) in B. **PROVED** (sections 4.1-4.8).

**Corollary (the tail, conditional on the sweep).** If MARGIN > 0 on a contiguous family of boxes covering
[X_T/2, 10^12] x [float(0.374), float(0.49)], then H_{19/50}(x + iy) != 0 for all x >= X_T and 374/1000 <= y <= float(0.49) (the double nearest 0.49, which is
below 49/100 but above sqrt(6)/5 = 0.48990, the de Bruijn edge at t = 19/50) (Step 10
covers T >= 10^12; H(-conj z) = conj H(z) covers x <= -X_T). PROVED given the sweep (BAR-E1, sealed separately).

**Lemma A (explicit smoothed AFE).** Let A > 0, G(w) = exp(w^2/A^2 - i pi w/2), X > 0. For every s with
-1/5 <= Re s <= 6/5:
  (A1) L(s) = sum_n lambda_n n^{-s} V_s(n/X) + (gamma(1-s)/gamma(s)) sum_n lambda_n n^{s-1} V*_{1-s}(nX), with
       V_s(y) = (1/2 pi i) int_{(c0)} (gamma(s+w)/gamma(s)) G(w) y^{-w} dw/w and V* the same with G(-w);
  (A2) for real c != 0 with x1(c) := Re s + 1/2 + c >= 1/50:  |V_s(y)| <= [c < 0] + K_c(s) y^{-c};
  (A3) for s = sigma + iT, T >= T_min, |sigma| <= 6/5:  K_c(s) <= (qT)^c exp(E_I + c^2/A^2) J_c + K_c^II (explicit,
       section 4.5), and the same bound holds for V*_{1-s} with sigma replaced by 1 - sigma;
  (A4) hence |L(sigma + iT)| <= U(sigma, T) := sum_n |lambda_n| n^{-sigma} W_n + R(sigma, T) sum_n |lambda_n| n^{sigma-1} W*_n,
       W_n = min_c ([c<0] + K_c (n/X)^{-c}), W*_n likewise at 1 - sigma and nX, R = |gamma(1-s)/gamma(s)|.
**PROVED** (A1, A2), **PROVED-CITED** S1, S2 (A3), PROVED (A4).

**Lemma EM (Euler mollifier, phase-free).** Let d_1 = 1, d_2, ..., d_{N1} be complex numbers, m = (m_k) finitely supported
with m_1 = 1, c = (d 1_{n <= N1}) * m (Dirichlet convolution). If Re s'' >= sig and S := sum_{j >= 2} |c_j| j^{-sig} < 1,
then |sum_{n <= N1} d_n n^{-s''}| >= (1 - S) / sum_k |m_k| k^{-sig}. **PROVED** (no arithmetic input; any m is valid).

**Lemma MA (glued main term; an exact decomposition, not an analytic continuation).** With D(s'') = sum_{n <= N1} d_n n^{-s''}, d_n = lambda_n e^{t (log n)^2/4}:
  H_{19/50}(x + iy) / (C_0 gamma(S0)) = e^{t alpha^2} D(s'') + Theta,  |Theta| <= ERR := ERR_M + E_A + MID_A + MID_M + rho (MID_B + E_B),
with the explicit pieces of section 4.8 and C_0 = q^{1/2} > 0. **PROVED**.

## 4. Proof

### 4.1 Step 1 (identity). PROVED-CITED (lab: PHASE1 rows 1-2, Lean L4 f1625618de)
H_t(z) = int_R e^{t u^2} Phi(u) e^{izu} du with Phi(u) = 2 e^{2u} f(i e^{2u}/sqrt11) even (Lean L4: -11 tau^2 = e^{4u}) and
doubly exponentially decaying, and int Phi(u) e^{izu} du = C_0 xi((1+iz)/2), C_0 = q^{1/2} (Mellin transform, PHASE1 row 1;
numerically H_0 = Lambda_PARI(1 + iz/2)/2 = q^{1/2} xi to 1e-18, PARI's elliptic-curve Gamma_C(s) = 2 (2 pi)^{-s} Gamma(s)
giving Lambda_PARI(s + 1/2) = 2 q^{1/2} xi(s)). Then xi is entire, xi(s) = xi(1 - s), conj xi(s) = xi(conj s).
With e^{t u^2} = int w(v) e^{uv} dv and Fubini (int e^{t u^2} |Phi(u)| e^{|Im z| |u|} du < oo):
H_t(x + iy) = C_0 int_R w(v) xi(s_v) dv. The constant C_0 is dropped below.

### 4.2 Step 2 (three regions). PROVED
Re S_v = (1 + y - v)/2 >= 1 + eps for v <= v_A; Re s_v = (1 - y + v)/2 >= 1 + eps for v >= v_B (Lean LE1, LE2).
Region L = (-oo, v_A]: xi(s_v) = xi(S_v) = gamma(S_v) L(S_v). Region R = [v_B, oo): xi(s_v) = gamma(s_v) L(s_v).
Region M = (v_A, v_B): sigma_v := Re s_v runs over (-eps, 1 + eps), and Lemma A1 at s = s_v (1 - s_v = S_v) gives
xi(s_v) = gamma(s_v) sum_n lambda_n n^{-s_v} V_{s_v}(n/X) + gamma(S_v) sum_n lambda_n n^{-S_v} V*_{S_v}(nX).

### 4.3 Step 3 (gamma along horizontal lines). PROVED / PROVED-CITED S1
(a) |psi'(z)| <= sum_{k >= 0} |z + k|^{-2} <= 1/T^2 + pi/T for |Im z| = T > 0 (the summand is unimodal in k; sum <= max +
int_R du/(u^2 + T^2)). Taylor with integral remainder for g = log gamma along S0 - v/2 and s0 + v/2 (Im = -T, +T):
gamma(S_v) = gamma(S0) e^{alpha v + r_A(v)}, gamma(s_v) = gamma(s0) e^{beta v + r_B(v)}, |r_A|, |r_B| <= c v^2, with
c = (1/T^2 + pi/T)/8 (decreasing in T, evaluated at T_lo). Hence for every real v
  |gamma(S_v) n^{-S_v}| <= |gamma(S0)| n^{-(1+y)/2} e^{b_n v + c v^2},   |gamma(s_v) n^{-s_v}| <= |gamma(s0)| n^{-(1-y)/2} e^{b'_n v + c v^2},
and w(v) e^{c v^2} = W e^{-a v^2}.
(b) psi(z) = log z - 1/(2z) + R_psi, |R_psi| <= sec^3(ph z/2)/(12 |z|^2) (S1, n = 1). With psi(conj z) = conj psi(z):
Re alpha = -(log q + Re psi(x2 + iT))/2, Im alpha = Im psi(x2 + iT)/2, Re beta = (log q + Re psi(x1 + iT))/2.
(c) log|Gamma(x + iT)| = (x - 1/2) log|z| - T arg z - x + log(2 pi)/2 + theta sec^2(ph z/2)/(12|z|), |theta| <= 1 (S1), and
arg(x + iT) = pi/2 - atan(x/T). Hence, without the large T pi/2 terms,
log rho = -y log q + (1/4) log(|z1|^2/|z2|^2) - (y/2)(log|z1| + log|z2|) + T atan(-y T/(T^2 + x1 x2)) + y +- E,
z_j = x_j + iT, E = sum_j sec^2(ph z_j/2)/(12 |z_j|).

### 4.4 Step 4 (Gaussian facts). PROVED
(G1) int w(v) e^{alpha v} dv = e^{t alpha^2} (complex alpha). (G2) W int e^{-a v^2 + b v} dv = F(a, b).
(G3) W int_{-oo}^{u} e^{-a v^2 + b v} dv <= W e^{-a u^2 + b u}/(b - 2au) if b > 2au; W int_u^{oo} ... <= W e^{-a u^2 + bu}/(2au - b)
if 2au > b. (G4) Gint(b; v1, v2) = (F(a, b)/2) [erf(sqrt a (v2 - p)) - erf(sqrt a (v1 - p))], p = b/(2a); in code erf and
erfc are evaluated at the exact ends of the argument balls (they are monotone), with the erfc form on the tails.

### 4.5 Lemma A (smoothed AFE). PROVED / PROVED-CITED S1, S2

(A1) Identity. G is entire, G(0) = 1, |G(c + iu)| = exp((c^2 - u^2)/A^2 + pi u/2) and |G(-(c + iu))| = exp((c^2 - u^2)/A^2
- pi u/2). L has polynomial growth in every vertical strip: on -eps <= sigma <= 1 + eps by S4 (Lemma 3.3); for sigma >= 1 + eps
|L| <= B(1 + eps); for sigma <= -eps by xi(s) = xi(1 - s) and Stirling (S1). With |gamma(sigma + it)| ~ |t|^{sigma} e^{-pi|t|/2}, the
integrand xi(s + w) G(w) X^w / w decays like e^{-u^2/A^2} |u|^K on every vertical strip, so the shift of the line Re w = c0
(c0 = 5/2) to Re w = -c0 is legal and passes only the simple pole at w = 0 (xi entire), residue xi(s). Substituting
w -> -w in the left integral and using xi(s - w) = xi(1 - s + w):
  xi(s) = (1/2 pi i) int_{(c0)} xi(s + w) G(w) X^w dw/w + (1/2 pi i) int_{(c0)} xi(1 - s + w) G(-w) X^{-w} dw/w.
On Re w = c0 both Dirichlet series converge absolutely (Re(s + w), Re(1 - s + w) >= 2.3), so sum and integral commute;
dividing by gamma(s) gives (A1). G need not be even: the dual sum carries G(-w). (IK Thm 5.3 assumes G even; S6 has the
same proof with G(u) = e^{u^2}.) Numerical identity check C1 (section 8, ctl_afe_out.txt): X-independence spread 1.1e-10 to 2.05e-7 (the largest at
s = 0.3 + 2000i), and agreement with the convergent series at sigma = 3/2 to 8.06e-9 (T = 100) and 1.44e-7 (T = 2000);
the teeth run with G(w) in the dual sum fails by factors above 1e5.

(A2) Shift. The integrand of V_s has poles at w = 0 (residue G(0) = 1) and at the poles of Gamma(s + w + 1/2), i.e.
Re w = -(Re s + 1/2) - k. For x1(c) > 0 the line Re w = c separates them correctly, so V_s(y) = [c < 0] +
(1/2 pi i) int_{(c)} ..., and |V_s(y)| <= [c<0] + K_c(s) y^{-c} with K_c(s) := (1/2 pi) int_R |gamma(s + c + iu)/gamma(s)|
|G(c + iu)| du / |c + iu|. Same for V* with G(-w).

(A3) The weight constant. Let s = sigma + iT, x0 = sigma + 1/2 > 0, x1 = x0 + c >= 1/50, w = c + iu, zeta1 = x1 + i(T + u),
zeta0 = x0 + iT, |gamma(s + w)/gamma(s)| = q^c e^{D(u)}, D(u) = log|Gamma(zeta1)| - log|Gamma(zeta0)|.

Region I, |u| <= T/2 (so T + u >= T/2 > 0, Re zeta_j > 0, sec^2(ph zeta_j/2) < 2). By S1 (c) above,
D(u) = c log|zeta0| + (sigma + c) l(u) - u pi/2 + A(u) - c + Re R1(zeta1) - Re R1(zeta0), with l(u) = log|zeta1| - log|zeta0|,
A(u) = (T + u) atan(x1/(T + u)) - T atan(x0/T). The elementary inequalities used, each on its stated range:
 (E1) atan v <= v (v >= 0): (T + u) atan(x1/(T + u)) <= x1.
 (E2) atan v >= v - v^3/3 (v >= 0): T atan(x0/T) >= x0 - x0^3/(3T^2). With E1: A(u) - c <= x0^3/(3T^2).
 (E3) c log|zeta0| <= c log T + max(c, 0) x0^2/(2T^2)  (log|zeta0| in [log T, log T + x0^2/(2T^2)]; Lean LE8 for c <= 0).
 (E4) log(1 + v) <= v; log(1 + v) >= v - v^2 for v >= -1/2 (g(v) = log(1+v) - v + v^2 has g(0) = 0 and g' = v(1+2v)/(1+v)).
 (E5) l(u) in [u/T - u^2/T^2 - x0^2/(2T^2), u/T + 2 x1^2/T^2] (E4 with v = u/T, and x1^2/(2(T+u)^2) <= 2 x1^2/T^2), hence
      (sigma + c) l(u) <= (sigma + c) u/T + |sigma + c| u^2/T^2 + |sigma + c| max(2 x1^2, x0^2/2)/T^2.
 (E6) |R1(zeta1)| + |R1(zeta0)| <= 2/(12 (T/2)) + 2/(12 T) = 1/(2T).
So D(u) <= c log T - u pi/2 + (sigma + c) u/T + |sigma + c| u^2/T^2 + E_I with
  E_I := max(c, 0) x0^2/(2T^2) + |sigma + c| max(2 x1^2, x0^2/2)/T^2 + x0^3/(3T^2) + 1/(2T).
Multiplying by |G(c + iu)| the factors e^{-u pi/2} and e^{+u pi/2} cancel (this is why G carries -i pi w/2):
  |gamma(s + w)/gamma(s)| |G(w)| <= (qT)^c e^{E_I + c^2/A^2} exp(-(1/A^2 - |sigma + c|/T^2) u^2 + (sigma + c) u/T).
With eta_c = (|c| + 1.7)/T_min^2 >= |sigma + c|/T^2 and delta_c = (|c| + 1.7)/T_min >= |sigma + c|/T (|sigma| <= 6/5, T >= T_min),
  K_c^I <= (qT)^c e^{E_I + c^2/A^2} J_c,   J_c := (1/pi) int_0^oo e^{-(1/A^2 - eta_c) u^2 + delta_c u} / sqrt(c^2 + u^2) du,
J_c computed as an upper Riemann sum on interval cells of [0, 12A] plus the tail e^{-a* U^2 + delta U}/(U (2 a* U - delta)).
Region II, |u| > T/2. |Gamma(zeta1)| <= Gamma(x1) (S2; Gamma log-convex, so sup over a ball of x1 is at an end).
|Gamma(zeta0)| >= sqrt(2 pi) T^{sigma} e^{-pi T/2 - E0}, E0 = x0^3/(3T^2) + 1/(6T) + |sigma| x0^2/(2T^2) (S1 and E2), and
int_{|u| > T/2} |G(w)| du/|w| <= e^{c^2/A^2} (4/T) e^{-T^2/(4A^2) + pi T/4} / (T/A^2 - pi/2) (G3). Hence
  K_c^II <= (1/(2 pi)^{3/2}) q^c Gamma(x1) e^{c^2/A^2 + pi T/2 + E0} T^{-sigma} (4/T) e^{-T^2/(4A^2) + pi T/4}/(T/A^2 - pi/2),
below e^{-58000} for T >= 1500, A = 3 (the exponent is -T^2/36 + 3 pi T/4 + O(log T) = -58966 + O(70) at T = 1500).
Dual weight: for S = 1 - s = sigma' - iT, |Gamma(conj z)| = |Gamma(z)| turns |gamma(S + w)/gamma(S)| into the case above at
(sigma', T) with u -> -u, and |G(-w)| = |G(w)| with u -> -u; so K*_c(1 - s) obeys the same bound at sigma' = 1 - sigma.
Checks: direct quadrature of |V|, |V*| at 42 points and of |V* - 1| at 20 points never exceeds the bound (worst ratios
0.9995 and 0.66); J_c lies 0.4-0.6% above an independent mpmath quadrature (controls C2, E1, N3).

(A4) Dividing (A1) by gamma(s) and using (A2), (A3): |L(s)| <= U(sigma, T). R(sigma, T) = |gamma(1-s)/gamma(s)| by S1:
log R = (1 - 2 sigma) log q + (xa - 1/2) log|za| - (xb - 1/2) log|zb| + T atan((xa - xb) T/(T^2 + xa xb)) - (xa - xb) +- E,
xa = 3/2 - sigma, xb = 1/2 + sigma. Sums: singleton n up to 768, then blocks [n1, n2] with
sum_{block} |lambda_n| h(n) <= (sum_{block} |a_n|) sup_{n in block} n^{-1/2} h(n) (exact integer block sums, interval sup), up
to n_A; beyond n_A Rankin: sum_{n > n_A} |lambda_n| n^{-sigma - c} <= n_A^{-(sigma + c - 6/5)} B(6/5) for sigma + c >= 6/5.
Oracle check (control O, section 8): U >= |L| at 14 points (T = 2500, 4500; sigma = -0.2 ... 1.2), U is 7.6-9.7 times below
the PZ convexity bound at sigma = 0.313 and 0.5, and 1.44-1.46 times at the edges.

### 4.6 Lemma EM (mollifier). PROVED; idea PROVED-CITED S5
D(s'') M(s'') = sum_j c_j j^{-s''} for the Dirichlet polynomials D = sum_{n <= N1} d_n n^{-s}, M = sum_k m_k k^{-s}.
|D(s'')| |M(s'')| >= |c_1| - sum_{j >= 2} |c_j| j^{-Re s''} >= 1 - S > 0 (c_1 = 1; Lean LE6), so M(s'') != 0 and, with
|M(s'')| <= sum_k |m_k| k^{-sig}, |D(s'')| >= (1 - S)/sum_k |m_k| k^{-sig} (Lean LE7). Both sums decrease in sig, so the
bound is phase-free and holds on a box with sig = the lower end of Re s'' = (1 + y)/2 - t Re alpha.
Choice used (Table 3): m = prod_{p in {2,3,5}} (1 + m_p p^{-s} + m_{p^2} p^{-2s}) with the deformed (Polymath15-style)
factors m_p = -d_p, m_{p^2} = d_p^2 - d_{p^2}, which make c_p = c_{p^2} = 0; then sum_k |m_k| k^{-sig} = prod_p (1 + |m_p| p^{-sig}
+ |m_{p^2}| p^{-2 sig}). The plain inverse Euler factor (m_p = -lambda_p, m_{p^2} = 1) gives +0.148 instead of +0.167 at
x = 5000. Lemma EM needs no Hecke relation and no Deligne bound: a wrong mollifier only weakens the bound (null N2).

### 4.7 Lemma MA (the decomposition). PROVED
Split H_t/C_0 = int_L w xi + int_M w xi + int_R w xi and use Step 2 in each region (all n-sums converge absolutely and
uniformly, so sums and v-integrals commute). For n <= N1 join the region-L term and the "1"-part of the region-M dual term:
  lambda_n int_{v < v_B} w gamma(S_v) n^{-S_v} dv + lambda_n int_M w gamma(S_v) n^{-S_v} (V*_{S_v}(nX) - 1) dv.
By Step 3 and (G1), lambda_n int_{v < v_B} w gamma(S_v) n^{-S_v} dv = gamma(S0) lambda_n n^{-S0} [e^{t(alpha + l/2)^2}
- int_{v >= v_B} w e^{(alpha + l/2) v} dv + int_{v < v_B} w e^{(alpha + l/2) v} (e^{r_A} - 1) dv], l = log n, and
lambda_n n^{-S0} e^{t(alpha + l/2)^2} = e^{t alpha^2} d_n n^{-s''} (exponent identity, Lean LE3). With |e^{r} - 1| <= e^{c v^2} - 1:
  H_t/(C_0 gamma(S0)) = e^{t alpha^2} D(s'') + Theta,  |Theta| <= ERR_M + E_A + MID_A + MID_M + rho (MID_B + E_B), where
- ERR_M = sum_{n <= N1} |lambda_n| n^{-(1+y)/2} (TM'_n + TAY'_n), TM'_n = W int_{v >= v_B} e^{-a0 v^2 + b_n v} dv (G3 at v_B;
  2 a0 v_B > b_n), TAY'_n = F(a, b_n) - F(a0, b_n);
- E_A = sum_{n > N1} |lambda_n| n^{-(1+y)/2} W int_{v <= v_A} e^{-a v^2 + b_n v} dv: the template's Step 6 from n = N1 + 1
  (exact terms to N = 20000, then the "rest" tail with B(1 + eps) - sum_{n <= N} |lambda_n| n^{-(1+eps)} and its split branch);
- MID_A = sum_{n > N1} |lambda_n| n^{-(1+y)/2} int_M W e^{-a v^2 + b_n v} |V*_{S_v}(nX)| dv;
- MID_M = sum_{n <= N1} |lambda_n| n^{-(1+y)/2} int_M W e^{-a v^2 + b_n v} |V*_{S_v}(nX) - 1| dv;
- MID_B = sum_n |lambda_n| n^{-(1-y)/2} int_M W e^{-a v^2 + b'_n v} |V_{s_v}(n/X)| dv;
- E_B = the template's Step 7 sum (v >= v_B), multiplied by rho as there.
The weights are bounded on each sigma sub-range k (v in [2 sigma_k - 1 + y, 2 sigma_{k+1} - 1 + y]) and each n-block:
W_B = min_{c in C, sigma_k + 1/2 + c >= 1/50} sup [c<0] + K_c(sigma, T) (n/X)^{-c};  W_A the same at sigma' = 1 - sigma,
nX;  W_M = min_c sup (c < 0: K_c (nX)^{-c}; c > 0: 1 + K_c (nX)^{-c}) at sigma'. Then each v-integral is a G4 integral, e.g.
MID_B <= sum_k [sum_blocks (sum |a_n|) sup (n^{-1/2} n^{-(1-y)/2} Gint(b'_n; v_k, v_{k+1})) W_B + t_B^(k) Gint(Re beta; v_k, v_{k+1})],
with the Rankin tails t_B^(k) = min_{c > 0, sigma_k + c >= 6/5} K_c X^c n_A^{-(sigma_k + c - 6/5)} B(6/5) and t_A^(k) likewise
(the tail enters through |gamma(s_v)| <= |gamma(S0)| rho e^{Re beta v + c v^2}, resp. |gamma(S_v)| <= |gamma(S0)| e^{Re alpha v + c v^2}).
Variant D1 (the straight split: Lemma EM on v <= v_A, Lemma A on M with all n in MID_A, no MID_M) is the same with TM_n taken
at v_A; it pays the region-M mass of the first N1 terms twice (once as TM_n, once in MID_A), which is why D1 starts later.

### 4.8 Assembly (Theorem T). PROVED
MARGIN := e^{t Re(alpha^2)}_lower x LB_M - ERR, with LB_M the Lemma EM bound at sig = lower end of (1 + y)/2 - t Re alpha.
Then |H_t(x + iy)|/(C_0 |gamma(S0)|) >= e^{t Re alpha^2} |D(s'')| - |Theta| >= MARGIN; MARGIN > 0 gives H_t != 0.
Reported margins are MARGIN / (e^{t Re alpha^2} LB_M) ("normalised by the main-term lower bound", BAR-E0 wording).

### 4.9 Step 9: B(sigma) = sum |lambda_n| n^{-sigma}. PROVED-CITED S3 (and STANDARD Hecke theory, G2)
|lambda_n| is multiplicative; for p != 11, lambda(p^{j+1}) = lambda_p lambda(p^j) - lambda(p^{j-1}) and |lambda_p| <= 2 (S3),
so lambda(p^j) = sin((j+1) theta)/sin theta and |lambda(p^j)| <= j + 1 (Lean LE5); lambda(11^j) = 11^{-j/2} (a_11 = 1, S7).
With u = p^{-sigma}: e_11 = 1/(1 - u/sqrt11); p <= 2e6, p != 11: exact |lambda(p^j)| for j <= J (J = 40 for p < 1000, else 2,
from exact a_p) plus sum_{j > J} (j + 1) u^j = u^{J+1} ((J+2) - (J+1) u)/(1 - u)^2; p > 2e6: e_p <= (1 - u)^{-2} and
sum_{p > P} -log(1 - p^{-sigma}) <= (P - 1)^{1-sigma} / (2 (sigma - 1)(1 - P^{-sigma})). Arguments rounded down (B decreasing).
B(6/5) <= 5.26883 (upper end 5.2688233; the lead's probe gave the same).

### 4.10 Step 10 (all T >= T1 = 10^12). PROVED-CITED S1, S4
The weight-1 template's P1..P7 (TAIL-LEMMA.md Step 10) with q = sqrt11/(2 pi), mu = 1/2 and the 11a B. The mu-dependent facts,
re-derived: |A - Lam| <= 0.51/T^2 and |B - Lam| <= 0.33/T^2, both <= delta = 1/T^2 (Re psi(x + iT) - log T lies in
[-x/2 - 0.236, x^2/2 + 0.236]/T^2, x2 <= 1.245, x1 <= 0.813; mpmath at T = 1e12: 0.12/T^2 and 0.005/T^2);
|Im alpha| <= pi/4 + 1/(4T) + 0.12/T^2 <= 0.79; rho <= e^{-2 y Lam + 1/T} (since (1-y)/2 log|z1| - (1+y)/2 log|z2| <= -y log T);
|Q(2 + s)| = q^2 |s + 5/2| |s + 7/2| <= (qT)^2 (1 + 25/T^2) for sigma <= 6/5. Output (step10_ec.py): Lam(T1) = 13.4960458,
K0 <= 1.267642, P1 <= 2.151e-26, P2 <= 5.276e-11, P3 <= 0.2335, P4 <= 1.333e-24, P5 <= 6.629e-5, P6 <= 7.113e-25,
P7 <= 9.507e-7; 1 - P1 - P2 >= 0.99999999994 > 0.23354 >= P3 + ... + P7; vertices <= 1.3501, 1.3501, 2.4869, 5.1869 <
Lam(T1) - delta >= 13.49604; arguments of B >= 3.2512, 2.8192 > 1 (all printed outward, step10_ec_out.json). Every factor decreases in T for T >= T1 (template argument, unchanged).

## 5. Palojarvi-Zhao at the half-integral shift: verdict HOLDS

In the Gamma_R normalisation, gamma_PZ(s) = 11^{(s - 1/2)/2} pi^{-s} Gamma((s + 1/2)/2) Gamma((s + 3/2)/2) = sqrt(2 pi) 11^{-1/4} gamma(s)
(Legendre duplication), so mu = (1/2, 3/2), r = 2, N = 11, omega = 1, P = 1 (entire), and Q(s) = 11 (s + 1/2)(s + 3/2)/(2 pi)^2,
exactly the Q that probe/tail_gen.py uses. PZ v2 section 1.2 asks only Re(mu_j) >= -theta with theta < 1/2 (no integrality),
|alpha_j(p)| <= p^theta (theta = 0 here: |alpha_p| = 1 by S3, alpha_1(11) = 11^{-1/2}, alpha_2(11) = 0) and the permutation
condition |alpha_j alpha'_j| <= 1 (alpha_p beta_p = 1; at 11 the products are 1/11 or 0). Lemma 3.2 is stated for complex mu_j
with Re mu_j >= -1/2 (quote S4), and the proof of Lemma 3.3 applies Lemma 3.2 factor by factor with no integrality
assumption. So Lemma 3.3 gives |L(s)| <= B(1 + eps) |Q(2 + s)|^{(1 + eps - sigma)/2} on -eps <= sigma <= 1 + eps, eps = 1/5, as the
template uses. Sanity (not proof, ctl_pz.py): Lemma 3.2 at mu = 1/2 and 3/2 and the composite edge bound hold on t in [0, 10^4]
with max log(ratio) = -1.9e-8, -3.5e-8, -5.4e-8 (all at t = 10^4), matching my asymptotic margin 0.478/(t/2)^2 = 1.9e-8 at
mu = 1/2. A direct Phragmen-Lindelof proof is therefore not needed (sketch kept for the record: Rademacher's theorem, S4 Lemma
3.1, with |chi(-eps + it)| <= q^{1+2eps} |s + 3/2 + 2eps|^{1+2eps} e^{1/(3|t|)}, which ctl_pz-type checks also confirm).

## 6. Tail start X_T from the proven constants

All values are rigorous Arb lower bounds of MARGIN/(main) on the stated boxes (T-box [x/2, x/2 (1 + 1/4096)], the worst of
16 y-subboxes of [float(0.374), float(0.49)], which is always the lowest one), printed rounded DOWN. They are spot boxes, not a
sweep. v2: every cell is re-run and saved (tail/spot_v2/: spot_D2, spot_D1, spot_M, spot_port, .json and _out.txt).

| x | D2 (Table 3) | D1 (N1 = 60, deformed P = {2,3}) | Lemma EM only, convexity | plain port |
|---|---|---|---|---|
| 4000 | -0.0172 | | | |
| 4500 | +0.0854 | | | |
| 5000 | +0.1670 | -0.5926 | | |
| 5500 | +0.2335 | | | |
| 6250 | +0.3136 | | | |
| 7500 | +0.4120 | | | |
| 9000 | +0.4955 | +0.1271 | | -1.1296 |
| 9500 | | +0.1733 | | |
| 10000 | +0.5381 | +0.2147 | | |
| 20000 | | | -0.0083 | |
| 22000 | | | +0.0914 | |
| 23500 | | | +0.1548 | |
| 25000 | | | +0.2105 | -0.1152 |
| 30000 | | | +0.3550 | -0.0045 |
| 31000 | | | | +0.0137 |

Honest reading: with Lemmas EM and A glued (D2) the proven constants give a positive margin at the spot box 4500 and later
spot boxes (negative at 4000), and margin >= 0.15
(the BAR-E0 rule) at every BAR-E0 sample point for X = 5,000. That is below the lead's estimate (6,500-9,000) and below the
BAR-E0 menu {7000, 8000, 9000, 10000}; the menu should be re-drawn (for example {5000, 6000, 7000}) before BAR-E0 is sealed.
Without gluing (D1) the 0.15 rule is met between the spot boxes 9000 and 9500; Lemma EM alone lands on the fallback ladder's
20,000 (negative at 20000, +0.1548 at 23500). Margins increase monotonically in x at every sampled point.
The largest error at x = 5000 is now the B side: rho (MID_B + E_B) <= 0.6351 of the main term (section 11).

## 7. Code (<LAB>/tail/), rigour notes

| formula | code |
|---|---|
| Step 3 (psi, rho, R) | tail_ec.zinfo, psi_re_im, log_rho, log_gamma_ratio_R |
| G2-G4 | Fm, ltan, rtan, gint (erf/erfc at exact ball ends) |
| Lemma EM | class Mollifier (kinds plain, deformed, wrong2) |
| Lemma A (A2-A4) | J_upper, class AFE (K, Ktable, weight), U_pointwise |
| Lemma MA / D1 pieces | box_margin, _EA_rest (Step 6), _EB (Step 7), _EM_conv (PZ), mid_weights, _mid_afe |
| Step 9 | B_upper, partial |
| Step 10 | step10_ec.py |
v2 code fixes: box_margin asserts that the Lemma A weights were built for a T-box containing its own box (fix 6(e));
spot_ec.py and step10_ec.py print lower ends rounded down and upper ends rounded up, and write JSON for lab.py numcheck (fix 6(a)).
Arb (python-flint 0.9.0, 128 bits) throughout; numpy only for exact integer prefix sums of |a_n| and the float choice of c.
Coefficients: probe/an_11a_eta.npy (content sha256 95c49f10..., checked at import; eta expansion AGREES with PARI ellan to 2e6).
Found and fixed while writing this section: the sigma sub-range endpoints were Python floats, and float(1.2) =
1.19999999999999995559 < 6/5 left a 9e-17 sliver of region M uncovered next to v_B; endpoints are now exact rationals. The
same float pattern (hi_s = 1 + eps_f) is in the weight-1 tail_cert.py and in probe/tail_gen.py (GAP G6).

## 8. Controls (all instrument checks; none is part of the certificate)

| id | file | test | result |
|---|---|---|---|
| P | ctl_port.py | template configuration reproduces the lead's port (design_scan) at x = 9000, 12500 | AGREE (-1.1740 vs -1.174; -0.7443 vs -0.744) |
| C1 | ctl_afe.py | AFE identity with dual weight G(-w): series at sigma = 3/2; X-independence at sigma = 0.3, -0.2 | 8e-9, 1.4e-7; spread 1e-10 to 2e-7: PASS |
| C1-teeth | ctl_afe.py --wrongdual | same with G(w) in the dual sum | errors 5e6, 1.5e5, spreads 2.4-4.8: FAILS as required |
| C2 | ctl_afe.py | |V|, |V*| by quadrature vs the A3 bound, T in {2000, 4500}, 3 sigma, 7 y/qT | worst ratio 0.9995: PASS (first run on a float64 grid showed a spurious excess at y/qT = 100; the mpmath grid gives 7.649e-23 = erfc estimate) |
| E1 | ctl_extra.py | |V* - 1| (D2 weight) vs bound, T = 2250, 4 sigma, 5 n | worst ratio 0.66: PASS |
| E2 | ctl_extra.py | gint vs quadrature, 40 random inputs | never below: PASS |
| N3 | ctl_nulls.py | J_c vs independent quadrature, 6 c | +0.36% to +0.64%: PASS |
| O | ctl_oracle.py | U(sigma, T) >= |L| (eta evaluator), T = 2500, 4500, 7 sigma | 14/14 PASS; U/|L| = 2.1-247 |
| TR | ctl_truth.py | lemma lower bound <= certified |H_t| (eta evaluator), x = 4500, 6000, 9000, y = 0.374, 0.49; two-sided: | |true| - e^{tRe a^2}|D| | <= ERR | 6/6 PASS both sides (e.g. x = 6000, y = 0.374: |95.81 - 100.5| = 4.71 <= 53.4; log lower bound -4703.55 <= certified -4702.17) |
| N1 (SANITY null, not a strict catch) | ctl_nulls.py | box [x_a/2, x_b/2] x [0, 0.01] around a certified sign change of H_t (x in [5000.50, 5000.75]) | margin -311.8: not certified. REFEREE-TAIL-1: on y in [0, 0.01] the lemma fails everywhere (rel -8.338 on the zero box, -8.334 and -6.307 on zero-free boxes; rho E_B alone is 6.8 x main), so this null cannot catch an inflated main term (#101). With no off-line zero known no strict catch exists; the substitute is the blind re-implementation of box_margin (#31, ec-dbn-boxblind) |
| N2 | ctl_nulls.py | mollifier with lambda_2 := +sqrt2 | bound collapses (numerator <= 0) at x = 5000, 10000: PASS |
| PZ | ctl_pz.py | Lemma 3.2 at mu = 1/2, 3/2 and the edge bound, t <= 1e4 | max log-ratio -1.9e-8: PASS |
| S10 | step10_ec.py | Step 10 at T1 = 1e12 | 0.99999999994 > 0.23354: PASS (outward-rounded prints, step10_ec_out.json) |

## 9. GAP list

- G1 (certification, not proof). Theorem T is a box criterion. "MARGIN > 0 for every x >= X_T" is established only on the spot
  boxes of section 6; the contiguous sweep over [X_T/2, 10^12] x 16 y-subboxes is BAR-E1 (sealed separately, X_T = 5000).
- G2 CLOSED (v2). Hecke multiplicativity and the recursions for 11.2.a.a: opened source S8 (LMFDB knowl cmf.hecke_operator),
  derivation in section 2. Used only in Step 9 (B(sigma)), not in Lemmas EM, A, MA themselves.
- G3 CLOSED (v2). Lean batch LE1-LE9 (lean/TailECArith.lean, sha256 f582491c...) PASSED: lab.py lean id bada2bfa3b, 9 theorems,
  standard axioms only (run by the coordinator; statements matched to the text by REFEREE-TAIL-1 item 7). LE9 only checks that
  the Table-3 sub-range endpoints increase (two of its conjuncts are tautologies); LE7 has one unused-variable lint.
- G4 (instrument assumption). Arb's elementary functions (exp, log, sqrt, atan, cos, erf, erfc, gamma at exact points) are
  trusted as rigorous; arb evaluates wide balls loosely (erf on [1, 2] returned +/-1.18), so monotone functions are evaluated
  at exact endpoints in tail_ec.py.
- G5 (control substitution). The Lemma A oracle used the eta evaluator, not PARI lfun (PARI was not reachable from the proof
  seat). The PARI oracle is BAR-E1 P4 (lead).
- G6 (template sliver). The weight-1 tail_cert.py E_M grid ends at float(1.2) < 6/5: a 9e-17-wide piece next to v_B is not
  covered by the written E_M bound. Numerically irrelevant (about 1e-17 of the main term against margins >= 0.78), but the A45
  record should add one line (cover the sliver, or use exact endpoints). Fixed in tail_ec.py; probe/tail_gen.py has the same
  pattern and is not used for any margin here.
- G7 (scope). Lemma A as implemented needs T >= T_min = 1500 (x >= 3000); below that J_c must be rebuilt for the new T_min.

## 10. Lean list (finite arithmetic Lean 4 + Mathlib can check; lab:lean-check via lab.py lean)

Written by the proof seat (lean/TailECArith.lean, PASS bada2bfa3b, G3): LE1-LE2 split identities (1+y)/2 - v_A/2 = 1 + eps,
(1-y)/2 + v_B/2 = 1 + eps; LE3 completion identity t(alpha + l/2)^2 - S0 l = t alpha^2 + t l^2/4 - (S0 - t alpha) l (ring
over C); LE4 (A - l/2)^2 <= A^2 - A l/2 for 0 <= l <= 2A (Step 10); LE5 |sin((n+1) theta)| <= (n+1)|sin theta| (Step 9 local
bound, the lead's L6); LE6 ||1 + sum w_j|| >= 1 - sum ||w_j|| (Lemma EM); LE7 the division step of Lemma EM; LE8 c log|zeta0| <=
c log T for c <= 0 (E3); LE9 the sigma sub-ranges tile [-1/5, 6/5].
Next candidates (all finite statements on reals or rationals):
- LE10 (E4) log(1 + v) >= v - v^2 on [-1/2, oo) (monotone g, derivative argument).
- LE11 (E1, E2) v - v^3/3 <= atan v <= v for v >= 0.
- LE12 Region II exponent: -T^2/(4A^2) + 3 pi T/4 + 6 log T + 100 < -58000 for T >= 1500, A = 3 (Real.pi_lt_315).
- LE13 Step 9 tail identity sum_{j > J} (j + 1) u^j = u^{J+1} ((J+2) - (J+1) u)/(1 - u)^2 for |u| < 1.
- LE14 Step 10 vertices < Lam(T1) - delta from a rational lower bound on log(q 10^12) (exp bounds).
- LE15 exact tiling of [1, n_A] by the n-blocks and of [X_T/2, 10^12] by the sweep boxes (generated per run, norm_num/decide).
- LE16 the c-validity list: sigma_k + 1/2 + c >= 1/50 for every (k, c) a run uses (generated, norm_num).
- LE17 the Lemma EM product formula sum_k |m_k| k^{-sig} = prod_p (1 + |m_p| p^{-sig} + |m_{p^2}| p^{-2 sig}) for distinct primes
  (finite algebra), and the convolution identity D M = sum c_j j^{-s} for finitely supported coefficients.
Not Lean: Stirling remainders, the contour shift (A1), Gaussian integrals, the interval code.

## 11. Better pass ("now make it better")

**What a hostile referee attacks first:** Step A3, the uniform-in-u bound on the AFE weights. It is the only genuinely new
analytic estimate, every middle-strip term (MID_A, MID_M, MID_B) rests on it, the weight G is not even (so IK Theorem 5.3 does
not apply as stated), and none of the A45 controls ever saw it. A sign slip in the e^{-+ pi u/2} cancellation, or a J_c
computed for the wrong (sigma, T) range, would overstate every margin silently.

**Tightened, and what changed:**
1. The identity is proved directly with G(-w) in the dual sum (4.5 A1) and checked with teeth: correct dual weight agrees to
   2.05e-7 or better (1.1e-10 at T = 100), the wrong one fails by 1e5 or more (C1, C1-teeth).
2. Every elementary inequality of A3 is isolated (E1-E6) with its range; LE8 is in Lean, LE10-LE12 are queued.
3. The weight bounds are tested against direct quadrature for all three weight types used (|V|, |V*|, |V* - 1|: C2, E1), and
   J_c against an independent quadrature (N3). The first C2 run showed an apparent violation at y/qT = 100; it was the control's
   float64 grid (node errors 1e-16 against a 20-digit cancellation), not the bound: the mpmath grid gives 7.649e-23, equal to the
   erfc estimate, below the bound 1.2e-21. The control now uses an mpmath grid.
4. Code guards added: AFE.K refuses |sigma| > 6/5 (the J_c range), T < T_min and x1 < 1/50.
5. Writing section 7 exposed the float-endpoint sliver next to v_B; endpoints are now exact rationals (margins unchanged to the
   printed digits), and the same sliver is flagged in the weight-1 template (G6).
6. The truth control was made two-sided: the lemma's error budget must contain the actual deviation of |H| from the main term.
   It does, by factors of 4-15. The first version of that control had a factor-2 normalisation slip (PARI's Gamma_C carries a 2);
   the two-sided check is what caught it.

**Next lever (UNTESTED, not built):** the B side (rho (MID_B + E_B), 0.63 of the main term at x = 5000) is the largest error now.
Polymath15's joint trick (|E(s)| = |E(conj s)| for a real mollifier, applied to both sums, then their Lemma 8.5) should cut it
roughly in half and could move X_T toward 4,000. Not needed for the planned run.

## 12. Files (<LAB>/tail/), sha256 at writing (re-hash after any edit)

See tail/SHA256.txt (written with this file). Code: tail_ec.py (library), spot_ec.py (spot margins), step10_ec.py; controls:
ctl_port.py, ctl_afe.py, ctl_extra.py, ctl_nulls.py, ctl_oracle.py, ctl_truth.py, ctl_pz.py; outputs *_out.txt (the two
*_run1_* files are the failed first runs of controls, kept); Lean: lean/TailECArith.lean.

## 13. v2 change list (lane lead, 2026-11-29; REFEREE-TAIL-1 and REFEREE-TAIL-2-CROSS)

| fix | what changed |
|---|---|
| R1-1 | Theorem T now lists its admissibility conditions (c != 0, x1 >= 1/50, abs(sigma) <= 6/5, T_min/A^2 > pi/2, S < 1, T-box of the weights) |
| R1-3 | AFE identity agreement quoted as measured: up to 2.05e-7 (s = 0.3 + 2000i), 1.44e-7 at T = 2000 against the series |
| R1-4 | Lemma MA called an exact decomposition; the "losses disappear" sentence corrected (they move to MID_M and TM' at v_B) |
| R1-6(a) | every printed lower bound rounded down and upper bound rounded up (sections 0, 1, 4.9, 4.10, 6, 8); prints regenerated by code (step10_ec_out.json, spot_v2/*.json) and checked with lab.py numcheck |
| R1-6(b) | the six unsourced section-6 cells re-run and saved (tail/spot_v2/); D1 at 5000 is now the column's own configuration (-0.5926), D2 at 9000 is Table 3 (+0.4955) |
| R1-6(c) | "proven tail start" -> "tail start from proven constants (spot boxes)"; no interpolated start is claimed |
| R1-6(d) | Corollary upper limit float(0.49) |
| R1-6(e) | T-box stored with the Lemma A weights and asserted in box_margin |
| R1-7 | G3 closed with the Lean PASS bada2bfa3b |
| R1-8 | G2 closed: S8 (LMFDB knowl cmf.hecke_operator) opened and quoted, derivation in section 2 |
| R1 controls | N1 relabelled a sanity null (not a strict catch) |
| R2-2(c) | Lemma M renamed Lemma EM (clash with the twin's monotonicity lemma) |
| R2-2 | scope and phase difference against the twin: this lemma is a box criterion with absolute-value kernels (loses about e^{t (Im alpha)^2} = 1.264 per term); the twin keeps the Gaussian phase and proves monotonicity. Neither is used to repair the other here |
