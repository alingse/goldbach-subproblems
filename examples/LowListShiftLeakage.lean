import Mathlib

namespace GoldbachSubproblems.LowListShiftLeakage

open Finset

/-- A lower bound on the number of hits seen around each member, charged either
to a hit on the original list or to the part of its image outside the list. -/
theorem card_hits_le_inter_add_leakage {α ι : Type*} [DecidableEq α]
    (low good : Finset α) (shifts : Finset ι) (move : ι → α → α) (r : ℕ)
    (hinj : ∀ h ∈ shifts, Function.Injective (move h))
    (hwindow : ∀ j ∈ low, r ≤ (shifts.filter fun h => move h j ∈ good).card) :
    low.card * r ≤ shifts.card * (low ∩ good).card +
      ∑ h ∈ shifts, ((low.image (move h)) \ low).card := by
  classical
  have column (h : ι) (hh : h ∈ shifts) :
      (low.filter fun j => move h j ∈ good).card ≤
        (low ∩ good).card + ((low.image (move h)) \ low).card := by
    rw [← card_image_of_injective _ (hinj h hh)]
    apply le_trans (card_le_card ?_) (card_union_le _ _)
    intro x hx
    obtain ⟨j, hj, rfl⟩ := mem_image.mp hx
    obtain ⟨hjlow, hjgood⟩ := mem_filter.mp hj
    by_cases hlow : move h j ∈ low
    · exact mem_union_left _ (mem_inter.mpr ⟨hlow, hjgood⟩)
    · exact mem_union_right _ (mem_sdiff.mpr ⟨mem_image_of_mem _ hjlow, hlow⟩)
  calc
    low.card * r = ∑ _j ∈ low, r := by simp
    _ ≤ ∑ j ∈ low, (shifts.filter fun h => move h j ∈ good).card :=
      sum_le_sum hwindow
    _ = ∑ h ∈ shifts, (low.filter fun j => move h j ∈ good).card := by
      simpa only [card_filter] using
        (sum_comm (s := low) (t := shifts) (f := fun j h => if move h j ∈ good then 1 else 0))
    _ ≤ ∑ h ∈ shifts, ((low ∩ good).card + ((low.image (move h)) \ low).card) :=
      sum_le_sum column
    _ = _ := by simp [sum_add_distrib]

/-- Integer translates on a finite list of original progression indices. -/
theorem integer_shifts (low good offsets : Finset ℤ) (r : ℕ)
    (hwindow : ∀ j ∈ low, r ≤ (offsets.filter fun h => j + h ∈ good).card) :
    low.card * r ≤ offsets.card * (low ∩ good).card +
      ∑ h ∈ offsets, ((low.image fun j => j + h) \ low).card :=
  card_hits_le_inter_add_leakage low good offsets (fun h j => j + h) r
    (fun _ _ _ _ hij => add_right_cancel hij) hwindow

end GoldbachSubproblems.LowListShiftLeakage
