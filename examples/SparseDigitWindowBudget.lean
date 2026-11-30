import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic

namespace SparseDigitWindowBudget

/-- A signed sum of 141 differences has zero residue exactly at binomial
    indices congruent to 141 modulo 16. -/
theorem residue_budget :
    100000 * (∑ j ∈ Finset.range 17, Nat.choose 282 (13 + 16*j)) <
      6303 * 4 ^ 141 := by
  have hsum : (∑ j ∈ Finset.range 17, Nat.choose 282 (13 + 16*j)) =
      ∑ j ∈ Finset.range 17, Nat.factorial 282 /
        (Nat.factorial (13 + 16*j) * Nat.factorial (282 - (13 + 16*j))) := by
    apply Finset.sum_congr rfl
    intro j hj
    apply Nat.choose_eq_factorial_div_factorial
    have h : j < 17 := Finset.mem_range.mp hj
    omega
  rw [hsum]
  decide +kernel

/-- Clearing logarithms in the fixed-order exponent comparison. -/
theorem power_budget :
    (16 : ℕ)^8641 * 6303^8670 < 100000^8670 := by decide +kernel

/-- One certified band already pays the original threshold. -/
theorem band_budget : (1/400000 : ℚ) < (4/9)/150000 := by norm_num

end SparseDigitWindowBudget

#print axioms SparseDigitWindowBudget.residue_budget
#print axioms SparseDigitWindowBudget.power_budget
#print axioms SparseDigitWindowBudget.band_budget
