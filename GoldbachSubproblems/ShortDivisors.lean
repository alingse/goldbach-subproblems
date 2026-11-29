module

public import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
public import Mathlib.Basic.Real.Basic
public import Mathlib.Tactic

@[expose] public section

namespace GoldbachSubproblems.ShortDivisors

/-- A multiset forgets the labels of a selected sublist and retains multiplicity. -/
abbrev Kernel := Multiset ℝ → ℝ

noncomputable def response {s : ℕ} (K : Kernel) (θ : ℝ) (v : Fin s → ℝ) : ℝ := by
  classical
  exact ∑ S ∈ (Finset.univ : Finset (Fin s)).powerset,
    if (∑ i ∈ S, v i) ≤ θ then K (S.val.map v) else 0

/-- One kernel must work for every positive real exponent vector with at most k entries. -/
def ExactAt (k : ℕ) (θ : ℝ) : Prop :=
  ∃ K : Kernel, ∀ s : ℕ, 1 ≤ s → s ≤ k → ∀ v : Fin s → ℝ,
    (∀ i, 0 < v i) → (∑ i, v i) = 1 →
      response K θ v = if s = 1 then 1 else 0

/-- The general threshold statement proved on paper in the note. -/
def SharpThreshold : Prop :=
  ∀ k : ℕ, 2 ≤ k → ∀ θ : ℝ, ExactAt k θ ↔ 1 - 1 / (k : ℝ) ≤ θ

/-- If every entry exceeds the cutoff, only the empty selection can contribute. -/
theorem response_below_entries {s : ℕ} (K : Kernel) (θ : ℝ) (v : Fin s → ℝ)
    (hpos : ∀ i, 0 ≤ v i) (hshort : ∀ i, θ < v i) :
    response K θ v = if 0 ≤ θ then K 0 else 0 := by
  classical
  unfold response
  rw [Finset.sum_eq_single (∅ : Finset (Fin s))]
  · by_cases hc : 0 ≤ θ <;> simp [hc]
  · intro S _ hS
    obtain ⟨i, hi⟩ := Finset.nonempty_iff_ne_empty.mpr hS
    have hle : v i ≤ ∑ j ∈ S, v j := Finset.single_le_sum (fun j _ => hpos j) hi
    simp [not_le.mpr ((hshort i).trans_le hle)]
  · simp

/-- A prime and two equal half-masses have identical visible data below one half. -/
theorem half_le_of_exact {k : ℕ} (hk : 2 ≤ k) {θ : ℝ} (hex : ExactAt k θ) :
    (1 / 2 : ℝ) ≤ θ := by
  by_contra! h
  obtain ⟨K, hK⟩ := hex
  have hone := hK 1 (by decide) (by omega) (fun _ => (1 : ℝ))
    (fun _ => by norm_num) (by simp)
  have htwo := hK 2 (by decide) hk (fun _ => (1 / 2 : ℝ))
    (fun _ => by norm_num) (by norm_num)
  rw [response_below_entries K θ _ (fun _ => by norm_num) (fun _ => by linarith)] at hone
  rw [response_below_entries K θ _ (fun _ => by norm_num) (fun _ => h)] at htwo
  by_cases hc : 0 ≤ θ
  · simp [hc] at hone htwo
    linarith
  · simp [hc] at hone

#print axioms half_le_of_exact

end GoldbachSubproblems.ShortDivisors
