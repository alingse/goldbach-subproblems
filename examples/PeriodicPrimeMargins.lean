import Mathlib.Data.Finset.Card

/-! Counts of prime labels in one finite residue class with one fixed prime axis. -/

namespace PeriodicPrimeMargins

variable {α : Type*} [DecidableEq α] {cell known unknown : Finset α} {n : ℕ}

/-- Every placement pays at least the excess above the cell capacity. -/
theorem overlap_lower_bound (hk : known ⊆ cell) (hu : unknown ⊆ cell) :
    unknown.card + known.card - cell.card ≤ (unknown ∩ known).card := by
  have hcap := Finset.card_le_card (Finset.union_subset hu hk)
  have hsum := Finset.card_union_add_card_inter unknown known
  omega

/-- All unknown labels can avoid the fixed labels when their combined count fits. -/
theorem exists_disjoint_placement (hk : known ⊆ cell) (h : n + known.card ≤ cell.card) :
    ∃ unknown ⊆ cell, unknown.card = n ∧ Disjoint unknown known := by
  have hfit : n ≤ (cell \ known).card := by
    rw [Finset.card_sdiff_of_subset hk]
    omega
  obtain ⟨s, hs, hsize⟩ := Finset.exists_subset_card_eq hfit
  exact ⟨s, hs.trans Finset.sdiff_subset, hsize, Finset.sdiff_disjoint.mono_left hs⟩

/-- The excess lower bound is attained for every feasible population.
Natural subtraction represents the positive part of the excess. -/
theorem exists_minimum_overlap (hk : known ⊆ cell) (hn : n ≤ cell.card) :
    ∃ unknown ⊆ cell, unknown.card = n ∧
      (unknown ∩ known).card = n + known.card - cell.card := by
  by_cases hfit : n + known.card ≤ cell.card
  · obtain ⟨s, hs, hsize, hd⟩ := exists_disjoint_placement hk hfit
    exact ⟨s, hs, hsize, by simp [Finset.disjoint_iff_inter_eq_empty.mp hd,
      Nat.sub_eq_zero_of_le hfit]⟩
  · have hsurplus : n + known.card - cell.card ≤ known.card := by omega
    obtain ⟨s, hs, hsize⟩ := Finset.exists_subset_card_eq hsurplus
    refine ⟨(cell \ known) ∪ s, Finset.union_subset Finset.sdiff_subset (hs.trans hk), ?_, ?_⟩
    · have hd : Disjoint (cell \ known) s := Finset.sdiff_disjoint.mono_right hs
      rw [Finset.card_union_of_disjoint hd, Finset.card_sdiff_of_subset hk, hsize]
      have hcap := Finset.card_le_card hk
      omega
    · have hinter : ((cell \ known) ∪ s) ∩ known = s := by
        ext x
        simp only [Finset.mem_inter, Finset.mem_union, Finset.mem_sdiff]
        exact ⟨fun ⟨hx, hkx⟩ => hx.resolve_left (fun h => h.2 hkx),
          fun hx => ⟨Or.inr hx, hs hx⟩⟩
      rw [hinter, hsize]

end PeriodicPrimeMargins
