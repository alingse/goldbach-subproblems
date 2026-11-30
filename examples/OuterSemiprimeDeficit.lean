import Mathlib

namespace Goldbach.OuterSemiprimeDeficit

/-- A lower bound on the semiprime cost turns an independent signed observation
    into a lower bound on the prime part of the same table. -/
theorem prime_floor (p s t z u c : ℝ) (hp : 0 ≤ p) (ht : 0 ≤ t)
    (hc : c + 0.22965 ≤ 0.970) (hz : z = c * p - s - t)
    (hs : 0.15771 * u ≤ s + 0.22965 * p) :
    z + 0.15771 * u ≤ 0.970 * p := by
  have h := mul_le_mul_of_nonneg_right hc hp
  linarith

/-- Two lists of at most 34 exceptions in the same 100 cells leave 32 common cells. -/
theorem joint_cells (a b : Finset (Fin 100)) (ha : a.card ≤ 34) (hb : b.card ≤ 34) :
    32 ≤ ((Finset.univ : Finset (Fin 100)) \ (a ∪ b)).card := by
  rw [Finset.card_sdiff_of_subset (Finset.subset_univ _)]
  have h := Finset.card_union_le a b
  simp only [Finset.card_univ, Fintype.card_fin]
  omega

/-- Two losses bounded by the same cap retain their joint product
    after charging the two deficits from that cap. -/
theorem clipped_product_floor (k u v : ℝ) (hu : u ≤ k) (hv : v ≤ k) :
    k ^ 2 - k * ((k - u) + (k - v)) ≤ u * v := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hu) (sub_nonneg.mpr hv)]

end Goldbach.OuterSemiprimeDeficit
