import Mathlib

/-!
ECDBN phase 1: finite-arithmetic steps (PHASE1.md section 5), first batch, v2: ECDBNArith.lean FAILED only on a
surplus final `ring` after field_simp had closed the goal ("No goals"); statements unchanged.
Source lines: PHASE1.md "Lean list" items L1-L4 (statements copied from the planned THEOREM text, Polymath z-scale).
-/

/-- L1: the target bound t0 + Delta0^2/2 with t0 = 19/50, Delta0 = 374/1000 equals 0.449938 exactly. -/
theorem ecdbn_bound_eq : (19/50 : ℚ) + (374/1000)^2/2 = 449938/1000000 := by norm_num

/-- L2: the tail / finite-region top edge 0.49 lies above the de Bruijn edge sqrt(1 - 2 t0) at t0 = 19/50. -/
theorem ecdbn_top_edge : (1 : ℝ) - 2 * (19/50) < (49/100)^2 := by norm_num

/-- L2b: and 1/2 > 0.49 so the finite-region top 1/2 also covers it. -/
theorem ecdbn_top_edge_half : (1 : ℝ) - 2 * (19/50) < (1/2)^2 := by norm_num

/-- L3: the double nearest 0.374 (exact value 3368692521273131 / 2^53) is below 374/1000, so a tail box whose
lower edge is float(0.374) reaches below the theorem's edge. -/
theorem ecdbn_float_lo : (3368692521273131 : ℚ) / 2^53 < 374/1000 := by norm_num

/-- L4 (evenness algebra for 11a): with tau(u) = i e^{2u}/sqrt 11, the factor -11 tau(u)^2 from the eta
transformation equals e^{4u}, which turns Phi(-u) = 2 e^{-2u} (-11 tau^2) f(tau) into Phi(u). -/
theorem ecdbn_even_11a (u : ℝ) :
    (-11 : ℂ) * (Complex.I * (Real.exp (2*u) : ℂ) / (Real.sqrt 11 : ℂ))^2 = (Real.exp (4*u) : ℂ) := by
  have h11 : ((Real.sqrt 11 : ℝ) : ℂ)^2 = 11 := by
    rw [← Complex.ofReal_pow]; simp [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 11)]
  have hexp : ((Real.exp (2*u) : ℝ) : ℂ)^2 = (Real.exp (4*u) : ℂ) := by
    rw [← Complex.ofReal_pow, ← Real.exp_nat_mul]; push_cast; ring_nf
  have hne : ((Real.sqrt 11 : ℝ) : ℂ) ≠ 0 := by
    simp [Real.sqrt_eq_zero', show ¬ (11:ℝ) ≤ 0 by norm_num]
  rw [div_pow, mul_pow, Complex.I_sq, h11, hexp]
  field_simp
