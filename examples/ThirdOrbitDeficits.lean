import Mathlib.Tactic

namespace ThirdOrbitDeficits

/-- The three translates project the square onto the frequency class 2 modulo 3. -/
theorem project_lower_square {R : Type*} [CommRing R] (w a b : R)
    (hw : w^2 + w + 1 = 0) :
    (a+b)^2 + w*(w*a+w^2*b)^2 + w^2*(w^2*a+w*b)^2 = 3*a^2 := by
  linear_combination ((w-1)*(w^3+2)*a^2 + (w^3-w+1)*(b^2+2*a*b))*hw

/-- In the norm square write z = |a|²+|b|² and u,v for the two mixed terms. -/
theorem orbit_fourth {R : Type*} [CommRing R] (w z u v : R)
    (hw : w^2 + w + 1 = 0) :
    (z+u+v)^2 + (z+w*u+w^2*v)^2 + (z+w^2*u+w*v)^2 =
      3*z^2 + 6*u*v := by
  linear_combination ((w^2-w+1)*(u^2+v^2) + 2*z*(u+v)+4*(w-1)*u*v)*hw

/-- The two endpoints share one fourth moment after subtracting the mixed term. -/
theorem joint_budget {u v e₁ e₂ j p₁ p₂ total cross : ℝ}
    (he₁ : 0 < e₁) (he₂ : 0 < e₂)
    (hu : u^4 ≤ j*p₁*e₁^2) (hv : v^4 ≤ j*p₂*e₂^2)
    (hp : p₁+p₂+4*cross = total) :
    u^4/e₁^2 + v^4/e₂^2 ≤ j*(total-4*cross) := by
  have h₁ := (div_le_iff₀ (sq_pos_of_pos he₁)).2 hu
  have h₂ := (div_le_iff₀ (sq_pos_of_pos he₂)).2 hv
  calc
    _ ≤ j*p₁ + j*p₂ := add_le_add h₁ h₂
    _ = _ := by rw [← hp]; ring

/-- A strict violation using a proposed upper-end target certifies genuine weight. -/
theorem recover_upper {lower upper e₁ e₂ allowance major target : ℝ}
    (ht : target < major)
    (hbudget : lower^4/e₁^2 + (major-upper)^4/e₂^2 ≤ allowance)
    (hexcess : allowance < lower^4/e₁^2 + (major-target)^4/e₂^2) :
    target < upper := by
  by_contra! h
  have hv : (major-target)^4 ≤ (major-upper)^4 := by gcongr
  have hh := div_le_div_of_nonneg_right hv (sq_nonneg e₂)
  linarith only [hbudget, hexcess, hh]

end ThirdOrbitDeficits

#print axioms ThirdOrbitDeficits.project_lower_square
#print axioms ThirdOrbitDeficits.orbit_fourth
#print axioms ThirdOrbitDeficits.joint_budget
#print axioms ThirdOrbitDeficits.recover_upper
