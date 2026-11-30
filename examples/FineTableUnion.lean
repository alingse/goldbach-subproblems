import Mathlib

namespace FineTableUnion

variable {ι α : Type*} [DecidableEq α]
variable {indices : Finset ι} {table : ι → Finset α} {core : Finset α}

/-- A shared row occurs in every table. Every other row occurs at most once. -/
theorem sum_tables_sub_union (weight : α → ℝ) (hne : indices.Nonempty)
    (hcore : ∀ i ∈ indices, core ⊆ table i)
    (hoverlap : ∀ i ∈ indices, ∀ j ∈ indices, i ≠ j → table i ∩ table j ⊆ core) :
    (∑ i ∈ indices, ∑ x ∈ table i, weight x) -
      (∑ x ∈ indices.biUnion table, weight x) =
        ((indices.card : ℝ) - 1) * ∑ x ∈ core, weight x := by
  classical
  let rest := fun i => table i \ core
  have hdisj : Set.PairwiseDisjoint (↑indices) rest := by
    intro i hi j hj hij
    apply Finset.disjoint_left.mpr
    intro x hx hy
    obtain ⟨hxi, hxc⟩ := Finset.mem_sdiff.mp hx
    exact hxc (hoverlap i hi j hj hij (Finset.mem_inter.mpr ⟨hxi, (Finset.mem_sdiff.mp hy).1⟩))
  have hsum (i) (hi : i ∈ indices) :
      (∑ x ∈ table i, weight x) = (∑ x ∈ rest i, weight x) + ∑ x ∈ core, weight x :=
    (Finset.sum_sdiff (hcore i hi)).symm
  have hbig : indices.biUnion rest = indices.biUnion table \ core := by
    ext x
    simp only [rest, Finset.mem_biUnion, Finset.mem_sdiff]
    grind
  have hsub : core ⊆ indices.biUnion table := by
    obtain ⟨i, hi⟩ := hne
    exact (hcore i hi).trans (Finset.subset_biUnion_of_mem table hi)
  have hunion := Finset.sum_sdiff (f := weight) hsub
  rw [← hbig, Finset.sum_biUnion hdisj] at hunion
  rw [Finset.sum_congr rfl hsum, Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul,
    ← hunion]
  ring

/-- Independent lower bounds on the tables and an upper bound on their union
give a certified lower bound on the common rows. -/
theorem lower_bound (weight : α → ℝ) (hcount : 2 ≤ indices.card)
    (hcore : ∀ i ∈ indices, core ⊆ table i)
    (hoverlap : ∀ i ∈ indices, ∀ j ∈ indices, i ≠ j → table i ∩ table j ⊆ core)
    (lower : ι → ℝ) (upper : ℝ)
    (hlower : ∀ i ∈ indices, lower i ≤ ∑ x ∈ table i, weight x)
    (hupper : (∑ x ∈ indices.biUnion table, weight x) ≤ upper) :
    ((∑ i ∈ indices, lower i) - upper) / ((indices.card : ℝ) - 1) ≤
      ∑ x ∈ core, weight x := by
  have hpos : 0 < (indices.card : ℝ) - 1 := by
    apply sub_pos.mpr
    exact_mod_cast (show 1 < indices.card by omega)
  apply (div_le_iff₀ hpos).mpr
  rw [mul_comm, ← sum_tables_sub_union weight (Finset.card_pos.mp (by omega)) hcore hoverlap]
  exact sub_le_sub (Finset.sum_le_sum hlower) hupper

#print axioms sum_tables_sub_union
#print axioms lower_bound

end FineTableUnion
