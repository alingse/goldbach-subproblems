import Mathlib

namespace MidpointFactorTriangle

theorem factor_simplex {a b h : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hh : (1 + a) * (1 + b) ≤ 1 + h) : a + b ≤ h := by
  nlinarith [mul_nonneg ha hb]

theorem area_upper {h : ℝ} (hh : 0 ≤ h) :
    (1+h)*Real.log (1+h)-h ≤ h^2/2 := by
  have hab : (1 : ℝ) ≤ 1+h := by linarith
  have hlog : IntervalIntegrable Real.log MeasureTheory.volume 1 (1+h) :=
    (Real.continuousOn_log.mono (by
      rw [Set.uIcc_of_le hab]
      intro x hx
      exact ne_of_gt (lt_of_lt_of_le zero_lt_one hx.1))).intervalIntegrable
  have hid : IntervalIntegrable (fun x : ℝ => x) MeasureTheory.volume 1 (1+h) :=
    continuous_id.intervalIntegrable _ _
  have hc : IntervalIntegrable (fun _ : ℝ => (1 : ℝ)) MeasureTheory.volume 1 (1+h) :=
    continuous_const.intervalIntegrable _ _
  have hi := intervalIntegral.integral_mono_on hab hlog (hid.sub hc) (fun x hx =>
    Real.log_le_sub_one_of_pos (lt_of_lt_of_le zero_lt_one hx.1))
  rw [integral_log, Real.log_one, intervalIntegral.integral_sub hid hc, integral_id,
    intervalIntegral.integral_const, smul_eq_mul] at hi
  linarith

theorem sum_le_one_add_product {a b : ℝ} (ha : a ≤ 1) (hb : b ≤ 1) :
    a+b ≤ 1+a*b := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hb)]

theorem shared_prime {p u : ℝ} (hp : 2 ≤ p) (hu : u ≤ 1) :
    (1+u)*((p-1)/p) ≤ 1+(p-2)/(p-1)*u := by
  have h1 : 0 < p := by linarith
  have h2 : 0 < p-1 := by linarith
  field_simp
  nlinarith

theorem budgets :
    (21/16 : ℝ)*(2/512^2) < 1/90000 ∧
    (13/16 : ℝ)*(2/384^2) < 1/90000 ∧
    (2 : ℝ)*(2/4^2)/32768 < 1/90000 := by norm_num

#print axioms factor_simplex
#print axioms area_upper
#print axioms sum_le_one_add_product
#print axioms shared_prime
#print axioms budgets

end MidpointFactorTriangle
