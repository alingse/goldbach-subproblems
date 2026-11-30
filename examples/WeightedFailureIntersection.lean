import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Basic.Real.Basic

/-! Counting simultaneous failures from nonnegative weights on the same finite list. -/

namespace WeightedFailureIntersection

open scoped BigOperators

variable {ι : Type*} [DecidableEq ι]

/-- A certified outer list may replace the true low list in the weight budget. -/
theorem card_inter_le_budget_div
    (low mixedBad outer : Finset ι) (weight : ι → ℝ) (ρ budget : ℝ)
    (hρ : 0 < ρ) (hcover : low ⊆ outer)
    (hfloor : ∀ i ∈ low ∩ mixedBad, ρ ≤ weight i)
    (hrest : ∀ i ∈ outer ∩ mixedBad, i ∉ low ∩ mixedBad → 0 ≤ weight i)
    (hbudget : ∑ i ∈ outer ∩ mixedBad, weight i ≤ budget) :
    ((low ∩ mixedBad).card : ℝ) ≤ budget / ρ := by
  apply (le_div_iff₀ hρ).2
  calc
    ((low ∩ mixedBad).card : ℝ) * ρ
        = ∑ _i ∈ low ∩ mixedBad, ρ := by simp
    _ ≤ ∑ i ∈ low ∩ mixedBad, weight i := Finset.sum_le_sum hfloor
    _ ≤ ∑ i ∈ outer ∩ mixedBad, weight i :=
      Finset.sum_le_sum_of_subset_of_nonneg (Finset.inter_subset_inter_right hcover) hrest
    _ ≤ budget := hbudget

/-- A common-threshold failure belongs to exactly one of two mixed-count branches. -/
theorem failures_le_two_branches (failed low mixedBad : Finset ι)
    (hcover : failed ⊆ low) :
    failed.card ≤ (low ∩ mixedBad).card + (failed \ mixedBad).card := by
  calc
    failed.card = (failed ∩ mixedBad).card + (failed \ mixedBad).card :=
      (Finset.card_inter_add_card_sdiff _ _).symm
    _ ≤ (low ∩ mixedBad).card + (failed \ mixedBad).card :=
      Nat.add_le_add_right (Finset.card_le_card (Finset.inter_subset_inter_right hcover)) _

/-- The quartic weight covers the unit interval for every nonnegative coefficient. -/
theorem one_le_quartic_weight {a y : ℝ} (ha : 0 ≤ a) (hy : 0 ≤ y) (hy' : y ≤ 1) :
    1 ≤ (1 + a * y * (1 - y)) ^ 2 :=
  one_le_pow₀ (le_add_of_nonneg_right (mul_nonneg (mul_nonneg ha hy) (sub_nonneg.mpr hy')))

omit [DecidableEq ι] in
/-- An outer list bounds the number of its members whose readings lie in the unit interval.
Readings outside the selected set are unrestricted. -/
theorem card_le_quartic_sum (selected outer : Finset ι) (y : ι → ℝ) {a : ℝ}
    (ha : 0 ≤ a) (hcover : selected ⊆ outer)
    (hselected : ∀ i ∈ selected, 0 ≤ y i ∧ y i ≤ 1) :
    (selected.card : ℝ) ≤ ∑ i ∈ outer, (1 + a * y i * (1 - y i)) ^ 2 := by
  calc
    (selected.card : ℝ) = ∑ _i ∈ selected, (1 : ℝ) := by simp
    _ ≤ ∑ i ∈ selected, (1 + a * y i * (1 - y i)) ^ 2 :=
      Finset.sum_le_sum fun i hi =>
        one_le_quartic_weight ha (hselected i hi).1 (hselected i hi).2
    _ ≤ ∑ i ∈ outer, (1 + a * y i * (1 - y i)) ^ 2 :=
      Finset.sum_le_sum_of_subset_of_nonneg hcover fun _ _ _ => sq_nonneg _

end WeightedFailureIntersection
