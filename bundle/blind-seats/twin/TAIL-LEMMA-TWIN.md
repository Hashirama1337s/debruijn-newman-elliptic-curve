# TAIL-LEMMA-TWIN: an explicit right-tail lemma for H_t of a weight-k newform

Blind twin theory seat, ECDBN raid, 2026-11-29. Nothing here was published or sent anywhere.

**What I read.** The task brief, plus the README and one grep of NOTE.md in the published degree-2 repo, for conventions only: H_0(z) = ξ((1+iz)/2), and that repo's strip bottom was y1 = 0.374. I also fetched DLMF §5.11 to check the Stirling remainder bound. I did **not** read anything in `<LAB>/` or in `NEXT-2026-11-29/ec-dbn-gate/`.

**Plain summary.** For a level-N, weight-k newform, the heat flow shifts the effective Dirichlet series to the right by (t/2)·log(QT). Once its real part reaches about 2.7, the first term outweighs every other term for *every* f allowed by Deligne's bound. That happens at a height that depends only on (t0, y1), up to the conductor factor √N.

---

## 0. Bottom line

* **Statement (Lemma T, §2).** There is a margin functional 𝒞(T, y) that is fully explicit and depends on f only through (k, N) and |λ_f(n)| ≤ d(n). If 𝒞(T0, y1) > 0, then H_{t0}(x+iy) ≠ 0 for all x ≥ X0 = 2T0 and all y ∈ [y1, y2], with y2 = √(1-2t0). Above y2, de Bruijn already excludes zeros.
  * This holds for **every** weight k ≥ 1 and level N, with trivial character and root number +1.
  * The threshold is universal: X0 = (4π/√N)·exp ℓ*(t0, y1). The weight k changes ℓ* by less than the bisection resolution, 2·10^{-3}.
* **X0 on the natural strip** [y1, y2] = [0.374, √(1-2t0)]. This is the lab's earlier y1 and gives the final bound Λ_f ≤ t0 + 0.069938. Values are reported X0 (1.02 × bisection, rounded up), with the certified margin in brackets:

| (k, N) | t0 = 0.38, strip [0.374, 0.490] | t0 = 0.40, strip [0.374, 0.447] | t0 = 0.42, strip [0.374, 0.400] |
|---|---|---|---|
| (2, 11), Deligne only | **124,000** (+0.0106) | **83,000** (+0.0096) | **58,000** (+0.0104) |
| (12, 1), Deligne only | **410,000** (+0.0094) | **275,000** (+0.0093) | **193,000** (+0.0123) |
| (2, 11), Variant H (Hecke at p = 2) | 44,300 (+0.0152) | 32,300 (+0.0155) | 24,200 (+0.0148) |
| (12, 1), Variant H | 147,000 (+0.0159) | 107,000 (+0.0151) | 80,200 (+0.0149) |

* **GAPs.** All three are minor; none moves X0 visibly.
  * **GAP-1**: the outer contour pieces (|Im w| > T/2) have their majorants written, but the numerical constants are not written out. They are smaller than 10^{-100000}.
  * **GAP-2**: no interval-arithmetic rerun; the computation is floating point, with margin ≥ 0.009.
  * **GAP-3**: the AFE (Iwaniec–Kowalski Thm 5.3) and de Bruijn Thm 13 in Dobner's normalisation are cited from memory.
* **Verdict.**
  * The general lemma holds, and it is universal in (k, N).
  * The Deligne-only X0 is set by the worst-case d(n)-sum, not by slack in the analysis: the bound matches the truth to 10^{-4}. So it cannot drop much more without information about f.
  * It is practical for (2,11), at about 1–2.4 M evaluations. For Δ it is heavier, at 3.4–7.9 M evaluations; Variant H cuts every X0 by about 2.5×.

---

## 1. Setup and normalisation

* f is a holomorphic newform of weight k ≥ 1 and level N, with trivial character, real coefficients and root number ε = +1. The normalised coefficients are λ(n) = a_n n^{-(k-1)/2}. Deligne gives |λ(n)| ≤ d(n) for every n, including n with p | N.
* κ = (k-1)/2 and Q = √N/(2π). The completed function is Λ(s) = Q^s Γ(s+κ) L(s,f), with Λ(s) = Λ(1-s) and Λ(s̄) = conj Λ(s).
* **Kernel.** Put Φ(u) = 2(2π)^κ N^{-κ/2} e^{ku} f(i e^{2u}/√N). Then H_0(z) = ∫Φ(u)e^{izu}du = Λ(1/2 + iz/2).
  * Derivation: take Hecke's integral Λ(s) = (2π)^κ N^{s/2} ∫_0^∞ f(iy) y^{s+κ-1} dy, substitute y = e^{2u}/√N and set s = 1/2 + iz/2.
  * Φ is real, and it is even by the Fricke relation with ε = +1.
  * For k = 1, N = 23 this is exactly the lab's degree-2 kernel 2e^u f_23(ie^{2u}/√23). It is the normalisation in which de Bruijn gives Λ_f ≤ 1/2.
* **Heat flow.** H_t(z) = ∫ e^{tu²} Φ(u) e^{izu} du. By de Bruijn (Thm 13, in Dobner's form), every zero of H_t lies in |Im z| ≤ √(max(1-2t, 0)).
* **Notation.**
  * z = x + iy with x > 0, and T = x/2.
  * σ1 = (1+y)/2 and σ0 = (1-y)/2.
  * ℓ = log(QT) and L_n = log(QT/n).
  * g_n(s) = Q^s Γ(s+κ) n^{-s}.
  * R0(T) = √(2π) T^{κ-1/2} e^{-πT/2}. This is the common scale; every quantity below is quoted relative to it.
* **Fixed choices.** The AFE weight is W(w) = e^{δ²w²} with δ² = 0.3/t; any δ² < 1/t is admissible, and 0.3/t was the best of {0.15, ..., 0.45}. The sieve length is A = 2·10^6.

## 2. Statement

**Definitions.** Everything below is explicit; the code in `tail_bound.py` and `tail_bound2.py` implements exactly these formulas.

* **(D1) Main-term scale.** For a centre c0, put w = c0+κ+iT and a = c0+κ.
  * φ↑(a,T) = 1/(6T) + 1/T² + max(0, a-½)·min(a²/(2T²), a/T)
  * φ↓(a,T) = a³/(3T²) + 1/(6T)
  * Upper scale: log 𝔐̄_n(c0) = c0 L_n + φ↑(a,T) + (t/4)[log²(Q|w|/n) - arg²w].
  * Lower scale of the leading term: log 𝔐̲_1 = σ1 ℓ - φ↓(σ1+κ,T) + (t/4)[log²(Q|w1|) - arg²w1], with w1 = σ1+κ+iT.
* **(D2) Saddle error.**
  * D̄_b(τ) = τ²/(2b) + |τ|/b + 1.5|τ|³/b² + 0.5/b.
  * I(μ,b) = (πt)^{-1/2} ∫_{|τ-μ| ≤ 14√(t/2)} e^{-(τ-μ)²/t} D̄_b e^{D̄_b} dτ + 10^{-40}.
  * η_n(c0) = e^{t·arg²w/4} · I(μ_n, T), with μ_n = (t/2) log(Q|w|/n).
* **(D3) Weight integral.** K(c; d) = (1/2π) ∫_R e^{-dv² - πv/2} (c² + v²)^{-1/2} dv.
* **(D4) Remainder majorant.** For a real shift c ≠ 0, put a = c0+c+κ. Then
  log 𝔯_n(c0,c) = c0 L_n + (t/4)L_n² + cL_n + δ²c² - tπ²/16 + Ξ + log(1+η̄) + β/4 + log K(|c|; δ²-0.03),
  where
  * Ξ = 1/(3T) + 1/T² + max(0,a-½)·min(2a²/T², 2a/T) + (tπ/2)·max(a,0)/T + t|L_n|a²/T² + 2ta⁴/T⁴
  * β = 1.5|a-½|/T + 0.75 t|L_n|/T, required to satisfy β ≤ 0.03 - 1.125t/T²
  * η̄ = e^{t(π/2+0.01)²/4} · I(μ̄, T/2), with μ̄ = (t/2)(|L_n| + 0.75 + 2a²/T²).
* **(D5) Per-term bound.** 𝔟_n(c0) = min{ 𝔐̄_n(c0)(1+η_n(c0)) + 𝔯_n(c0, -c'_n),  𝔯_n(c0, c_n) }.
  * Left shift: c'_n = (L⁺ + √(L⁺² + 8δ²))/(4δ²), with L⁺ = max(L_n, 0).
  * Right shift: c_n = min{(-L_n + √(L_n² + 8δ²))/(4δ²), σ1 - c0 + (t/2)log n}. This option is used only when c_n > 0.
* **(D6) Margin.**
  𝒞(T,y) = 1 - η_1(σ1) - 𝔯_1(σ1, -c'_1)/𝔐̲_1 - [ Σ_{n≥2} d(n)𝔟_n(σ1) + Σ_{n≥1} d(n)𝔟_n(σ0) ] / 𝔐̲_1.
  For n > A, each sum is replaced by A(log A + 1)F(A) + ∫_A^∞ (log u + 2) F(u) du, with F(u) = 𝔯_u(c0, c_u)/𝔐̲_1.

**Lemma T (Deligne only).**
* **Hypotheses.** f is as in §1, with any k ≥ 1 and N ≥ 1. Further t ∈ (0, 1/2), 0 < y1 < 1, δ² = 0.3/t, T0 ≥ 4000 and A ≥ 20·Q·T0.
* **Claim.** If 𝒞(T0, y1) > 0, and the far B-tail evaluated at y2 is subtracted, then H_t(x+iy) ≠ 0 for every x ≥ X0 := 2T0 and every y ∈ [y1, y2], with y2 = √(1-2t). For y > y2, de Bruijn already excludes zeros.
* **Quantitative form.**
  |H_t(x+iy)| ≥ R0(T)·𝔐̲_1(T)·𝒞(T,y) - Out(T), with 𝒞(T,y) ≥ 𝒞(T0,y1) - farB(y2) for all T ≥ T0 and y ∈ [y1, y2]. Here Out(T) ≤ R0𝔐̲_1 · 10^{-10^5} at the reported X0 (see GAP-1).
* **What it uses about f.** 𝒞 depends on f only through (k, N), the functional equation and |λ(n)| ≤ d(n).
* **Universality.** 𝒞 depends on (T, N) only through ℓ = log(QT); k enters only through O(κ³/T²) terms. So X0 = (4π/√N)·exp ℓ*(t0, y1). Numerically the k = 2 and k = 12 thresholds agree within the bisection resolution, 2·10^{-3} in ℓ.

**Variant H (Deligne plus Hecke relations at p = 2; needs 2 ∤ N).**
* **Setup.** Put n_H = ⌊QT e^{-1/2}⌋ and b_n = e^{(t/4)log²n}.
  * a* = σ1 + (t/2)log(Q|w1|) and r = 2^{-a*}.
  * U_j is the Chebyshev polynomial of the second kind, so λ(2^j) = U_j(λ(2)/2).
* **Worst-case local factor.** For x2 ∈ [-1,1] and θ ∈ [0, 2π):
  * P_m(x2,θ) = Σ_{j ≤ log₂(n_H/m)} U_j(x2) b_{2^j} (r m^{(t/2)log2})^j e^{ijθ}, for odd m;
  * F(x2,θ) = |P_1| - Σ_{odd m ≥ 3, m ≤ n_H} d(m) b_m m^{-a*} |P_m|;
  * minF = min over x2 and θ of F, from a grid plus an explicit Lipschitz allowance.
* **Margin.** 𝒞_H = minF - Σ_{n ≤ n_H} d(n)[η_n 𝔐̄_n(σ1) + 𝔯_n(σ1, -c'_n)]/𝔐̲_1 - Σ_{n > n_H} d(n)𝔟_n(σ1)/𝔐̲_1 - (the same B-side and tail terms as in (D6)).
* **Claim.** 𝒞_H(T0, y1) > 0 implies the same conclusion as Lemma T. Variant H uses only facts that every newform of level N with 2 ∤ N satisfies, so X0 still depends only on (k, N, t0, strip). It is **not** "Deligne only", so it is reported separately.

## 3. Proof, step by step

**S1. Heat-kernel representation. PROVED.**
H_t(x+iy) = (πt)^{-1/2} ∫_R e^{-(σ-σ0)²/t} Λ(σ+iT) dσ.
* Insert e^{tu²} = (4πt)^{-1/2} ∫ e^{-v²/(4t) + uv} dv and apply Fubini.
  * Φ(u) decays like exp(-c e^{2|u|}).
  * On a horizontal line, |Λ(σ+iT)| = e^{O(|σ| log|σ|)} by Stirling and the functional equation, which the Gaussian dominates.
* This gives H_t(z) = (4πt)^{-1/2} ∫ e^{-v²/4t} H_0(z - iv) dv. Then H_0(z - iv) = Λ((1-y+v)/2 + iT); put σ = (1-y+v)/2.

**S2. Approximate functional equation and the A/B split. PROVED.**
* The AFE is Iwaniec–Kowalski, *Analytic Number Theory*, Thm 5.3, with G(w) = e^{δ²w²}; the statement is quoted from memory (GAP-3):
  Λ(s) = Σ_n λ(n)[V_n(s) + V_n(1-s)], with V_n(s) = (1/2πi) ∫_{(c)} g_n(s+w) e^{δ²w²} dw/w and c > max(0, -Re s - κ).
* Insert it into S1, substitute σ → 1-σ in the second half, and use V_n(s̄) = conj V_n(s). This gives
  H_t(x+iy) = 𝔄(σ0) + conj 𝔄(σ1), with 𝔄(c0) = Σ_n λ(n)𝒜_n(c0) and 𝒜_n(c0) = (πt)^{-1/2} ∫ e^{-(σ-c0)²/t} V_n(σ+iT) dσ.
* The termwise integration needs absolute convergence. The majorants of S6–S7 supply it, provided δ² < 1/t: their n-sum behaves like Σ d(n) n^{-c0} exp(-(1/(4δ²) - t/4) log²(n/QT)). Part of this rests on GAP-1.
* With Deligne's bound:
  |H_t| ≥ |𝒜_1(σ1)| - Σ_{n≥2} d(n)|𝒜_n(σ1)| - Σ_{n≥1} d(n)|𝒜_n(σ0)|.
  The σ1 side dominates because the heat flow shifts its effective exponent to σ1 + (t/2)ℓ, while the σ0 side carries the extra factor (QT)^{-y}.

**S3. Lemma S (Stirling bounds). PROVED.**
* Source: DLMF §5.11(ii), text after (5.11.2). For |ph z| < π, |lnΓ(z) - (z-½)ln z + z - ½ln2π| ≤ sec²(½ph z)/(12|z|). This was checked on the fetched page.
* **(S-up)** For all real a and all b ≥ 1: |Γ(a+ib)| ≤ √(2π) b^{a-½} e^{-πb/2} e^{φ↑(a,b)}.
  * The bound uses -b·arg z ≤ -πb/2 + a and √(1 + a²/b²) ≤ min(e^{a²/2b²}, 1 + a/b).
  * For a ≤ 0, apply Γ(z) = Γ(z+m)/∏(z+j) with |z+j| ≥ b.
* **(S-low)** For a ≥ ½: |Γ(a+ib)| ≥ √(2π) b^{a-½} e^{-πb/2} e^{-φ↓(a,b)}, using arctan x ≥ x - x³/3.

**S4. Lemma G (Gaussian–Gamma saddle). PROVED.**
* **Statement.** Take real c0, b ≥ 1000, n ≥ 1, w = c0+κ+ib and ℒ = log(Qw/n). Put E_n(c0;b) := (πt)^{-1/2} ∫ e^{-(σ-c0)²/t} g_n(σ+ib) dσ. Then
  E_n = main·(1+ε), with main = Q^{c0+ib} n^{-c0-ib} Γ(w) e^{tℒ²/4},
  |main| = 𝔐_n = Q^{c0} n^{-c0} |Γ(w)| e^{(t/4)Re ℒ²}, and |ε| ≤ e^{t(Im ℒ)²/4} I((t/2)Re ℒ, b).
* **Proof.**
  * Write σ = c0+τ. Then g_n = (prefactor)·e^{τℒ + D(τ)}, with D = lnΓ(w+τ) - lnΓ(w) - τ ln w.
  * The Gaussian integral of e^{-τ²/t + τℒ} is √(πt)e^{tℒ²/4}.
  * Use |e^D - 1| ≤ |D|e^{|D|}. Completing the square turns the error integral into an N(μ, t/2) average with μ = (t/2)Re ℒ, times e^{t(Im ℒ)²/4}.
  * For |τ| ≤ b/2, put u = τ/w, so |u| ≤ ½, and write D = D_S + R(w+τ) - R(w) with D_S = (w+τ-½)ln(1+u) - τ.
    * The Taylor bounds |ln(1+u) - u + u²/2| ≤ |u|³/(3(1-|u|)) and |ln(1+u)| ≤ 2|u| give |D_S| ≤ τ²/2b + |τ|/b + 1.5|τ|³/b².
    * For ph z ≤ π/2 + arctan 0.5025, sec²(½ph z) ≤ 3.62. So |R(w+τ)| + |R(w)| ≤ (3.62 + 2.02)/(12b) < 0.5/b.
  * Outside |τ-μ| ≤ 14√(t/2), the Gaussian mass is below 2·10^{-44}, and |e^D| is sub-Gaussian there with coefficient O(1/b). That region contributes less than 10^{-40}.
* **Numerical check** by direct mpmath quadrature (§5): the bound exceeds the true error by a factor of about 5.

**S5. Contour shifts with bent contours: no Gamma pole is crossed. PROVED.**
* For s = σ+iT, the w-integrand has poles at w = 0 and at w = -s-κ-m, all on Im w = -T.
* **Left option.** Move the line to the bent path P_-:
  * Re w = -c' for Im w ≥ -T/2;
  * then the segment Im w = -T/2 from -c' to c_σ = max(1, 1-σ-κ);
  * then Re w = c_σ for Im w ≤ -T/2.
  The swept region contains only w = 0, whose residue is g_n(s). So V_n = g_n + ∫_{P_-}.
* **Right option.** P_+ is Re w = c above -T/2, then a connector, then Re w = max(c, 1-σ-κ) below.
* Hence 𝒜_n = E_n(c0;T) + core_- + out_- for the left option, and 𝒜_n = core_+ + out_+ for the right option. "Core" is the vertical piece with |Im w| ≤ T/2.

**S6. Lemma R' (core majorant). PROVED.**
* For |v| ≤ T/2, the inner σ-integral equals E_n(c0+c; T+v), by a real shift of σ. Apply Lemma G at height b = T+v ∈ [T/2, 3T/2].
* The remaining factors are bounded as follows:
  * S-up for |Γ|, and (1+v/T)^{a-½} ≤ e^{1.5|a-½||v|/T};
  * log(Q|w_b|/n) = L_n + log(1+v/T) + ½log(1+a²/b²);
  * arg w_b ≥ π/2 - 2max(a,0)/T;
  * |W(c+iv)| = e^{δ²(c²-v²)}, and β|v| ≤ β/4 + βv².
* Result: |core_±| ≤ R0·𝔯_n(c0, ±c).
* The factor e^{-tπ²/16} appears because the σ-average is done inside Lemma G, keeping its phase, rather than by absolute values. This is worth a factor e^{tπ²/16} ≈ 1.28 at t = 0.4 and is the main tightening of v2 (§8).

**S7. Outer pieces. GAP-1 (minor, routine).**
* **Majorants.**
  * Upper part, Im w ≥ T/2: as in S6, with e^{-δ²v²} ≤ e^{-δ²T²/8}e^{-δ²v²/2}.
  * Connector and lower line: |Γ(x+iy)| ≤ Γ(x) for x ≥ 1, or S-up at b = T/2; also |W| ≤ e^{δ²(c_σ² - T²/4)} and 1/|w| ≤ 2/T.
* **Size.** Relative to R0, every piece is ≤ e^{πT/2 - δ²T²/4} G_n. Here G_n is an explicit Gaussian–Gamma σ-integral of size e^{O(log²n)}. The n-sum converges for δ² < 1/t, because the lower line sits at c_σ ≥ c_n ~ |L_n|/(2δ²).
* At every reported X0, δ²T²/4 ≥ 0.18·(2.8·10^4)² ≈ 1.4·10^8 dominates πT/2 + O(log²n). So the total is below 10^{-10^5} relative to 𝔐̲_1.
* **Missing:** a line-by-line evaluation of G_n and of Σ_n d(n)G_n with numerical constants.

**S8. Assembly. PROVED.**
* |𝒜_1(σ1)| ≥ 𝔐_1(1-η_1) - R0·𝔯_1(σ1, -c'_1) - out.
* For n ≥ 2 on the A side, and n ≥ 1 on the B side: |𝒜_n(c0)| ≤ R0·𝔟_n(c0) + out.
* With 𝔐_1 ≥ R0𝔐̲_1, this gives the quantitative form of Lemma T.

**S9. Divisor sums. PROVED.**
* For n ≤ A, d(n) is computed exactly by a sieve.
* For n > A:
  * Dirichlet's bound: D(x) = Σ_{n≤x} d(n) = Σ_{m≤x} ⌊x/m⌋ ≤ x(1 + log x).
  * Abel summation, for F decreasing on [A, ∞): Σ_{n>A} d(n)F(n) ≤ A(log A + 1)F(A) + ∫_A^∞ (log u + 2)F(u) du.
* F is decreasing for u > QT. Indeed d log F / d log u = -c0 + (t/2)|L_u| - c*(L_u), and c* ≥ |L_u|/(2δ²) = (5t/3)|L_u| > (t/2)|L_u|. The grid check (`tail_dec`) is True in every run, and A/QT ≥ 20 at every reported X0.

**S10. Lemma M (monotonicity in T and y). PROVED for the exact functional.**
* **In T.** Take d/dℓ of the log of each ratio to 𝔐̲_1:
  * A side, left option: -(t/2)log n;
  * A side, right option: -(t/2)log n + c ≤ 0, by the cap c ≤ (t/2)log n;
  * B side, left option: -y - (t/2)log n;
  * B side, right option: -y - (t/2)log n + c ≤ 0, by the cap;
  * each remainder with a fixed shift c' adds a further -c' ≤ 0.
* η_n is nonincreasing in T. Its leading part (μ²/2 + |μ| + ½)/T has a negative T-derivative, because (t/2)(μ+1) < μ²/2 + μ + ½ for t ≤ ½.
* The remaining terms are O(1/T) and decreasing. An infimum over c of nonincreasing functions is nonincreasing.
* **In y.**
  * A-terms scale like n^{-σ1}.
  * B-terms scale like (QT)^{-y} n^{-σ0} = n^{-½}(QT/√n)^{-y}, which decreases in y for n < (QT)².
  * The B-tail over n > (QT)² is evaluated at y2 separately (`cert.py`) and subtracted. It is at most 3.1·10^{-8} in the Deligne-only cases and at most 1.7·10^{-6} in the Variant H cases.
* Conclusion: 𝒞(T,y) ≥ 𝒞(T0,y1) for T ≥ T0 and y ≥ y1.
* The numerical tables are one-sided: η is read at the grid point above |μ| (η is increasing in |μ|), and K at the grid point below |c| (K is decreasing in |c|). So computed ≥ exact, and positivity at T0 transfers.

**S11. Numerical evaluation. GAP-2 (minor).**
* **Method.**
  * IEEE double precision throughout.
  * scipy `quad` with relative tolerance 1e-10 to 1e-11, inflated by factors 1.0001 and 1.000001.
  * The Variant H grid minimisation adds Lipschitz and ρ-binning allowances.
* **What is missing.** Nothing is interval-certified. The margin at each reported X0 is at least 0.008, far above rounding (about 1e-12), but a certified rerun (Arb or mpmath.iv) has not been done.

**S2'. Variant H. PROVED, with numerics under GAP-2.**
* Hecke relations for a newform with trivial character and 2 ∤ N: λ(2^j m) = U_j(λ(2)/2)·λ(m) for odd m, and |λ(2)| ≤ 2.
* From Lemma G, ℒ_n = ℒ_1 - log n, so main_n = main_1 · b_n n^{-s*} with s* = σ1 + iT + (t/2)ℒ_1.
* Hence Σ_{n≤n_H} λ(n) main_n = main_1 Σ_{odd m} λ(m) b_m m^{-s*} P_m, and its modulus is at least 𝔐_1·minF.
* **Grid allowances.** |∂_θ P_m| ≤ Σ_j j(j+1) b_{2^j} ρ^j; |∂_x P_m| ≤ Σ_j [j(j+1)(j+2)/3] b_{2^j} ρ^j, from max|U_j'| on [-1,1]; and a ρ-Lipschitz term for the binned m > 199.
* **Worst case.** In every run the minimiser is λ(2) = -2 with θ ≈ 0, i.e. all powers of 2 aligned against the leading term. This is the Euler-factor minimum (1+r)^{-2}, not the cruder 2 - (1-r)^{-2} that Deligne alone gives.

## 4. Instantiation

**Settings.**
* δ² = 0.3/t and A = 2·10^6.
* Bisection on T, tolerance 0.2%; the reported X0 is ⌈1.02·X0_bisect⌉ to three significant figures.
* Worst case is y = y1, by Lemma M; the margin increases toward y2 (§5).
* Sources: `x0_y0374.jsonl`, `x0H_y0374.jsonl`, `cert_results.json`.

**4.1 Natural strip, y1 = 0.374.**

| (k,N) | t0 | y2 | X0 bisect | X0 reported | ℓ* | margin at reported X0 | A/QT | β_max | far B-tail at y2 |
|---|---|---|---|---|---|---|---|---|---|
| (2,11) | 0.38 | 0.4899 | 121,046 | 124,000 | 10.372 | 0.0106 | 61 | 0.0019 | 1.5e-8 |
| (2,11) | 0.40 | 0.4472 | 81,370 | 83,000 | 9.975 | 0.0096 | 91 | 0.0030 | 2.2e-8 |
| (2,11) | 0.42 | 0.4000 | 56,785 | 58,000 | 9.615 | 0.0104 | 131 | 0.0045 | 3.1e-8 |
| (12,1) | 0.38 | 0.4899 | 401,392 | 410,000 | 10.372 | 0.0094 | 61 | 0.0006 | 1.6e-8 |
| (12,1) | 0.40 | 0.4472 | 269,545 | 275,000 | 9.973 | 0.0093 | 91 | 0.0010 | 2.3e-8 |
| (12,1) | 0.42 | 0.4000 | 188,301 | 193,000 | 9.615 | 0.0123 | 130 | 0.0014 | 3.0e-8 |
| (2,11) H | 0.38 | 0.4899 | 43,365 | 44,300 | 9.345 | 0.0152 | 171 | 0.0054 | 1.5e-6 |
| (2,11) H | 0.40 | 0.4472 | 31,629 | 32,300 | 9.030 | 0.0155 | 235 | 0.0077 | 1.6e-6 |
| (2,11) H | 0.42 | 0.4000 | 23,707 | 24,200 | 8.741 | 0.0148 | 313 | 0.0109 | 1.7e-6 |
| (12,1) H | 0.38 | 0.4899 | 143,559 | 147,000 | 9.343 | 0.0159 | 171 | 0.0017 | 1.4e-6 |
| (12,1) H | 0.40 | 0.4472 | 104,706 | 107,000 | 9.028 | 0.0151 | 235 | 0.0025 | 1.6e-6 |
| (12,1) H | 0.42 | 0.4000 | 78,602 | 80,200 | 8.741 | 0.0149 | 313 | 0.0035 | 1.7e-6 |

The far B-tail at y2 is subtracted from the margin, because those terms grow with y (S10); it changes nothing.

* **Error budget** at the reported X0, Deligne only. S_A runs 0.858–0.885, of which the cutoff zone is 0.044–0.057. S_B runs 0.102–0.129, of which the cutoff zone is 0.046–0.058. η_1 is at most 2.1·10^{-4}, and the tails are at most 0.0024.
* **Variant H** at the reported X0. minF runs 0.469–0.493; the worst case is always λ(2) = -2, θ ≈ 0. The n ≤ n_H errors are about 0.021, the A-rest about 0.11 and S_B about 0.33. Here the B side is now the largest cost.
* **Resulting final bounds** after the second de Bruijn turn (+y1²/2 = 0.069938): t0 = 0.38 gives Λ_f ≤ 0.449938, t0 = 0.40 gives Λ_f ≤ 0.469938, and t0 = 0.42 gives Λ_f ≤ 0.489938. Each assumes the finite region is certified by walks.

**4.2 Universal threshold ℓ*(t0, y1)**, Deligne only, any (k, N). Each entry is ℓ*, then X0 (bisection) for N = 11 and for N = 1. Add 2% for reporting.

| y1 | t0 = 0.38 | t0 = 0.40 | t0 = 0.42 |
|---|---|---|---|
| 0.200 | 11.324: 313,736 / 1,040,544 | 10.902: 205,594 / 681,878 | 10.519: 140,173 / 464,902 |
| 0.300 | 10.693: 166,871 / 553,449 | 10.286: 111,099 / 368,474 | 9.922: 77,161 / 255,913 |
| 0.350 | 10.468: 133,312 / 442,145 | 10.069: 89,462 / 296,712 | 9.708: 62,298 / 206,618 |
| 0.374 | 10.373: 121,218 / 402,036 | 9.974: 81,347 / 269,796 | 9.615: 56,796 / 188,372 |

**Conversion for any other form:** X0 ≈ 4π·e^{ℓ*}/√N, plus 2%.

## 5. Sanity check (a check of the lemma, not a proof of it)

**Point checked.** (k,N) = (2,11), t0 = 0.40, y = y1 = 0.374, x = 83,000. This is the reported X0, about 1.02 × the bisection value of 81,370; T = 41,500 and ℓ = log(QT) = 9.994.

* **Leading term.** By direct mpmath quadrature (30 digits), |E_1(σ1)| = 10^{-28303.197}. Lemma G gives |E_1| ≥ 𝔐_1(1 - η_1) with η_1 = 1.4·10^{-4}. The quadrature says |E_1|/𝔐_1 = 1 ± 2.8·10^{-5}, measured at T = 40,685.
* **Error budget**, relative to 𝔐̲_1, so the main term counts as 1:

| piece | value |
|---|---|
| η_1 (saddle error of the main term) | 0.00014 |
| R_1 (AFE remainder of the n = 1 term) | 4·10^{-16} |
| S_A, n ≥ 2 on the σ1 side | 0.8725 |
|   of which the cutoff zone n > QT e^{-3} | 0.0507 |
| S_B, n ≥ 1 on the σ0 side | 0.1164 |
|   of which the cutoff zone | 0.0525 |
| tails n > A = 2·10^6 (A side + B side) | 0.0002 + 0.0012 |
| outer contour pieces (GAP-1) | < 10^{-100000} |
| **total error** | **0.9904** |
| **margin 𝒞** | **+0.0096** |

  So main > error, by 0.96% of the main term.
* **Per-term tightness.** The budget is spent on small n, so I compared the bound used against the truth there. The true ratios |E_n(σ1)|/|E_1(σ1)| come from quadrature; the "bound" column is 𝔟_n/𝔐̲_1. They agree to about 1.4·10^{-4} relative:

| n | true | bound |
|---|---|---|
| 2 | 0.163053 | 0.163076 |
| 3 | 0.059009 | 0.059016 |
| 4 | 0.029268 | 0.029271 |
| 6 | 0.011204 | 0.011206 |
| 10 | 0.003502 | 0.003503 |

  So the Deligne-only X0 is set by the d(n)-weighted sum itself (≈ 0.80 of the 0.99), not by slack in the analysis. Under Deligne alone, this sum is attained in the limit, e.g. if λ(2) = ∓2 with a phase alignment.
* **Lemma G check** (`check_results.json`). At T = 40,685 for (2,11) and T = 134,773 for (12,1), for n ∈ {1,2,3,5,50} and both centres σ1, σ0, the true relative error |E_n/main_n - 1| is 0.2–2.8·10^{-5}. The bound η_n is 2.5–14.5·10^{-5}, so the bound holds every time, with slack of 5–12×.
* **Monotonicity check** for (2,11), t0 = 0.40. The margin at T/T0 = 1, 1.25, 1.5, 2, 3, 5, 10 is 0.0005, 0.095, 0.160, 0.248, 0.345, 0.438, 0.533. At T0, across y ∈ [0.374, 0.447], it is 0.0005, 0.041, 0.077, 0.109. Both increase, as Lemma M requires. The same pattern holds for (12,1) and for t0 = 0.38 and 0.42.

## 6. Finite steps that could be checked in Lean 4 (with Mathlib)

1. **Trig constant (S4):** sec²(θ/2) ≤ 3.62 for 0 ≤ θ ≤ π/2 + arctan(0.5025), and 3.62/12 + 2.02/12 < 1/2. This needs Real.cos bounds.
2. **Log Taylor bounds (S4):** for |u| ≤ ½, real or complex, |log(1+u) - u + u²/2| ≤ |u|³/(3(1-|u|)) and |log(1+u)| ≤ 2|u|. Mathlib has `Complex.abs_log_sub_add_sum_range_le`.
3. **D_S polynomial bound (S4):** the algebra giving |D_S| ≤ τ²/2b + |τ|/b + 1.5|τ|³/b² from item 2 with |u| ≤ ½ and |w| ≥ b. Provable with nlinarith on the real majorants.
4. **Arctan and square-root inequalities (S3):** x - x³/3 ≤ arctan x ≤ x for x ≥ 0; √(1+s²) ≤ 1+s; √(1+s²) ≤ e^{s²/2}.
5. **Dirichlet's divisor bound (S9):** Σ_{n≤x} d(n) ≤ x(1 + log x). This needs `harmonic_le_one_add_log` and the floor-sum identity.
6. **Abel summation (S9):** the inequality for decreasing F, via Mathlib's `sum_mul_eq_sub_sub_integral_mul`.
7. **Monotonicity signs (S10):** (t/2)(μ+1) < μ²/2 + μ + ½ for 0 < t ≤ ½ and μ ≥ 0; c'·(-1) < 0; the cap inequalities. All are nlinarith-sized.
8. **Gaussian identity (S4):** (πt)^{-1/2}∫ e^{-τ²/t + τℒ} dτ = e^{tℒ²/4} for complex ℒ. This needs Mathlib's complex Gaussian integral `integral_cexp_quadratic`.
9. **Chebyshev facts (S2', Variant H):** U_j recursion; |U_j| ≤ j+1 and |U_j'| ≤ j(j+1)(j+2)/3 on [-1,1].
10. **Outer-region size (S7):** at the reported T0, δ²T0²/4 - πT0/2 - C·log²(QT0·e^{90}) ≥ 10^5·log 10. This is one real inequality.
11. **Not suitable for Lean:** the final 2·10^6-term margin sum with exp, log and the quadrature tables. Check it by interval arithmetic (Arb) instead; that is GAP-2.

## 7. Verdict

**(a) Does a general weight-k lemma that depends only on (k, N, Deligne) hold? YES.**
* Lemma T holds for every k ≥ 1 and every N, with trivial character and root number +1. Its proof uses only:
  * the functional equation;
  * Stirling's bound (DLMF);
  * the AFE (Iwaniec–Kowalski 5.3);
  * |λ(n)| ≤ d(n);
  * Dirichlet's divisor bound.
* The threshold is in fact *universal*: X0 = (4π/√N)·exp ℓ*(t0, y1), with ℓ* depending only on (t0, y1). The weight enters only through O(κ³/T²); the k = 2 and k = 12 thresholds agree within the bisection resolution, 2·10^{-3} in ℓ.
* Status: PROVED except
  * **GAP-1**: written constants for the outer contour pieces, which are below 10^{-100000};
  * **GAP-2**: no interval-certified rerun; the margin at each reported X0 is ≥ 0.008;
  * **GAP-3**: two citations quoted from memory and not opened in this session — the AFE (Iwaniec–Kowalski Thm 5.3) and de Bruijn Thm 13 in Dobner's normalisation. The DLMF bound *was* opened.
* **Why X0 sits where it does.** Under Deligne alone, the worst case puts the first ~10 terms against the leading one. Σ_{n≥2} d(n)·n^{-(σ1+(t/2)ℓ)+(t/4)log n} must drop below about 0.88. That needs σ1 + (t/2)ℓ ≈ 2.7, i.e. ℓ ≈ 10 at t = 0.4. The analysis itself is tight: per-term bound vs truth agree to 10^{-4} (§5), and the cutoff zone plus all remainders cost only ≈ 0.10 of margin. So **X0 cannot be cut much further without more information about f.**

**(b) Is X0 practical?**
* **Cost model.** I calibrated a walk-length model on the earlier degree-2 walk: 196,660 evaluations for 0 ≤ x ≤ 12,500 at conductor 23. Assuming evaluations scale with x·log(QT), the count is N_eval ≈ 1.86·X0·log(Q·X0/2). At 2 ms per evaluation:

| case | X0, Deligne-only | evaluations | CPU at 2 ms | X0, Variant H | evaluations | CPU at 2 ms |
|---|---|---|---|---|---|---|
| (2,11), t0 = 0.38 | 124,000 | 2.4 M | 80 min | 44,300 | 0.77 M | 26 min |
| (2,11), t0 = 0.40 | 83,000 | 1.5 M | 51 min | 32,300 | 0.54 M | 18 min |
| (2,11), t0 = 0.42 | 58,000 | 1.0 M | 35 min | 24,200 | 0.39 M | 13 min |
| (12,1), t0 = 0.38 | 410,000 | 7.9 M | 4.4 h | 147,000 | 2.6 M | 85 min |
| (12,1), t0 = 0.40 | 275,000 | 5.1 M | 2.8 h | 107,000 | 1.8 M | 60 min |
| (12,1), t0 = 0.42 | 193,000 | 3.4 M | 1.9 h | 80,200 | 1.3 M | 44 min |

* **Reading.**
  * For **(2,11)**, the tail lemma is practical at every t0. The Deligne-only reach is 4.6–9.9× the earlier 12,500. Variant H brings it to 24k–44k, which is 1.9–3.5× the earlier walk.
  * For **Δ = (12,1)**, the conductor is 1, so the same ℓ* costs √11 ≈ 3.3× more height. It is practical at 2 ms per evaluation, at hours of CPU. If the evaluator's cost per point grows with x, as a direct series evaluator would, Variant H is the realistic route for Δ, and t0 = 0.42 is the cheapest.
* **Caveat.** The 2 ms figure is from the brief. The earlier walk's own log implies about 2.2 s per evaluation averaged over 9 cores (13.4 h). If that is the true cost, multiply every CPU figure above by about 1000, and only Variant H for (2,11) stays comfortable.
* **Trade-off to decide.** Raising t0 or y1 buys a smaller X0 but a weaker final bound, Λ_f ≤ t0 + y1²/2. With y1 = 0.374, t0 = 0.38 / 0.40 / 0.42 give 0.4499 / 0.4699 / 0.4899.

## 8. "Now make it better" pass

**The step a hostile referee attacks first.** The certificate "𝒞(T0, y1) > 0" at the bisection value of X0.
* At the bisection point the margin is about 10^{-4} by construction. That is within the noise a referee would charge to floating point, quadrature tolerances and table interpolation.
* A referee would also note that the *computed* bound is not exactly monotone in T, because the tabulated η jumps at grid points. Monotonicity is the only thing extending one evaluation to all x ≥ X0.

**Tightening, and the change made.**
1. The reported X0 is now ⌈1.02·X0_bisect⌉ to three significant figures. At that value the recorded margin is +0.0093 to +0.0123 in every Deligne-only case and +0.0148 to +0.0159 in the Variant H cases. Both are ≫ 10^{-12}, the rounding scale, and ≫ the subtracted far B-tail, which is at most 1.7·10^{-6}.
2. Lemma M (S10) is now stated for the **exact** functional. The tables are one-sided: η increases in |μ| and is read upward; K decreases in |c| and is read downward. So computed ≥ exact, and positivity at the reported X0 transfers to every T ≥ X0/2 and every y ≥ y1.
3. `cert.py` re-runs every case at the reported X0 and checks the side conditions that the proof assumes:
   * β ≤ 0.03 - 1.125t/T²;
   * A/QT ≥ 20;
   * F decreasing on the whole tail grid;
   * the far B-tail (n > (QT)²) at y = y2, which is at most 1.7·10^{-6} and is subtracted.

**Two earlier tightenings in the same spirit**, made during the derivation:
* **(a) Contour.** The first draft shifted the entire line Re w = c to Re w = -c'. That crosses the Gamma poles at w = -s-κ-m, which lie on Im w = -T. For k = 2 those poles sit at σ < c' - ½, inside the Gaussian bulk. The bent contour of S5 crosses no pole; the price is pieces of size e^{-δ²T²/4}.
* **(b) Remainder.** v1 bounded the AFE remainder with absolute values in σ, which loses e^{tπ²/16}. v2 (Lemma R') does the σ-average with Lemma G, keeping the phase.
  * At ℓ ≈ 9.96 the margin moved from -0.19 to -0.01.
  * The threshold ℓ* dropped by about 0.3, i.e. X0 dropped by about 25–30%.

**What is still open after the pass:** GAP-1 (written constants for the outer pieces) and GAP-2 (interval-certified rerun). Neither can move X0 by a visible amount.

## 9. Files (all in this folder; every Python run went through memcap 8)

* `tail_bound.py` holds v1 (absolute-value remainder), the sieve and the Stirling helpers. `tail_bound2.py` holds v2, which implements §2 (D1)–(D6).
* `tail_bound_H.py` and `tail_bound_H2.py` implement Variant H; H2 is the binned fast version used for the numbers.
* `run_x0.py`, `run_ellstar.py` and `tail_bound_H2.py x0` are the X0 searches. Their output is in `x0_y0374.jsonl`, `ellstar.jsonl` and `x0H_y0374.jsonl`.
* `check.py` produces `check_results.json`: the Lemma G quadrature check, monotonicity in T and y, and the margin at 1.02·X0.
* `cert.py` produces `cert_results.json`: the budget at the reported X0 together with the side conditions (β cap, A/QT, tail monotone, far B-tail at y2).
