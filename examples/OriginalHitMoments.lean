import Mathlib.Tactic

namespace OriginalHitMoments

/-- The common short-window mean remaining on origins with enough rows. -/
theorem retained_coverage {coverage first second : ℝ}
    (hc : 0 ≤ coverage) (hfirst : 1/3 - 1/25 ≤ first)
    (hsecond : second ≤ 1/3 + (768/11)/9) (hcs : first^2 ≤ coverage * second) :
    (5324/500625 : ℝ) ≤ coverage := by
  have h := mul_le_mul_of_nonneg_left hsecond hc
  have hs : ((1/3 - 1/25 : ℝ))^2 ≤ first^2 :=
    pow_le_pow_left₀ (by norm_num) hfirst 2
  nlinarith

theorem member_fraction_budget :
    (103/10000 : ℚ) + (1 - 103/10000)/4000 < 5324/500625 := by norm_num

theorem disjoint_group_budget :
    (2/380000 : ℚ) < (9/10)*(2/4)*(1/25)*(7/25600)*(39/32) := by norm_num

theorem quadratic_hit (n : ℕ) :
    48*(n:ℤ) - (n:ℤ)*(n-1 : ℤ) ≤ (if n = 0 then 0 else 600) ∧
    48*(n:ℤ) - (n:ℤ)*(n-1 : ℤ) ≤ 48*(n:ℤ) := by
  by_cases hz : n = 0
  · simp [hz]
  rw [ite_eq_right hz]
  have hn : 1 ≤ (n:ℤ) := by omega
  have hp : 0 ≤ ((n:ℤ)-24)*((n:ℤ)-25) := by
    by_cases h : (n:ℤ) ≤ 24
    · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
    · exact mul_nonneg (by omega) (by omega)
  constructor <;> nlinarith [mul_nonneg (by omega : 0 ≤ (n:ℤ)) (by omega : 0 ≤ (n:ℤ)-1)]

theorem quadratic_population_budget :
    (34/2475 : ℚ) = (48/3 - 256/33)/600 ∧
    (34/2475 - 1/100 : ℚ)/(1-1/100) = 37/9801 ∧
    (103/10000 : ℚ) + (1-103/10000)/300 < 34/2475 ∧
    (48 : ℚ)/(600*25) < 1/100 := by norm_num

end OriginalHitMoments

#print axioms OriginalHitMoments.retained_coverage
#print axioms OriginalHitMoments.member_fraction_budget
#print axioms OriginalHitMoments.disjoint_group_budget
#print axioms OriginalHitMoments.quadratic_hit
#print axioms OriginalHitMoments.quadratic_population_budget
