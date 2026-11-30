import Mathlib.Tactic

/-!
Researcher A's finite counting lemma for the twelfth-power windows
(30 November 2026). The analytic estimates and the Goldbach application are
given separately in `notes/twelfth-power-windows.md`.
-/

namespace PerturbedPowerMoment

variable {ι : Type*}

/-- Number of ordered pairs at signed difference `t`, retaining all multiplicities. -/
def diffCount (I : Finset ι) (a : ι → ℤ) (t : ℤ) : ℕ :=
  ((I ×ˢ I).filter fun ij => a ij.1 - a ij.2 = t).card

private theorem collisions_by_value (I : Finset ι) (a b : ι → ℤ) (S : Finset ℤ)
    (ha : ∀ i ∈ I, a i ∈ S) :
    ((I ×ˢ I).filter fun ij => a ij.1 = b ij.2).card =
      ∑ z ∈ S, (I.filter fun i => a i = z).card * (I.filter fun i => b i = z).card := by
  classical
  let pairs := (I ×ˢ I).filter fun ij => a ij.1 = b ij.2
  have hmap : (pairs : Set (ι × ι)).MapsTo (fun ij => a ij.1) S := by
    intro ij hij
    exact ha _ (Finset.mem_product.mp (Finset.mem_filter.mp hij).1).1
  rw [Finset.card_eq_sum_card_fiberwise hmap]
  apply Finset.sum_congr rfl
  intro z _
  rw [← Finset.card_product]
  congr 1
  ext ij
  simp [pairs]
  aesop

/-- The zero difference maximizes the count, including for noninjective frequencies. -/
theorem diffCount_le_zero (I : Finset ι) (a : ι → ℤ) (t : ℤ) :
    diffCount I a t ≤ diffCount I a 0 := by
  classical
  let b := fun i => a i + t
  let S := I.image a ∪ I.image b
  have ha : ∀ i ∈ I, a i ∈ S := fun _ hi => Finset.mem_union_left _ (Finset.mem_image_of_mem _ hi)
  have hb : ∀ i ∈ I, b i ∈ S := fun _ hi => Finset.mem_union_right _ (Finset.mem_image_of_mem _ hi)
  have h :
      2 * ((I ×ˢ I).filter fun ij => a ij.1 = b ij.2).card ≤
        ((I ×ˢ I).filter fun ij => a ij.1 = a ij.2).card +
        ((I ×ˢ I).filter fun ij => b ij.1 = b ij.2).card := by
    rw [collisions_by_value I a b S ha, collisions_by_value I a a S ha,
      collisions_by_value I b b S hb, Finset.mul_sum, ← Finset.sum_add_distrib]
    apply Finset.sum_le_sum
    intro z _
    simpa only [pow_two, mul_assoc] using
      two_mul_le_add_sq (I.filter fun i => a i = z).card (I.filter fun i => b i = z).card
  simp [b, two_mul] at h
  simp [diffCount, sub_eq_iff_eq_add']
  omega

/-- The frequency attached to an ordered `s`-tuple. -/
def tupleSum {s : ℕ} (a : ι → ℤ) (u : Fin s → ι) : ℤ := ∑ i, a (u i)

/-- After the perturbation, equal sums of two ordered tuples come from original
differences in the integer interval of radius `s * D`. -/
theorem perturbed_le_window {s : ℕ} (I : Finset (Fin s → ι)) (a w : ι → ℤ) (D : ℕ)
    (hw : ∀ u ∈ I, ∀ i, 0 ≤ w (u i) ∧ w (u i) ≤ D) :
    diffCount I (tupleSum (fun i => a i + w i)) 0 ≤
      ∑ t ∈ Finset.Icc (-(s * D : ℤ)) (s * D), diffCount I (tupleSum a) t := by
  have hb (u) (hu : u ∈ I) : 0 ≤ tupleSum w u ∧ tupleSum w u ≤ (s * D : ℤ) := by
    refine ⟨Finset.sum_nonneg (fun i _ => (hw u hu i).1), ?_⟩
    calc
      _ ≤ ∑ _i : Fin s, (D : ℤ) := Finset.sum_le_sum fun i _ => (hw u hu i).2
      _ = _ := by simp
  unfold diffCount
  rw [Finset.sum_card_fiberwise_eq_card_filter]
  apply Finset.card_le_card
  intro uv huv
  obtain ⟨hpair, heq⟩ := Finset.mem_filter.mp huv
  obtain ⟨hu, hv⟩ := Finset.mem_product.mp hpair
  obtain ⟨hu₀, huD⟩ := hb _ hu
  obtain ⟨hv₀, hvD⟩ := hb _ hv
  simp only [tupleSum, Finset.sum_add_distrib] at heq
  change tupleSum a uv.1 + tupleSum w uv.1 - (tupleSum a uv.2 + tupleSum w uv.2) = 0 at heq
  exact Finset.mem_filter.mpr ⟨hpair, Finset.mem_Icc.mpr ⟨by omega, by omega⟩⟩

/-- The number of equal sums after arbitrary coordinatewise perturbations is
at most `2 * s * D + 1` times the original number. -/
theorem perturbed_le_mul_zero {s : ℕ} (I : Finset (Fin s → ι)) (a w : ι → ℤ) (D : ℕ)
    (hw : ∀ u ∈ I, ∀ i, 0 ≤ w (u i) ∧ w (u i) ≤ D) :
    diffCount I (tupleSum (fun i => a i + w i)) 0 ≤
      (2 * s * D + 1) * diffCount I (tupleSum a) 0 := by
  apply (perturbed_le_window I a w D hw).trans
  calc
    _ ≤ ∑ _t ∈ Finset.Icc (-(s * D : ℤ)) (s * D), diffCount I (tupleSum a) 0 :=
      Finset.sum_le_sum fun t _ => diffCount_le_zero I (tupleSum a) t
    _ = (2 * s * D + 1) * diffCount I (tupleSum a) 0 := by
      simp only [Finset.sum_const, nsmul_eq_mul, Int.card_Icc]
      congr 1
      rw [← Nat.cast_mul, Nat.mul_assoc]
      generalize s * D = m
      change ((m : ℤ) + 1 - -m).toNat = 2 * m + 1
      omega

end PerturbedPowerMoment
