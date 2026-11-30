import Mathlib.Data.Nat.GCD.Basic

namespace Goldbach.IsolatedBoundaryShift

/-- The strip of width `w ^ 11` above `w ^ 12` lies below the next twelfth power. -/
theorem lt_next_twelfth_power {w d : ℕ} (hd : d ≤ w ^ 11) :
    w ^ 12 + d < (w + 1) ^ 12 := by
  calc
    w ^ 12 + d ≤ w ^ 12 + w ^ 11 := Nat.add_le_add_left hd _
    _ = w ^ 11 * (w + 1) := by rw [Nat.mul_add, Nat.mul_one, ← pow_succ]
    _ < (w + 1) ^ 11 * (w + 1) :=
      Nat.mul_lt_mul_of_pos_right (Nat.pow_lt_pow_left (Nat.lt_succ_self w) (by decide))
        (Nat.succ_pos w)
    _ = (w + 1) ^ 12 := (pow_succ (w + 1) 11).symm

/-- Along the multiples of `w` in the strip of width `w ^ 11`, `w` is the largest
shift satisfying the power bound and the only positive one with gcd `w`. -/
theorem boundary_shift {N w j : ℕ} (_hw : 2 ≤ w) (hN : N = w ^ 12 + j * w)
    (hj : j * w ≤ w ^ 11) :
    w ^ 12 ≤ N ∧ N.gcd w = w ∧
      (∀ t : ℕ, t ^ 12 ≤ N → t ≤ w) ∧
      (∀ t : ℕ, 0 < t → t ^ 12 ≤ N → N.gcd t = w → t = w) := by
  subst N
  have hnext := lt_next_twelfth_power hj
  have hmax (t : ℕ) (ht : t ^ 12 ≤ w ^ 12 + j * w) : t ≤ w := by
    apply Nat.le_of_not_gt
    intro h
    exact (Nat.not_lt_of_ge (Nat.pow_le_pow_left h 12)) (Nat.lt_of_le_of_lt ht hnext)
  refine ⟨Nat.le_add_right _ _, Nat.gcd_eq_right ?_, hmax, ?_⟩
  · exact Nat.dvd_add (dvd_pow_self w (by decide)) (dvd_mul_left w j)
  · intro t ht hpow hgcd
    exact Nat.le_antisymm (hmax t hpow)
      (Nat.le_of_dvd ht (hgcd ▸ Nat.gcd_dvd_right (w ^ 12 + j * w) t))

end Goldbach.IsolatedBoundaryShift
