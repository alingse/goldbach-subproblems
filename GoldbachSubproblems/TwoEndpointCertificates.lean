module

public import Mathlib.Analysis.Complex.Basic
public import Mathlib.Analysis.Real.Pi.Bounds
public import Mathlib.Tactic

/-!
# Certificates for the two-endpoint estimates

These lemmas retain the statements and namespaces of three research notes. The prime
distribution estimates used to instantiate their hypotheses are separate analytic inputs.
-/

@[expose] public section

/-!
## Common residue classes at two exterior targets

I, `CommonHalfShift.lean`, report 0913. The sign average, discrepancy charge and finite
count of classes are the three steps used after the distribution estimates for the two
targets have been supplied. In the application the two targets share the same set of
good residue classes for a selected shift.
-/

namespace CommonHalfShift

/-- Sum over the two sign choices at each class, starting with offset z. -/
noncomputable def signedEnergy : List ℂ → ℂ → ℝ
  | [], z => Complex.normSq z
  | x :: xs, z => signedEnergy xs (z + x) + signedEnergy xs (z - x)

theorem signed_energy_identity (xs : List ℂ) (z : ℂ) :
    signedEnergy xs z =
      2 ^ xs.length * (Complex.normSq z + (xs.map Complex.normSq).sum) := by
  induction xs generalizing z with
  | nil => simp [signedEnergy]
  | cons x xs ih =>
    simp only [signedEnergy, ih, List.length_cons, List.map_cons, List.sum_cons,
      pow_succ, Complex.normSq_add, Complex.normSq_sub]
    ring

/-- A small observed prime weight forces a discrepancy in the von Mangoldt table. -/
theorem low_prime_weight {scale model observed primeWeight : ℝ}
    (hs : 0 ≤ scale) (hm : scale / 50 ≤ model)
    (hpow : observed - primeWeight ≤ scale / 200)
    (hlow : primeWeight < scale / 1000) :
    scale / 100 ≤ |observed - model| := by
  have h : scale / 100 ≤ -(observed - model) := by linarith
  exact h.trans (neg_le_abs _)

/-- Each class outside the intersection pays at one of the two endpoints. -/
theorem common_half_charge {α : Type*} [DecidableEq α] (units good : Finset α)
    (hsub : good ⊆ units) (hfew : good.card < (units.card + 1) / 2)
    (cost : ℝ) (hc : 0 ≤ cost) (left right : α → ℝ)
    (hpos : ∀ b ∈ units, 0 ≤ left b + right b)
    (hpay : ∀ b ∈ units \ good, cost ≤ left b + right b) :
    (units.card : ℝ) * cost ≤ 2 * ∑ b ∈ units, (left b + right b) := by
  have hcards := Finset.card_sdiff_add_card_eq_card hsub
  have hhalf : units.card ≤ 2 * (units \ good).card := by omega
  have hreal : (units.card : ℝ) ≤ 2 * ((units \ good).card : ℝ) := by exact_mod_cast hhalf
  have hbound : ((units \ good).card : ℝ) * cost ≤ ∑ b ∈ units, (left b + right b) := by
    calc
      _ = ∑ _b ∈ units \ good, cost := by simp
      _ ≤ ∑ b ∈ units \ good, (left b + right b) := Finset.sum_le_sum hpay
      _ ≤ ∑ b ∈ units, (left b + right b) :=
        Finset.sum_le_sum_of_subset_of_nonneg Finset.sdiff_subset (fun b hb _ => hpos b hb)
  linarith [mul_le_mul_of_nonneg_right hreal hc]

end CommonHalfShift

/-!
## Negative mass in the phase band of half-width 1/32

A, `TwoShiftCommonBandBudget.lean`, report 0952, combining the analytic bounds of B and J.
The absolute mass, signed mass and negative mass must all come from the same integrand
on the same band. The independent lower bound on the contribution outside it remains open.
-/

namespace GoldbachTwoShift

/-- Upper bound for the integral of `1 + cos (2πθ)` over the phase band of
half-width `1/32` centered at `1/2`, expressed by its exact coefficient. -/
theorem commonBand_phase_coefficient_le :
    (1 / 16 : ℝ) - Real.sin (Real.pi / 16) / Real.pi ≤ 1 / 2400 := by
  have hpi : Real.pi ^ 2 ≤ 10 := calc
    Real.pi ^ 2 ≤ (3.15 : ℝ) ^ 2 :=
      pow_le_pow_left₀ Real.pi_pos.le Real.pi_lt_d2.le 2
    _ ≤ 10 := by norm_num
  have hs : (1 / 16 - 1 / 2400 : ℝ) ≤ Real.sin (Real.pi / 16) / Real.pi := by
    apply (le_div_iff₀ Real.pi_pos).2
    nlinarith only [Real.sin_ge_sub_cube (show 0 ≤ Real.pi / 16 by positivity),
      mul_nonneg Real.pi_pos.le (sub_nonneg.mpr hpi), Real.pi_pos]
  linarith only [hs]

/-- Combining the absolute cap and the lower bound on the signed band mass
leaves strict room below one sixteenth of the main term. -/
theorem commonBand_half_sum_lt :
    ((15625 / 125748 : ℝ) + (1 / 16 - Real.sin (Real.pi / 16) / Real.pi)) / 2 <
      1 / 16 := by
  linarith only [commonBand_phase_coefficient_le]

/-- The cap and net must refer to the same integrand on the same phase band. -/
theorem commonBand_negative_lt_sixteenth {M neg cap net : ℝ} (hM : 0 < M)
    (hneg : 2 * neg ≤ cap - net) (hcap : cap ≤ (15625 / 125748) * M)
    (hnet : -(1 / 16 - Real.sin (Real.pi / 16) / Real.pi) * M ≤ net) :
    neg < M / 16 := by
  have hbudget := mul_lt_mul_of_pos_right commonBand_half_sum_lt hM
  linarith only [hneg, hcap, hnet, hbudget]

end GoldbachTwoShift

/-!
## Prime pairs after a signed semiprime correction

H, `RoughChenFactors.lean`, report 0524. Each quantity is in units of the same endpoint
scale. In the application the shift is two and the lower target is 2 modulo 6. The
one-endpoint implication takes the sieve estimates as hypotheses. The proposed upper
bound on the sum of the two semiprime corrections is a separate estimate.
-/

namespace RoughChenFactors

/-- Conditional conversion on one weak single-visible branch, in units of U_T. -/
theorem weak_branch_transfer
    (primes selected singleCount singleWeight ratio contrast : ℝ)
    (hall : (73497:ℝ)/100000 < primes + selected + singleCount)
    (hcount : singleCount ≤ 2 * singleWeight)
    (hratio : ratio ≤ (719:ℝ)/1000) (hweight : 0 ≤ singleWeight)
    (hweak : singleWeight ≤ (2:ℝ)/100)
    (heq : contrast = selected - ratio * singleWeight) :
    (68059:ℝ)/100000 - contrast < primes := by
  have hprod := mul_le_mul_of_nonneg_right hratio hweight
  linarith

end RoughChenFactors
