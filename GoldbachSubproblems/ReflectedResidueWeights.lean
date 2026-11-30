module

public import Mathlib.Tactic

/-!
# Reflection and half of the reduced residue classes

A real weight constant under reflection pairs up the classes that reach a threshold.
For a table of at most four classes this converts a total-mass lower bound into
a half-class certificate. The application uses least nonnegative representatives
for the units modulo 2, 6 and 10. Its hypotheses refer to one common table.
-/

@[expose] public section

namespace GoldbachSubproblems.ReflectedResidueWeights

/-- A table of at most four entries in which each entry has a distinct
equal-weight partner. One entry above the threshold supplies a second.
For tables of size at most two a partner is unnecessary. -/
theorem half_of_total_of_small_reflection {ι : Type*} (classes : Finset ι)
    (weight : ι → ℝ) (threshold : ℝ) (reflect : ι → ι)
    (hsize : classes.card ≤ 4)
    (hpair : 2 < classes.card → ∀ i ∈ classes,
      reflect i ∈ classes ∧ reflect i ≠ i ∧ weight (reflect i) = weight i)
    (hmass : (classes.card : ℝ) * threshold ≤ ∑ i ∈ classes, weight i) :
    classes.card ≤ 2 * (classes.filter fun i => threshold ≤ weight i).card := by
  by_cases hnonempty : classes.Nonempty
  · have hsum : (∑ _i ∈ classes, threshold) ≤ ∑ i ∈ classes, weight i := by
      simpa only [Finset.sum_const, nsmul_eq_mul] using hmass
    obtain ⟨i, hi, hgood⟩ := Finset.exists_le_of_sum_le hnonempty hsum
    have himem : i ∈ classes.filter (fun j => threshold ≤ weight j) :=
      Finset.mem_filter.mpr ⟨hi, hgood⟩
    by_cases hsmall : classes.card ≤ 2
    · have hpos := Finset.card_pos.mpr ⟨i, himem⟩
      omega
    · obtain ⟨hrmem, hne, heq⟩ := hpair (by omega) i hi
      have hr : reflect i ∈ classes.filter (fun j => threshold ≤ weight j) :=
        Finset.mem_filter.mpr ⟨hrmem, heq.symm ▸ hgood⟩
      have htwo := Finset.one_lt_card.mpr ⟨reflect i, hr, i, himem, hne⟩
      omega
  · simp [Finset.not_nonempty_iff_eq_empty.mp hnonempty]

/-- Least nonnegative representatives of the reduced residue classes. -/
def unitResidues (g : ℕ) : Finset ℕ :=
  (Finset.range g).filter fun r => Nat.Coprime r g

/-- If reflection preserves class weights modulo 2, 6 or 10, at least half of
the reduced classes meet any threshold bounded by the average. -/
theorem half_unitResidues_of_reflection (g : ℕ) (hg : g = 2 ∨ g = 6 ∨ g = 10)
    (weight : ℕ → ℝ) (threshold : ℝ)
    (hsym : ∀ r ∈ unitResidues g, weight (g - r) = weight r)
    (hmass : ((unitResidues g).card : ℝ) * threshold ≤ ∑ r ∈ unitResidues g, weight r) :
    (unitResidues g).card ≤
      2 * ((unitResidues g).filter fun r => threshold ≤ weight r).card := by
  apply half_of_total_of_small_reflection (unitResidues g) weight threshold (g - ·) _ _ hmass
  · rcases hg with rfl | rfl | rfl <;> decide
  · intro hmore r hr
    refine ⟨?_, ?_, hsym r hr⟩
    · have hclosed : ∀ i ∈ unitResidues g, g - i ∈ unitResidues g := by
        rcases hg with rfl | rfl | rfl <;> decide
      exact hclosed r hr
    · have hpairs : 2 < (unitResidues g).card → ∀ i ∈ unitResidues g, g - i ≠ i := by
        rcases hg with rfl | rfl | rfl <;> decide
      exact hpairs hmore r hr

end GoldbachSubproblems.ReflectedResidueWeights
