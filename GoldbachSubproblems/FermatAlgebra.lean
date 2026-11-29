module

public import Mathlib.FieldTheory.Finite.Basic
public import Mathlib.GroupTheory.SpecificGroups.Cyclic.Subgroup
public import Mathlib.Analysis.Complex.Basic
public import Mathlib.RingTheory.Polynomial.Resultant.Basic
public import Mathlib.Tactic

@[expose] public section

namespace TwoShiftFermatQuotient

/-- At a prime factor of n = p * v, only v occurs in the exponent test. -/
theorem reduce_at_factor {p v : ℕ} [Fact p.Prime] (a : ZMod p) :
    a ^ (p * v) = a ↔ a ^ v = a := by
  rw [pow_mul, ZMod.pow_card]

/-- The positive exponents of the allowed nonzero residues have orders
dividing both p-1 and v-1. -/
theorem order_at_factor {p v : ℕ} [Fact p.Prime] (hv : 0 < v) (a : (ZMod p)ˣ) :
    (a : ZMod p) ^ (p * v) = a ↔ orderOf a ∣ (p - 1).gcd (v - 1) := by
  rw [reduce_at_factor, Nat.dvd_gcd_iff]
  constructor
  · intro h
    refine ⟨ZMod.orderOf_units_dvd_card_sub_one a, orderOf_dvd_of_pow_eq_one ?_⟩
    have h' : a ^ v = a := Units.ext (by simpa using h)
    apply mul_right_cancel (b := a)
    simpa [← pow_succ, Nat.sub_add_cancel hv] using h'
  · rintro ⟨_, hd⟩
    have h := orderOf_dvd_iff_pow_eq_one.mp hd
    have h' : a ^ v = a := by
      calc
        _ = a ^ (v - 1) * a := by rw [← pow_succ, Nat.sub_add_cancel hv]
        _ = a := by rw [h, one_mul]
    simpa using congrArg (fun b : (ZMod p)ˣ => (b : ZMod p)) h'

theorem allowed_units_card {p v : ℕ} [Fact p.Prime] (hv : 0 < v) :
    (Finset.univ.filter (fun a : (ZMod p)ˣ => (a : ZMod p) ^ (p * v) = a)).card
      ≤ (p - 1).gcd (v - 1) := by
  have hg : 0 < (p - 1).gcd (v - 1) :=
    Nat.gcd_pos_of_pos_left _ (by have := (Fact.out : p.Prime).two_le; omega)
  calc
    _ = (Finset.univ.filter
        (fun a : (ZMod p)ˣ => a ^ (p - 1).gcd (v - 1) = 1)).card := by
      congr 1
      ext a
      simp only [Finset.mem_filter, Finset.mem_univ, true_and,
        order_at_factor hv, orderOf_dvd_iff_pow_eq_one]
    _ ≤ _ := IsCyclic.card_pow_eq_one_le hg

/-- Two roots, each zero or a root of unity, cannot differ by this real shift. -/
theorem separated_complex_roots {d h : ℕ} (hd : d ≠ 0) (hh : 3 ≤ h) (a : ℂ)
    (ha : a = 0 ∨ a ^ d = 1) :
    ¬ (a + (h : ℂ) = 0 ∨ (a + (h : ℂ)) ^ d = 1) := by
  intro hb
  have bound (z : ℂ) (hz : z = 0 ∨ z ^ d = 1) : ‖z‖ ≤ 1 := by
    rcases hz with rfl | hz
    · simp
    · exact (Complex.norm_eq_one_of_pow_eq_one hz hd).le
  have ht := norm_sub_le (a + (h : ℂ)) a
  rw [add_sub_cancel_left, Complex.norm_natCast] at ht
  have h3 : (3 : ℝ) ≤ (h : ℝ) := by exact_mod_cast hh
  linarith [bound a ha, bound (a + h) hb]

/-- A common residue root annihilates the integer resultant, including a zero residue. -/
theorem resultant_zero_mod_of_common_root (f g : Polynomial ℤ) {m n p : ℕ}
    (hm : f.natDegree ≤ m) (hn : g.natDegree ≤ n) (hdeg : m ≠ 0 ∨ n ≠ 0)
    (a : ZMod p) (hf : (f.map (Int.castRingHom (ZMod p))).eval a = 0)
    (hg : (g.map (Int.castRingHom (ZMod p))).eval a = 0) :
    (f.resultant g m n : ZMod p) = 0 := by
  obtain ⟨u, v, _, _, huv⟩ :=
    Polynomial.exists_mul_add_mul_eq_C_resultant f g hm hn hdeg
  have he := congrArg (fun t : Polynomial ℤ => (t.map (Int.castRingHom (ZMod p))).eval a) huv
  simpa [hf, hg] using he.symm

end TwoShiftFermatQuotient

#print axioms TwoShiftFermatQuotient.reduce_at_factor
#print axioms TwoShiftFermatQuotient.order_at_factor
#print axioms TwoShiftFermatQuotient.allowed_units_card
#print axioms TwoShiftFermatQuotient.separated_complex_roots
#print axioms TwoShiftFermatQuotient.resultant_zero_mod_of_common_root
