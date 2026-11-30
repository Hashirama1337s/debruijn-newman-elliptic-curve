import Mathlib

/-! TEETH control for ECDBNArith2 L2: 0.4898 is BELOW the de Bruijn edge sqrt(0.24); this MUST fail. -/
theorem ecdbn_top_edge_WRONG : (1 : ℝ) - 2 * (19/50) < (4898/10000)^2 := by norm_num
