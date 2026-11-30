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

end WeightedFailureIntersection
