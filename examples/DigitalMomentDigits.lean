import Mathlib.Data.Nat.Digits.Lemmas
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.NormNum

namespace DigitalMomentDigits

/-- Equal hexadecimal sums have the same coefficients, including padded high zeros. -/
theorem digits_eq_of_weighted_sum_eq {a b : List ℕ} (hlen : a.length = b.length)
    (ha : ∀ d ∈ a, d < 16) (hb : ∀ d ∈ b, d < 16)
    (hsum : (a.mapIdx fun i d => d * 16 ^ i).sum =
      (b.mapIdx fun i d => d * 16 ^ i).sum) : a = b := by
  apply Nat.ofDigits_inj_of_len_eq (b := 16) (by decide) hlen ha hb
  simpa only [Nat.ofDigits_eq_sum_mapIdx] using hsum

/-- The strict rational budget for moment order 15 and exponent 1/8. -/
theorem moment_fifteen_budget :
    (16 : ℚ) ^ 5 < (4 ^ 15 / (Nat.choose 30 15 : ℚ)) ^ 8 := by
  rw [Nat.choose_eq_factorial_div_factorial (show 15 ≤ 30 by decide)]
  norm_num [Nat.factorial]

/-- Mass of the multiples of 16 in the binomial distribution of order 256. -/
theorem moment_128_residue_bound :
    (((∑ j ∈ Finset.range 17, Nat.choose 256 (16 * j) : ℕ) : ℚ) / 4 ^ 128) <
      65 / 1024 := by
  have hsum : (∑ j ∈ Finset.range 17, Nat.choose 256 (16 * j)) =
      ∑ j ∈ Finset.range 17, Nat.factorial 256 /
        (Nat.factorial (16 * j) * Nat.factorial (256 - 16 * j)) := by
    apply Finset.sum_congr rfl
    intro j hj
    apply Nat.choose_eq_factorial_div_factorial
    have h : j ≤ 16 := Nat.le_of_lt_succ (Finset.mem_range.mp hj)
    exact Nat.le_trans (Nat.mul_le_mul_left 16 h) (by decide)
  rw [hsum]
  decide +kernel

end DigitalMomentDigits
