module

public import Mathlib.Tactic

@[expose] public section

namespace GoldbachSessionG

/-- Use modular subtraction via adding n and reducing the base first. -/
def hit (b n : ℕ) : ℕ :=
  Nat.gcd n (b ^ n % n + n - b % n)

theorem split_Fermat_example :
    1679 + 2417 = (4096 : ℕ) ∧ 1679 + 2419 = (4098 : ℕ) ∧
    Nat.Prime 23 ∧ Nat.Prime 73 ∧ Nat.Prime 2417 ∧
    1679 = (23 : ℕ) * 73 ∧ 2419 = (41 : ℕ) * 59 ∧
    hit 1312 1679 = 23 ∧ hit 1315 1679 = 73 ∧
    hit 1312 2417 = 2417 ∧ hit 1315 2417 = 2417 ∧
    hit 1312 2419 = 41 ∧ hit 1315 2419 = 1 := by
  decide +kernel

#print axioms split_Fermat_example
end GoldbachSessionG
