module

public import Mathlib.Analysis.Complex.ExponentialBounds
public import Mathlib.Tactic

/-!
# Weighted prime rows and disjoint recovery

C's reflection identity compares the two complements of the same first summand using
the same weight on each row. G combines cutoff inequalities at one specified endpoint.
J counts two disjoint subsets of a single table and converts an independently proved
quarter-root band estimate at that endpoint to a bound on its prime-pair weight.
-/

@[expose] public section

namespace TwoShiftPrimeReflection

/-- For a prime first summand only the signs on the two complements vary. -/
theorem two_complement_count {ι : Type*} (s : Finset ι) (w : ι → ℝ)
    (b c : ι → ℤ) (hb : ∀ x ∈ s, b x = -1 ∨ b x = 1)
    (hc : ∀ x ∈ s, c x = -1 ∨ c x = 1) :
    (∑ x ∈ s, if b x = -1 then w x else 0) +
      (∑ x ∈ s, if c x = -1 then w x else 0) =
    (∑ x ∈ s, if b x ≠ c x then w x else 0) +
      2 * (∑ x ∈ s, if b x = -1 ∧ c x = -1 then w x else 0) := by
  rw [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro x hx
  rcases hb x hx with h | h <;> rcases hc x hx with k | k <;> simp [h, k, two_mul]

end TwoShiftPrimeReflection

namespace SmallBandLocation

/-- Transport one endpoint's candidate lower bounds through a finite positive sum. -/
theorem cutoffs {ι : Type*} (cuts : Finset ι) (weight below floor : ι → ℝ)
    (m j : ℝ) (pos : ∀ i ∈ cuts, 0 ≤ weight i)
    (rows : ∀ i ∈ cuts, below i + floor i ≤ m)
    (layer : j ≤ ∑ i ∈ cuts, weight i * below i) :
    j + ∑ i ∈ cuts, weight i * floor i ≤ (∑ i ∈ cuts, weight i) * m := by
  calc
    _ ≤ (∑ i ∈ cuts, weight i * below i) + ∑ i ∈ cuts, weight i * floor i :=
      add_le_add layer (le_refl _)
    _ = ∑ i ∈ cuts, weight i * (below i + floor i) := by
      simp only [mul_add, Finset.sum_add_distrib]
    _ ≤ ∑ i ∈ cuts, weight i * m :=
      Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (rows i hi) (pos i hi)
    _ = _ := by rw [Finset.sum_mul]

end SmallBandLocation

namespace RoughBandRecovery

variable {ι : Type*} [DecidableEq ι]

/-- The prime-first bad rows and recoverable composite-first rows occupy
disjoint parts of the same conversion table. Each recovered row counts once. -/
theorem disjoint_recovery (bad recovered survivors : Finset ι)
    (hdis : Disjoint bad recovered) (hbad : bad ⊆ survivors) (hrec : recovered ⊆ survivors)
    {U p s d floor budget mass sieveError bandError : ℝ} (hU : 0 < U)
    (hrough : floor + budget ≤ p + s + bad.card / U)
    (hconversion : survivors.card / U ≤ budget + sieveError)
    (hband : d + s ≤ mass + bandError) :
    d + recovered.card / U - mass + floor - (sieveError + bandError) ≤ p := by
  have hcard := Finset.card_le_card (Finset.union_subset hbad hrec)
  rw [Finset.card_union_of_disjoint hdis] at hcard
  have hreal : (bad.card : ℝ) + recovered.card ≤ survivors.card := by exact_mod_cast hcard
  have hscaled := div_le_div_of_nonneg_right hreal hU.le
  rw [add_div] at hscaled
  linarith only [hrough, hconversion, hband, hscaled]

/-- For the quarter-root band, γ = log 3. The analytic bounds enter as
hypotheses. The final comparison allows a positive combined error. -/
theorem quarter_root_gate {k d q floor p ratio error ratioError : ℝ}
    (hk : k ≤ 4 / (1 - 0.000001)^2)
    (hfloor : 0.22681 ≤ floor) (hgate : 4.16769 ≤ d + q)
    (hrecovery : d + q - k * Real.log 3 + floor - error ≤ p)
    (hratio : 0.325 * p - ratioError ≤ ratio)
    (herrors : 0.325 * error + ratioError ≤ 0.0000025) :
    0.000042 - error < p ∧ 1 / 90000 < ratio := by
  have hmass : k * Real.log 3 < 4.394458 := calc
    _ ≤ (4 / (1 - 0.000001)^2) * Real.log 3 :=
      mul_le_mul_of_nonneg_right hk (Real.log_nonneg (by norm_num))
    _ < (4 / (1 - 0.000001)^2) * 1.0986122888 :=
      mul_lt_mul_of_pos_left Real.log_three_lt_d9 (by norm_num)
    _ < _ := by norm_num
  constructor <;> linarith only [hmass, hfloor, hgate, hrecovery, hratio, herrors]

end RoughBandRecovery
