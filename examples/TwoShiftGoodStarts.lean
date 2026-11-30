import Conjectures.Goldbach.CentralPositiveDensity

/- Local companion to L-goldbach-cut-50a40513c436e24f66c452da.
   The central density and square mean used below are from CentralPositiveDensity.

   在每个充分大的区间 [X, 2X] 中，存在至少 δX 个偶数 N。
   对其中每个 N，单端 R(N) 已经同时覆盖所有自然数 W 的公共素因子修正。
   证明把中央表示达到 aX 的起点与奇异因子超过 H 的起点按基数比较。
   全文无 GRH 前提。固定两个端点同时低于单端门槛的情形仍需估计。 -/
open Finset
open CentralSelberg (C w singular evens)

namespace TwoShiftGoodStarts
noncomputable section

def R (n : ℕ) : ℝ := ∑ k ∈ range (n + 1), w k * w (n - k)

def wheel (W n : ℕ) : ℝ :=
  ∏ p ∈ W.primeFactors, if p ∣ n then (p : ℝ) / (p - 1) else 1

private theorem weight_nonneg (k : ℕ) : 0 ≤ w k := by
  unfold CentralSelberg.w
  split_ifs with h
  · exact Real.log_nonneg (by exact_mod_cast h.one_le)
  · rfl

theorem central_le_full (n : ℕ) : C n ≤ R n := by
  apply sum_le_sum_of_subset_of_nonneg (filter_subset ..)
  intro i _ _
  exact mul_nonneg (weight_nonneg _) (weight_nonneg _)

theorem wheel_le (W n : ℕ) (hn : 0 < n) : wheel W n ≤ 2 * singular n := by
  let f (p : ℕ) : ℝ := if p = 2 then 2 else 1
  have two_bound : (∏ p ∈ W.primeFactors, f p) ≤ 2 := by
    simp only [f, prod_ite_eq']
    split <;> norm_num
  have local_bound : (∏ p ∈ W.primeFactors, CentralSelberg.loc n p) ≤ singular n := by
    apply le_trans ?_ (CentralSelberg.local_correction n W hn)
    apply prod_le_prod_of_subset_of_one_le₀
    · intro p hp
      exact Nat.mem_primesLE.mpr ⟨Nat.le_of_mem_primeFactors hp, Nat.prime_of_mem_primeFactors hp⟩
    · exact fun p _ => zero_le_one.trans (CentralSelberg.factor_one_le n p)
    · exact fun p _ _ => CentralSelberg.factor_one_le n p
  calc
    wheel W n ≤ ∏ p ∈ W.primeFactors, f p * CentralSelberg.loc n p := by
      apply prod_le_prod₀
      · intro p hp
        have hp2 : 2 ≤ p := (Nat.prime_of_mem_primeFactors hp).two_le
        have hr : (2 : ℝ) ≤ p := by exact_mod_cast hp2
        split_ifs
        · exact div_nonneg (Nat.cast_nonneg _) (by linarith)
        · exact zero_le_one
      · intro p hp
        have hp2 := (Nat.prime_of_mem_primeFactors hp).two_le
        by_cases he : p = 2
        · subst p
          by_cases hd : 2 ∣ n <;> norm_num [f, CentralSelberg.loc, hd]
        have hp3 : (2 : ℝ) < p := by exact_mod_cast (show 2 < p by omega)
        by_cases hd : p ∣ n
        · simp only [hd, f, he, one_mul, CentralSelberg.loc,
            show 2 < p by omega, and_self, ↓reduceIte]
          apply (div_le_iff₀ (by linarith)).mpr
          field_simp
          linarith
        · simp [hd, f, he, CentralSelberg.loc]
    _ = _ := prod_mul_distrib
    _ ≤ 2 * singular n := mul_le_mul two_bound local_bound
      (prod_nonneg fun p _ => zero_le_one.trans (CentralSelberg.factor_one_le n p)) (by norm_num)

theorem positive_fraction_all_shifts :
    ∃ c δ : ℝ, 0 < c ∧ 0 < δ ∧ ∃ X₀ : ℕ, ∀ X ≥ X₀,
      ∃ starts : Finset ℕ, starts ⊆ (Icc X (2 * X)).filter Even ∧
        δ * (X : ℝ) ≤ starts.card ∧
        ∀ N ∈ starts, ∀ W : ℕ, c * N * wheel W N ≤ R N := by
  classical
  obtain ⟨a,b,ha,hb,X₀,hcentral⟩ := CentralSelberg.positive_fraction
  obtain ⟨K,hK,hfactor⟩ := Conjectures.Goldbach.CentralFactorSquare
  let H := 2 * K / b + 1
  have hH : 0 < H := by dsimp [H]; positivity
  have hbudget : K ≤ b / 2 * H := by
    dsimp [H]
    field_simp
    nlinarith
  refine ⟨a / (4 * H), b / 2, by positivity, by positivity, max 1 X₀, ?_⟩
  intro X hX
  have hX1 := (le_max_left 1 X₀).trans hX
  let strong := (evens X).filter (fun n => a * X ≤ C n)
  let heavy := (evens X).filter (fun n => H < singular n)
  have hstrong : b * X ≤ (strong.card : ℝ) :=
    hcentral X ((le_max_right 1 X₀).trans hX)
  have htail : (heavy.card : ℝ) * H ≤ K * X := calc
    _ = ∑ _n ∈ heavy, H := by simp
    _ ≤ ∑ n ∈ heavy, singular n ^ 2 := by
      apply sum_le_sum
      intro n hn
      have hbig := (mem_filter.mp hn).2
      have hone := CentralSelberg.singular_one_le n
      nlinarith
    _ ≤ ∑ n ∈ evens X, singular n ^ 2 :=
      sum_le_sum_of_subset_of_nonneg (filter_subset ..) (fun _ _ _ => sq_nonneg _)
    _ ≤ K * X := hfactor X hX1
  have hheavy : (heavy.card : ℝ) ≤ b / 2 * X := by
    apply (le_of_mul_le_mul_right _ hH)
    calc
      _ ≤ K * X := htail
      _ ≤ (b / 2 * H) * X := mul_le_mul_of_nonneg_right hbudget (Nat.cast_nonneg X)
      _ = _ := by ring
  refine ⟨strong \ heavy, (sdiff_subset.trans (filter_subset ..)), ?_, ?_⟩
  · have hc : (strong.card : ℝ) ≤ ((strong \ heavy).card : ℝ) + heavy.card := by
      exact_mod_cast (card_le_card_sdiff_add_card (s := strong) (t := heavy))
    linarith
  · intro N hN W
    obtain ⟨hs, hh⟩ := mem_sdiff.mp hN
    obtain ⟨heven, hmass⟩ := mem_filter.mp hs
    have hn := mem_Icc.mp (mem_filter.mp heven).1
    have hcap : singular N ≤ H := le_of_not_gt fun h => hh (mem_filter.mpr ⟨heven,h⟩)
    have hNpos : 0 < N := by omega
    have hNle : (N : ℝ) ≤ 2 * X := by exact_mod_cast hn.2
    have hWheel : wheel W N ≤ 2 * H := (wheel_le W N hNpos).trans (by linarith)
    calc
      _ ≤ (a / (4 * H) * (2 * X)) * (2 * H) := by
        apply le_trans (mul_le_mul_of_nonneg_left hWheel (by positivity))
        apply mul_le_mul_of_nonneg_right _ (by positivity)
        exact mul_le_mul_of_nonneg_left hNle (by positivity)
      _ = a * X := by field_simp; ring
      _ ≤ C N := hmass
      _ ≤ R N := central_le_full N

theorem wheel_shift (N W : ℕ) : wheel W (N + W) = wheel W N := by
  apply prod_congr rfl
  intro p hp
  have hw := Nat.dvd_of_mem_primeFactors hp
  simp only [Nat.dvd_add_left hw]

theorem two_points_of_either (c : ℝ) (hc : 0 ≤ c) (N W : ℕ)
    (h : c * N * wheel W N ≤ R N ∨ c * (N + W : ℕ) * wheel W (N + W) ≤ R (N + W)) :
    c * N * wheel W N ≤ R N + R (N + W) := by
  have hR (n : ℕ) : 0 ≤ R n := sum_nonneg fun _ _ => mul_nonneg (weight_nonneg _) (weight_nonneg _)
  rcases h with hlo | hhi
  · exact hlo.trans (le_add_of_nonneg_right (hR _))
  · rw [wheel_shift] at hhi
    have hw : 0 ≤ wheel W N := by
      apply prod_nonneg
      intro p hp
      have hp2 : (2 : ℝ) ≤ p := by exact_mod_cast (Nat.prime_of_mem_primeFactors hp).two_le
      split_ifs
      · exact div_nonneg (Nat.cast_nonneg _) (by linarith)
      · exact zero_le_one
    have hcast : (N : ℝ) ≤ ((N + W : ℕ) : ℝ) := by exact_mod_cast Nat.le_add_right N W
    exact ((mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hcast hc) hw).trans hhi).trans
      (le_add_of_nonneg_left (hR _))

end
end TwoShiftGoodStarts

namespace TwoShiftGoodStarts

/-- A's application of B's two lemmas. The same set of endpoints certifies
all pairs incident to it, including pairs crossing the dyadic boundary. -/
theorem positive_fraction_incident_pairs :
    ∃ c δ : ℝ, 0 < c ∧ 0 < δ ∧ ∃ X₀ : ℕ, ∀ X ≥ X₀,
      ∃ starts : Finset ℕ, starts ⊆ (Icc X (2 * X)).filter Even ∧
        δ * (X : ℝ) ≤ starts.card ∧
        ∀ N W : ℕ, (N ∈ starts ∨ N + W ∈ starts) →
          c * N * wheel W N ≤ R N + R (N + W) := by
  obtain ⟨c, δ, hc, hδ, X₀, h⟩ := positive_fraction_all_shifts
  refine ⟨c, δ, hc, hδ, X₀, ?_⟩
  intro X hX
  obtain ⟨starts, hsub, hcard, hend⟩ := h X hX
  refine ⟨starts, hsub, hcard, ?_⟩
  intro N W hmem
  apply two_points_of_either c hc.le N W
  exact hmem.elim (fun hN => Or.inl (hend N hN W))
    (fun hNW => Or.inr (hend (N + W) hNW W))

/-- The two residuals are fixed functions of the original pair. After paying
a uniform error of at most 0.001689 times the major contribution in each
expansion, a direct bound or either surviving residual suffices at each pair.
The uniform constant and starting point are chosen before the pair. -/
theorem floor_of_pointwise_alternatives
    {start : ℕ} {direct : ℝ} (hdirect : 0 < direct)
    (major twoResid threeResid : ℕ → ℕ → ℝ)
    (bounds : ∀ N W : ℕ, start ≤ N → Even N → 2 ≤ W → Even W →
      Squarefree W → W ^ 12 ≤ N →
      let scale := (N : ℝ) * wheel W N
      let total := R N + R (N + W)
      scale / 144 ≤ major N W ∧
        (1 - 0.252325 - 0.001689) * major N W + twoResid N W ≤ total ∧
        (1 - 0.296622 - 0.001689) * major N W + threeResid N W ≤ total ∧
        (direct * scale ≤ total ∨
          -0.740 * major N W ≤ twoResid N W ∨ -0.700 * major N W ≤ threeResid N W)) :
    ∃ (c : ℝ) (T : ℕ), 0 < c ∧ ∀ N W : ℕ, T ≤ N → Even N → 2 ≤ W →
      Even W → Squarefree W → W ^ 12 ≤ N →
      c * N * wheel W N ≤ R N + R (N + W) := by
  refine ⟨min direct (1 / 90000), start, lt_min hdirect (by norm_num), ?_⟩
  intro N W hN he hW hWe hsq hpow
  have hscale : 0 ≤ (N : ℝ) * wheel W N := by
    apply mul_nonneg (Nat.cast_nonneg N)
    unfold wheel
    apply Finset.prod_nonneg
    intro p hp
    split_ifs
    · have hp2 : (2 : ℝ) ≤ p := by exact_mod_cast (Nat.prime_of_mem_primeFactors hp).two_le
      exact div_nonneg (Nat.cast_nonneg _) (by linarith)
    · norm_num
  obtain ⟨hm, htwo, hthree, hcover⟩ := bounds N W hN he hW hWe hsq hpow
  rw [mul_assoc]
  rcases hcover with h | h | h
  · exact (mul_le_mul_of_nonneg_right (min_le_left ..) hscale).trans h
  · exact (mul_le_mul_of_nonneg_right (min_le_right ..) hscale).trans (by linarith)
  · exact (mul_le_mul_of_nonneg_right (min_le_right ..) hscale).trans (by linarith)

end TwoShiftGoodStarts

#print axioms TwoShiftGoodStarts.positive_fraction_incident_pairs
#print axioms TwoShiftGoodStarts.floor_of_pointwise_alternatives
