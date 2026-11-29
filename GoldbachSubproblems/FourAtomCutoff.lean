module

public import Mathlib.Tactic

@[expose] public section

namespace Goldbach.FourAtomCutoff

/-- The weights readable within one matching AB | CD of four atoms.
    The triple-mass divisor is beyond the cutoff. A merged pair and
    two separate atoms have independent coefficients. -/
structure Matching where
  mergedLeft : ℝ
  mergedRight : ℝ
  separateLeft : ℝ
  separateRight : ℝ

def value22 (m : Matching) : ℝ := 1 + m.mergedLeft + m.mergedRight

def value211 (a b merged separate : ℝ) : ℝ := 1 + a + b + merged + separate

def twoValues211 (m : Matching) (a b c d : ℝ) : ℝ :=
  value211 a b m.mergedRight m.separateLeft + value211 c d m.mergedLeft m.separateRight

def twoPairs (m : Matching) : ℝ := m.separateLeft + m.separateRight

structure Totals where
  type31 : ℝ
  type22 : ℝ
  type1111 : ℝ
  type211 : ℝ

/-- Sum over all permutations of each cycle type, including multiplicities. -/
def totals (a b c d : ℝ) (ab_cd ac_bd ad_bc : Matching) : Totals where
  type31 := 2 * ((1 + a) + (1 + b) + (1 + c) + (1 + d))
  type22 := value22 ab_cd + value22 ac_bd + value22 ad_bc
  type1111 := 1 + a + b + c + d + twoPairs ab_cd + twoPairs ac_bd + twoPairs ad_bc
  type211 := twoValues211 ab_cd a b c d + twoValues211 ac_bd a c b d +
    twoValues211 ad_bc a d b c

theorem four_type_identity (a b c d : ℝ) (u v w : Matching) :
    let t := totals a b c d u v w
    t.type31 + t.type22 + t.type1111 - t.type211 = 6 := by
  dsimp [totals, twoValues211, twoPairs, value211, value22]
  ring

/-- Any common lower error bound on the six three-factor tests costs at least one. -/
theorem lower_error (a b c d E : ℝ) (u v w : Matching) (t : Totals)
    (ht : t = totals a b c d u v w)
    (h31 : t.type31 ≤ 0) (h22 : t.type22 ≤ 0) (h4 : t.type1111 ≤ 0)
    (h3 : -(6 * E) ≤ t.type211) : 1 ≤ E := by
  have h := four_type_identity a b c d u v w
  rw [← ht] at h
  linarith

/-- An upper error E contributes at most 8E, 3E and E on the three positive types. -/
theorem upper_error (a b c d E : ℝ) (u v w : Matching) (t : Totals)
    (ht : t = totals a b c d u v w)
    (h31 : t.type31 ≤ 8 * E) (h22 : t.type22 ≤ 3 * E) (h4 : t.type1111 ≤ E)
    (h3 : 0 ≤ t.type211) : 1 / 2 ≤ E := by
  have h := four_type_identity a b c d u v w
  rw [← ht] at h
  linarith

#print axioms four_type_identity
#print axioms lower_error
#print axioms upper_error

end Goldbach.FourAtomCutoff
