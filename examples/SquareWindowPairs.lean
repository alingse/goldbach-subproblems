import Mathlib

/-! I. Finite equalities for the two square translates and a shared endpoint budget. -/
namespace SquareWindowPairs

theorem expand_three (m a b c u v w : ℤ) :
    (m+a)^2 + u + ((m+b)^2 + v) + ((m+c)^2 + w) =
      3*m^2 + (2*m)*(a+b+c) + (a^2+b^2+c^2+u+v+w) := by ring

theorem recover_linear {k a b u v : ℕ} (hu : u < k) (hv : v < k)
    (h : k*a + u = k*b + v) : a = b := by
  have hk : 0 < k := by omega
  have he := congrArg (fun t : ℕ => t / k) h
  simpa [Nat.mul_add_div hk, Nat.div_eq_of_lt hu, Nat.div_eq_of_lt hv] using he

theorem norm_identity (a b c : ℤ) :
    3*(a^2+b^2+c^2) - (a+b+c)^2 =
      2*((a-c)^2 - (a-c)*(b-c) + (b-c)^2) := by ring

theorem recover_triple {a b c x y z : ℤ} (hs : a+b+c = x+y+z)
    (hx : a-c = x-z) (hy : b-c = y-z) : a = x ∧ b = y ∧ c = z := by omega

theorem shared_budget {singles doubles cap : ℕ} (h : singles + 2*doubles ≤ cap) :
    doubles ≤ cap/2 := by omega

#print axioms expand_three
#print axioms recover_linear
#print axioms norm_identity
#print axioms recover_triple
#print axioms shared_budget

end SquareWindowPairs
