# SPEEDUP-E2 - speedup pass for the BAR-E2 finite-region walk (doctrine #33)

Projection before the pass (PHASE1 default X_T = 9000): about 46 core-hours (range 35-65).
Dominant cost driver: evaluations per unit length (about 8) times nodes per evaluation (proportional to x), so cost ~ X_T^2.

| move | what was tried | result |
|---|---|---|
| (2) shrink the region by cheap exclusion bounds | the tail lemma upgrades (Lemma EM mollifier, Lemma A AFE, Lemma MA glue) moved the proven hand-over from about 31,000 (plain port) to 5000 | X_T = 5000: about 14 core-hours (cost model 2.05e-3 X^2 s; BAR-E0 measures the rate) |
| (1) change frame so error growth no longer forces tiny steps | dividing out the gamma phase before the cone test (barrier/DESIGN.md): walker steps 2.1-4.6x longer, NUMERICAL, untested | NOT used for 11a (coordinator: keep the walker/evaluator unchanged; save the lever for Delta) |
| (3) certified formula instead of stepping | barrier / argument-principle-by-formula route (barrier/DESIGN.md) | about 5-7 core-hours for 11a but needs new code and new proofs; DESIGN.md verdict "worth it only for Delta / family" |
| node count | dyadic node doubling threshold for 11a lies above 7000 (73,729 nodes at xb 6000-7000; 77,825 at 9000) | the whole region stays in the cheaper regime |

Projection after the pass: about 14 core-hours (BAR-E0 P3 refines it). Run as 50 resumable checkpointed pieces in the evening.
