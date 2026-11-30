import Mathlib

/-! ECDBN THEOREM-EC cover, edge notes (THEOREM-EC.md Step 4): the double nearest 0.49 (exact value 2206763817411543 / 2^52)
is below 49/100 and its square exceeds 1 - 2 (19/50) = 24/100, so the tail top edge float(0.49) lies above the de Bruijn edge
sqrt(6)/5 at t0 = 19/50. -/

theorem ecdbn_float049_below : (2206763817411543 : ℚ) / 2^52 < 49/100 := by norm_num

theorem ecdbn_float049_above_edge : (24 : ℚ) / 100 < ((2206763817411543 : ℚ) / 2^52)^2 := by norm_num
