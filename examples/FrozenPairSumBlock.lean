import Mathlib

namespace FrozenPairSumBlock

/-- A signed path with bounded increments crosses an intermediate level
within the size of one increment. -/
theorem prefix_crossing (path : ℕ → ℝ) (n : ℕ) (level bound : ℝ)
    (hb : 0 ≤ bound) (hstart : path 0 ≤ level) (hend : level ≤ path n)
    (hstep : ∀ i < n, |path (i + 1) - path i| ≤ bound) :
    ∃ j ≤ n, |path j - level| ≤ bound := by
  induction n with
  | zero =>
    have heq : path 0 = level := le_antisymm hstart hend
    exact ⟨0, le_rfl, by simpa [heq] using hb⟩
  | succ n ih =>
    by_cases hx : level ≤ path n
    · obtain ⟨j, hj, herr⟩ := ih hx (fun i hi => hstep i (by omega))
      exact ⟨j, by omega, herr⟩
    · have hs := (abs_le.mp (hstep n (by omega))).2
      refine ⟨n+1, le_rfl, ?_⟩
      rw [abs_of_nonneg (by linarith : 0 ≤ path (n+1) - level)]
      linarith

/-- A single prefix works even if the total and individual rows have mixed signs. -/
theorem fractional_prefix (path : ℕ → ℝ) (n : ℕ) (g bound : ℝ)
    (hzero : path 0 = 0) (hg : 0 ≤ g ∧ g ≤ 1) (hb : 0 ≤ bound)
    (hstep : ∀ i < n, |path (i + 1) - path i| ≤ bound) :
    ∃ j ≤ n, |path j - g * path n| ≤ bound := by
  by_cases ht : 0 ≤ path n
  · exact prefix_crossing path n _ bound hb (by rw [hzero]; exact mul_nonneg hg.1 ht)
      (by nlinarith [mul_nonneg (sub_nonneg.mpr hg.2) ht]) hstep
  · obtain ⟨j, hj, herr⟩ :=
      prefix_crossing (fun i => -path i) n (-(g * path n)) bound hb
        (by simp only [hzero, neg_zero]; nlinarith [mul_nonpos_of_nonneg_of_nonpos hg.1 (le_of_not_ge ht)])
        (by nlinarith [mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr hg.2) (le_of_not_ge ht)])
        (fun i hi => by simpa only [neg_sub_neg, abs_sub_comm] using hstep i hi)
    refine ⟨j, hj, ?_⟩
    simpa only [neg_sub_neg, abs_sub_comm] using herr

theorem harmonic_budget (total full peak : ℝ) (h : full = total + peak) :
    (3/8 : ℝ) * total - total/2 + full/8 = peak/8 := by
  rw [h]
  ring

theorem remaining_budget (beta mass realPairs : ℝ) :
    beta * (realPairs - mass) - beta * mass / 8 =
      beta * realPairs - 9 * beta * mass / 8 := by ring

end FrozenPairSumBlock
