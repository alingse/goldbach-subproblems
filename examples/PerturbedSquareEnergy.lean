import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Int.Interval
import Mathlib.Tactic

namespace PerturbedSquareEnergy

variable {ι : Type*}

/-- Number of ordered pairs of indices with the indicated signed difference. -/
def diffCount (I : Finset ι) (a : ι → ℤ) (t : ℤ) : ℕ :=
  ((I ×ˢ I).filter fun ij => a ij.1 - a ij.2 = t).card

/-- Each perturbed nonzero difference comes from a nonzero original difference in
the closed interval of radius `D`. The shifts may depend arbitrarily on the index. -/
theorem diffCount_perturb_le_sum (I : Finset ι) (a w : ι → ℤ)
    (ha : Set.InjOn a (I : Set ι)) (D : ℕ)
    (hw : ∀ i ∈ I, 0 ≤ w i ∧ w i ≤ D) {t : ℤ} (ht : t ≠ 0) :
    diffCount I (fun i => a i + w i) t ≤
      ∑ s ∈ (Finset.Icc (t - D) (t + D)).erase 0, diffCount I a s := by
  unfold diffCount
  rw [Finset.sum_card_fiberwise_eq_card_filter]
  apply Finset.card_le_card
  intro ij hij
  obtain ⟨hpair, hdiff⟩ := Finset.mem_filter.mp hij
  obtain ⟨hi, hj⟩ := Finset.mem_product.mp hpair
  obtain ⟨hwi, hwi'⟩ := hw ij.1 hi
  obtain ⟨hwj, hwj'⟩ := hw ij.2 hj
  change a ij.1 + w ij.1 - (a ij.2 + w ij.2) = t at hdiff
  apply Finset.mem_filter.mpr
  refine ⟨hpair, Finset.mem_erase.mpr ⟨?_, Finset.mem_Icc.mpr ⟨?_, ?_⟩⟩⟩
  · intro hz
    have heq : ij.1 = ij.2 := ha hi hj (sub_eq_zero.mp hz)
    simp [heq] at hdiff
    exact ht hdiff.symm
  · omega
  · omega

/-- A common upper bound on the original nonzero fibers in the window costs
at most a factor of `2 * D + 1` under arbitrary one-sided shifts. -/
theorem diffCount_perturb_le_mul (I : Finset ι) (a w : ι → ℤ)
    (ha : Set.InjOn a (I : Set ι)) (D K : ℕ)
    (hw : ∀ i ∈ I, 0 ≤ w i ∧ w i ≤ D) {t : ℤ} (ht : t ≠ 0)
    (hK : ∀ s ∈ (Finset.Icc (t - D) (t + D)).erase 0, diffCount I a s ≤ K) :
    diffCount I (fun i => a i + w i) t ≤ (2 * D + 1) * K := by
  apply (diffCount_perturb_le_sum I a w ha D hw ht).trans
  calc
    _ ≤ ∑ _s ∈ (Finset.Icc (t - D) (t + D)).erase 0, K := Finset.sum_le_sum hK
    _ = ((Finset.Icc (t - D) (t + D)).erase 0).card * K := by simp
    _ ≤ (Finset.Icc (t - D) (t + D)).card * K :=
      Nat.mul_le_mul_right K Finset.card_erase_le
    _ = (2 * D + 1) * K := by
      rw [Int.card_Icc]
      congr 1
      omega

end PerturbedSquareEnergy
