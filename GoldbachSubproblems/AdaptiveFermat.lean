module

public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Data.ZMod.Basic
public import Mathlib.Tactic

@[expose] public section

namespace GoldbachSubproblems.AdaptiveFermat

/-- Bases range over all residue classes, including zero divisors. -/
def AdmitsGap (n h : ℕ) : Prop :=
  ∃ a : ZMod n, a ^ n = a ∧ (a + (h : ZMod n)) ^ n = a + (h : ZMod n)

/-- Composite moduli up to X admitting some pair of passing bases at gap h. -/
noncomputable def exceptionalCount (X h : ℕ) : ℕ := by
  classical
  exact ((Finset.range (X + 1)).filter
    (fun n => 2 ≤ n ∧ ¬ n.Prime ∧ AdmitsGap n h)).card

/-- The analytic assertion proved on paper in the note. K and X₀ are uniform in h. -/
def UniformSparsity : Prop :=
  ∀ C c : ℝ, 0 < C → 0 < c → c < 1 / Real.sqrt 6 →
    ∃ K : ℝ, 0 < K ∧ ∃ X₀ : ℕ, ∀ X h : ℕ, X₀ ≤ X → 3 ≤ h → (h : ℝ) ≤ (X : ℝ) ^ C →
      (exceptionalCount X h : ℝ) ≤ K * X *
        Real.exp (-c * Real.sqrt (Real.log X * Real.log (Real.log X)))

theorem gap_one {n : ℕ} (hn : 0 < n) : AdmitsGap n 1 := by
  refine ⟨0, ?_, ?_⟩
  · simp [Nat.ne_of_gt hn]
  · simp

theorem gap_two {n : ℕ} (hn : Odd n) : AdmitsGap n 2 := by
  refine ⟨-1, hn.neg_one_pow, ?_⟩
  have h : (-1 : ZMod n) + (2 : ℕ) = 1 := by norm_num
  rw [h, one_pow]

/-- An actual composite passes both tests at gap three. -/
theorem fifteen_admits_three : ¬ Nat.Prime 15 ∧ AdmitsGap 15 3 := by
  constructor
  · decide
  · exact ⟨1, by decide, by decide⟩

#print axioms gap_one
#print axioms gap_two
#print axioms fifteen_admits_three

end GoldbachSubproblems.AdaptiveFermat
