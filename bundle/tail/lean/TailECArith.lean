import Mathlib

/-!
ECDBN proof seat (TAIL-LEMMA-EC.md), finite-arithmetic steps, batch 1. Statements copied from the lemma text
(section "Lean list"); real/complex identities and inequalities only. Not sealed.
-/

/-- LE1 (Step 2): the left split point v_A = y - 1 - 2 eps gives Re S_v = 1 + eps at v = v_A. -/
theorem tailec_split_left (y e : ℝ) : (1 + y) / 2 - (y - 1 - 2 * e) / 2 = 1 + e := by ring

/-- LE2 (Step 2): the right split point v_B = 1 + y + 2 eps gives Re s_v = 1 + eps at v = v_B. -/
theorem tailec_split_right (y e : ℝ) : (1 - y) / 2 + (1 + y + 2 * e) / 2 = 1 + e := by ring

/-- LE3 (Step 7 / Lemma MA): the Gaussian completion identity behind e^{t(alpha + l/2)^2} n^{-S0}
    = e^{t alpha^2} e^{t l^2/4} n^{-(S0 - t alpha)}, written on exponents (l = log n). -/
theorem tailec_completion (t α S0 l : ℂ) :
    t * (α + l / 2) ^ 2 - S0 * l = t * α ^ 2 + t * l ^ 2 / 4 - (S0 - t * α) * l := by ring

/-- LE4 (Step 10, P3/P5): (A - l/2)^2 <= A^2 - A l / 2 for 0 <= l <= 2A. -/
theorem tailec_square_drop (A l : ℝ) (hl : 0 ≤ l) (hA : l ≤ 2 * A) : (A - l / 2) ^ 2 ≤ A ^ 2 - A * l / 2 := by
  nlinarith

/-- LE5 (Step 9, the Hecke-Deligne local bound): |sin((n+1) θ)| <= (n+1) |sin θ|, i.e. |U_n(cos θ)| <= n + 1. -/
theorem tailec_chebyshev (θ : ℝ) : ∀ n : ℕ, |Real.sin ((n + 1) * θ)| ≤ (n + 1) * |Real.sin θ| := by
  intro n
  induction n with
  | zero => simp
  | succ k ih =>
    have h : ((k + 1 : ℕ) + 1 : ℝ) * θ = ((k : ℝ) + 1) * θ + θ := by push_cast; ring
    rw [h, Real.sin_add]
    have h1 : |Real.sin (((k : ℝ) + 1) * θ) * Real.cos θ| ≤ |Real.sin (((k : ℝ) + 1) * θ)| := by
      rw [abs_mul]
      exact mul_le_of_le_one_right (abs_nonneg _) (Real.abs_cos_le_one θ)
    have h2 : |Real.cos (((k : ℝ) + 1) * θ) * Real.sin θ| ≤ |Real.sin θ| := by
      rw [abs_mul]
      exact mul_le_of_le_one_left (abs_nonneg _) (Real.abs_cos_le_one _)
    calc |Real.sin (((k : ℝ) + 1) * θ) * Real.cos θ + Real.cos (((k : ℝ) + 1) * θ) * Real.sin θ|
        ≤ |Real.sin (((k : ℝ) + 1) * θ) * Real.cos θ| + |Real.cos (((k : ℝ) + 1) * θ) * Real.sin θ| :=
          abs_add_le _ _
      _ ≤ ((k : ℝ) + 1) * |Real.sin θ| + |Real.sin θ| := by linarith [ih]
      _ = (((k + 1 : ℕ) : ℝ) + 1) * |Real.sin θ| := by push_cast; ring

/-- LE6 (Lemma M, triangle step): ‖1 + Σ w_j‖ >= 1 - Σ ‖w_j‖ for a finite family of complex numbers. -/
theorem tailec_moll_triangle {ι : Type*} (s : Finset ι) (w : ι → ℂ) :
    1 - ∑ j ∈ s, ‖w j‖ ≤ ‖(1 : ℂ) + ∑ j ∈ s, w j‖ := by
  have h1 : ‖(1 : ℂ)‖ - ‖∑ j ∈ s, w j‖ ≤ ‖(1 : ℂ) + ∑ j ∈ s, w j‖ := by
    have := norm_sub_norm_le (1 + ∑ j ∈ s, w j) (∑ j ∈ s, w j)
    have h' : ‖(1 : ℂ) + ∑ j ∈ s, w j - ∑ j ∈ s, w j‖ = ‖(1 : ℂ)‖ := by simp
    have h'' := norm_add_le ((1 : ℂ) + ∑ j ∈ s, w j) (-(∑ j ∈ s, w j))
    simp only [norm_neg] at h''
    have : ‖(1 : ℂ)‖ ≤ ‖(1 : ℂ) + ∑ j ∈ s, w j‖ + ‖∑ j ∈ s, w j‖ := by
      calc ‖(1 : ℂ)‖ = ‖(1 : ℂ) + ∑ j ∈ s, w j + -(∑ j ∈ s, w j)‖ := by simp
        _ ≤ _ := h''
    linarith
  have h2 : ‖∑ j ∈ s, w j‖ ≤ ∑ j ∈ s, ‖w j‖ := norm_sum_le _ _
  simp at h1
  linarith

/-- LE7 (Lemma M, division step): if |D| |M| >= a > 0 and 0 < |M| <= Mhat then |D| >= a / Mhat. -/
theorem tailec_moll_divide (d m a Mhat : ℝ) (hd : 0 ≤ d) (ha : 0 < a) (hm : 0 < m) (hmM : m ≤ Mhat)
    (hdm : a ≤ d * m) : a / Mhat ≤ d := by
  have hM : 0 < Mhat := lt_of_lt_of_le hm hmM
  rw [div_le_iff₀ hM]
  nlinarith

/-- LE8 (Lemma A, Step A3): the E_I bookkeeping inequality for the c log|zeta_0| term with c < 0:
    c * (1/2) log(x0^2 + T^2) <= c log T, i.e. log(x0^2 + T^2) >= 2 log T, for T > 0. -/
theorem tailec_clog (c x0 T : ℝ) (hc : c ≤ 0) (hT : 0 < T) :
    c * (Real.log (x0 ^ 2 + T ^ 2) / 2) ≤ c * Real.log T := by
  have hle : Real.log (T ^ 2) ≤ Real.log (x0 ^ 2 + T ^ 2) :=
    Real.log_le_log (by positivity) (by nlinarith [sq_nonneg x0])
  have h2 : Real.log (T ^ 2) = 2 * Real.log T := by
    rw [Real.log_pow]; push_cast; ring
  nlinarith

/-- LE9 (Lemma A, sub-range cover): the sigma sub-range endpoints of Table 3 run from -eps to 1 + eps, eps = 1/5,
    increasing (so the sub-ranges tile [-eps, 1 + eps]). -/
theorem tailec_subranges :
    (-1/5 : ℚ) < 0 ∧ (0 : ℚ) < 3/20 ∧ (3/20 : ℚ) < 3/10 ∧ (3/10 : ℚ) < 9/20 ∧ (9/20 : ℚ) < 3/5 ∧ (3/5 : ℚ) < 4/5 ∧
    (4/5 : ℚ) < 1 ∧ (1 : ℚ) < 6/5 ∧ (-1/5 : ℚ) = -(1/5) ∧ (6/5 : ℚ) = 1 + 1/5 := by norm_num
