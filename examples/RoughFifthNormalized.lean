import Conjectures.Goldbach.RoughFifthMass
import Conjectures.Goldbach.RoughFifthBridge

namespace GoldbachRoughFifth.Normalized

open Finset Filter

private noncomputable def densityFactor (p : ℕ) : ℝ := 1 - 1/((p : ℝ)-1)

private theorem factor_nonneg {p : ℕ} (hp : 2 ≤ p) : 0 ≤ densityFactor p := by
  have h : (2 : ℝ) ≤ p := by exact_mod_cast hp
  unfold densityFactor
  exact sub_nonneg.mpr ((div_le_one (by linarith)).mpr (by linarith))

private theorem odd_totient_product {n : ℕ} (hn : 0 < n) (he : Even n) :
    (n : ℝ) * (∏ p ∈ n.primeFactors.erase 2, (1 - (p : ℝ)⁻¹)) = 2 * n.totient := by
  have ht : 2 ∈ n.primeFactors := Nat.mem_primeFactors.mpr ⟨Nat.prime_two,he.two_dvd,hn.ne'⟩
  have h : (n.totient : ℝ) = n * ∏ p ∈ n.primeFactors, (1 - (p : ℝ)⁻¹) := by
    have h := congrArg (fun a : ℚ => (a : ℝ)) (Nat.totient_eq_mul_prod_factors n)
    push_cast at h
    exact h
  rw [← Finset.prod_erase_mul _ _ ht] at h
  norm_num at h
  linarith

/-- A dyadic reference contains the sieve primes and all odd divisors of the original target. -/
theorem compare_dyadic_density {n k : ℕ} (hn : 6 ≤ n) (he : Even n) (hk : n^5 ≤ 2^k) :
    (n : ℝ) * sieveDensity (2^k) ≤ 2 * n.totient * sieveDensity n := by
  let F := n.primeFactors.erase 2
  have hn' : 0 < n := by omega
  have hn5 : n ≤ n^5 := Nat.le_self_pow (by decide : 5 ≠ 0) n
  have incl : sievingPrimes n ∪ F ⊆ sievingPrimes (2^k) := by
    intro p hp
    obtain ⟨hpP,hp2,hle,hpow⟩ :
        p.Prime ∧ p ≠ 2 ∧ p ≤ n ∧ p^5 ≤ 2^k := by
      rcases mem_union.mp hp with h | h
      · obtain ⟨hr, hprime, h₅, hnd⟩ := mem_filter.mp h
        exact ⟨hprime, fun eq => hnd (eq ▸ he.two_dvd), by simpa using hr, h₅.trans (hn5.trans hk)⟩
      · obtain ⟨hne,hfactor⟩ := mem_erase.mp h
        obtain ⟨hprime,hd,_⟩ := Nat.mem_primeFactors.mp hfactor
        have hle := Nat.le_of_dvd hn' hd
        exact ⟨hprime,hne,hle,(Nat.pow_le_pow_left hle 5).trans hk⟩
    apply mem_filter.mpr
    refine ⟨mem_range.mpr (by omega), hpP,hpow,?_⟩
    intro h
    exact hp2 ((Nat.prime_dvd_prime_iff_eq hpP Nat.prime_two).mp (hpP.dvd_of_dvd_pow h))
  have disj : Disjoint (sievingPrimes n) F := by
    refine disjoint_left.mpr fun p hp hF => ?_
    exact (mem_filter.mp hp).2.2.2 (Nat.mem_primeFactors.mp (mem_erase.mp hF).2).2.1
  have bound := prod_le_prod_of_subset_of_le_one₀ (f := densityFactor) incl
    (fun p hp => factor_nonneg (mem_filter.mp hp).2.1.two_le)
    (fun p hp _ => by
      have h : (2:ℝ) ≤ p := by exact_mod_cast (mem_filter.mp hp).2.1.two_le
      unfold densityFactor
      have : 0 ≤ 1/((p:ℝ)-1) := one_div_nonneg.mpr (by linarith)
      linarith)
  rw [prod_union disj] at bound
  have extra : (∏ p ∈ F, densityFactor p) ≤ ∏ p ∈ F, (1 - (p:ℝ)⁻¹) := by
    apply Finset.prod_le_prod₀
    · exact fun p hp => factor_nonneg (Nat.mem_primeFactors.mp (mem_erase.mp hp).2).1.two_le
    · intro p hp
      have h : (2:ℝ) ≤ p := by
        exact_mod_cast (Nat.mem_primeFactors.mp (mem_erase.mp hp).2).1.two_le
      unfold densityFactor
      rw [← one_div]
      exact sub_le_sub_left (one_div_le_one_div_of_le (by linarith) (by linarith)) 1
  have hsn : 0 ≤ sieveDensity n :=
    prod_nonneg fun p hp => factor_nonneg (mem_filter.mp hp).2.1.two_le
  change sieveDensity (2^k) ≤ sieveDensity n * _ at bound
  have top := bound.trans (mul_le_mul_of_nonneg_left extra hsn)
  calc
    _ ≤ (n : ℝ) * (sieveDensity n * ∏ p ∈ F, (1 - (p:ℝ)⁻¹)) :=
      mul_le_mul_of_nonneg_left top (Nat.cast_nonneg n)
    _ = ((n : ℝ) * ∏ p ∈ F, (1 - (p:ℝ)⁻¹)) * sieveDensity n := by ring
    _ = _ := by rw [show F = n.primeFactors.erase 2 from rfl, odd_totient_product hn' he]

/-- The normalization includes every prime divisor of the even endpoint. -/
theorem density_with_totient : ∃ b : ℝ, 0 < b ∧ ∀ n : ℕ, 6 ≤ n → Even n →
    b * ((n : ℝ) / n.totient) / Real.log n ≤ sieveDensity n := by
  obtain ⟨c,hc,base⟩ := sieveDensity_invlog_lower
  refine ⟨c/20, by positivity, ?_⟩
  intro n hn he
  let m := Nat.log 2 n + 1
  let k := m * 5
  have hn0 : 0 < n := by omega
  have ha : n < 2^m := Nat.lt_pow_succ_log_self (by decide : 1 < 2) n
  have hb : 2^m ≤ 2*n := by
    dsimp [m]
    rw [pow_succ, Nat.mul_comm]
    exact Nat.mul_le_mul_left _ (Nat.pow_log_le_self 2 hn0.ne')
  have hcut : n^5 ≤ 2^k := by simpa only [k,pow_mul] using Nat.pow_le_pow_left ha.le 5
  have h6 : 6 ≤ 2^k := hn.trans ((Nat.le_self_pow (by decide : 5 ≠ 0) n).trans hcut)
  have hk : k ≠ 0 := by simp [m,k]
  have heB : Even (2^k : ℕ) := Even.pow_of_ne_zero even_two hk
  have logn : 0 < Real.log n := Real.log_pos (by exact_mod_cast (by omega : 1 < n))
  have logB : 0 < Real.log (2^k : ℕ) := Real.log_pos (by exact_mod_cast (by omega : 1 < 2^k))
  have hlog : Real.log (2^k : ℕ) ≤ 10 * Real.log n := by
    have hle : (2^k : ℕ) ≤ n^10 := by
      have h : 2^m ≤ n^2 := hb.trans (by nlinarith)
      calc 2^k = (2^m)^5 := pow_mul _ _ _
           _ ≤ (n^2)^5 := Nat.pow_le_pow_left h 5
           _ = _ := by ring
    have h := Real.log_le_log (by positivity : 0 < ((2^k : ℕ) : ℝ)) (Nat.cast_le.mpr hle)
    simpa only [Nat.cast_pow, Real.log_pow, Nat.cast_ofNat] using h
  have hd := compare_dyadic_density hn he hcut
  have hg := (div_le_iff₀ logB).mp (base _ h6 heB)
  have hs : 0 ≤ sieveDensity (2^k) := (div_nonneg hc.le logB.le).trans (base _ h6 heB)
  have hcsmall : c ≤ sieveDensity (2^k) * (10 * Real.log n) :=
    hg.trans (mul_le_mul_of_nonneg_left hlog hs)
  have hfloat := mul_le_mul_of_nonneg_left hcsmall (Nat.cast_nonneg n)
  have hcmp := mul_le_mul_of_nonneg_right hd (show 0 ≤ 10 * Real.log n by positivity)
  have hphi : 0 < (n.totient : ℝ) := by exact_mod_cast Nat.totient_pos.mpr hn0
  apply (div_le_iff₀ logn).mpr
  rw [mul_div_assoc', div_le_iff₀ hphi]
  nlinarith only [hfloat,hcmp]

open RoughFifthGeometry
open MathlibNt.SieveTheory.LinearSieve MathlibNt.SieveTheory.SwitchingPrinciple

private theorem original_main_term :
    ∃ k : ℝ, 0 < k ∧ ∀ᶠ n : ℕ in atTop, ∀ he : Even n,
      k * (centralSieve n he).totalMass * sieveDensity n -
      (∑ d ∈ (Icc 1 (level n)).filter (fun d => d ∣ primorial n),
        |(centralSieve n he).rem d|) ≤ (centralSieve n he).siftedSum := by
  obtain ⟨K,hK,hlocal⟩ := short_interval_product_input
  obtain ⟨k,hk,D₀,hmain⟩ := RoughFifthSieve.fixedLowerDensity hK
  refine ⟨k,hk,?_⟩
  filter_upwards [eventually_ge_atTop (32 : ℕ),
    tendsto_level.eventually (eventually_ge_atTop D₀), eventually_fifth_factor_cutoffs] with n hn hD cuts
  intro he
  let D := level n
  let z := ⌈(D:ℝ) ^ (1/(11/5:ℝ))⌉₊
  have hcut (p) (hp : p ∈ (primorial n).primeFactors) : p < z ∧ p < D := by
    rw [primorial_factors] at hp
    exact cuts p (mem_filter.mp hp).2.2.1
  have hz : 2 ≤ z := (cuts 2 (by norm_num; omega)).1.le
  obtain ⟨hprod,htab⟩ := local_sieve_table n he D z (fun p hp => (hcut p hp).1)
  have lower := hmain D hD (centralSieve n he) (hlocal n he) hz
  apply finite_lower_for_central n (by omega) he D (fun p hp => (hcut p hp).2)
  rw [htab, ← hprod]
  exact lower

/-- The original central fifth-root candidate count retains the full factor n/φ(n). -/
theorem candidate_mass :
    ∃ c : ℝ, 0 < c ∧ ∃ n₀ : ℕ, ∀ n ≥ n₀, Even n →
    c * n * ((n : ℝ)/n.totient) ≤ ((hits n).card : ℝ) * (Real.log n)^2 := by
  obtain ⟨k,hk,main⟩ := original_main_term
  obtain ⟨b,hb,density⟩ := density_with_totient
  obtain ⟨E,hE,dist⟩ := roughFifth_central_prime_distribution 2 (by norm_num)
  let a := k*b/4
  have ha : 0 < a := by dsimp [a]; positivity
  have large := (Real.tendsto_log_atTop.comp (tendsto_natCast_atTop_atTop (R := ℝ))).eventually_ge_atTop (2*E/a)
  suffices h : ∀ᶠ n : ℕ in atTop, Even n →
      a/2 * n * ((n:ℝ)/n.totient) ≤ ((hits n).card : ℝ) * (Real.log n)^2 from
    ⟨a/2,by positivity,eventually_atTop.mp h⟩
  filter_upwards [main,dist,large,eventually_ge_atTop (16 : ℕ)] with n raw distribution loglarge hn
  intro he
  have h6 : 6 ≤ n := by omega
  have hnpos : 0 < n := by omega
  have hp : 0 < (n.totient : ℝ) := by exact_mod_cast Nat.totient_pos.mpr hnpos
  have hG : 1 ≤ (n:ℝ)/n.totient := (one_le_div hp).mpr (by exact_mod_cast n.totient_le)
  have logn : 0 < Real.log n := Real.log_pos (by exact_mod_cast (by omega : 1 < n))
  have length : (n:ℝ)/4 ≤ (centralSieve n he).totalMass := central_prefix_length_ge_quarter n hn
  have mainlower : a*n*((n:ℝ)/n.totient)/Real.log n ≤
      k*(centralSieve n he).totalMass*sieveDensity n := by
    calc
      _ = (k*(n/4:ℝ)) * (b*((n:ℝ)/n.totient)/Real.log n) := by dsimp [a]; ring
      _ ≤ _ := mul_le_mul (mul_le_mul_of_nonneg_left length hk.le) (density n h6 he)
        (by positivity) (mul_nonneg hk.le ((by positivity : 0 ≤ (n:ℝ)/4).trans length))
  let D := level n
  have hcut : (D : ℝ) ≤ (n:ℝ)^(9/20:ℝ) := Nat.floor_le (by positivity)
  have err := distribution D (primorial n) hcut (primorial_coprime n).symm
  dsimp only at err
  rw [Real.rpow_two] at err
  have errorbound : (∑ d ∈ (Icc 1 D).filter (fun d => d ∣ primorial n),
      |(centralSieve n he).rem d|) ≤ E*n/(Real.log n)^2 := by
    refine le_trans (le_of_eq (sum_congr rfl ?_)) err
    intro d _
    rw [centralSieve_rem_bv h6 he d]
  have to_count : (centralSieve n he).siftedSum ≤ ((hits n).card : ℝ)*Real.log n := by
    rw [centralSieve_siftedSum n h6 he]
    calc
      _ ≤ ∑ _p ∈ hits n, Real.log n := by
        apply sum_le_sum
        intro p hp
        have h := mem_filter.mp hp
        exact Real.log_le_log (by exact_mod_cast h.2.1.pos) (by exact_mod_cast (mem_range.mp h.1).le)
      _ = _ := by simp
  have bound := (sub_le_sub mainlower errorbound).trans ((raw he).trans to_count)
  have weighted := mul_le_mul_of_nonneg_right bound logn.le
  have simplify : (a*n*((n:ℝ)/n.totient)/Real.log n-E*n/(Real.log n)^2)*Real.log n =
      a*n*((n:ℝ)/n.totient)-(E/Real.log n)*n := by field_simp
  rw [simplify] at weighted
  have hElog : E/Real.log n ≤ a/2 := (div_le_iff₀ logn).mpr (by
    have h : 2*E ≤ Real.log (n : ℝ)*a := (div_le_iff₀ ha).mp loglarge
    nlinarith only [h])
  have hpay := mul_le_mul_of_nonneg_right hElog (Nat.cast_nonneg n)
  have hGn := mul_le_mul_of_nonneg_left hG (show 0 ≤ (a/2)*(n:ℝ) by positivity)
  linarith only [weighted,hpay,hGn]


/-- The wheel factor appearing literally in the frozen two-point statement. -/
theorem shared_wheel_le {n : ℕ} (hn : 0 < n) (w : ℕ) :
    (∏ p ∈ w.primeFactors, if p ∣ n then (p : ℝ)/(p-1) else 1) ≤
    (n : ℝ)/n.totient := by
  let f := fun (p : ℕ) => (p : ℝ)/(p-1)
  have hp (p : ℕ) (h : p ∈ n.primeFactors) : (2 : ℝ) ≤ p := by
    exact_mod_cast (Nat.mem_primeFactors.mp h).1.two_le
  have incl : w.primeFactors.filter (fun p => p ∣ n) ⊆ n.primeFactors := by
    intro p h
    obtain ⟨hw,hd⟩ := mem_filter.mp h
    exact Nat.mem_primeFactors.mpr ⟨(Nat.mem_primeFactors.mp hw).1,hd,hn.ne'⟩
  rw [← Finset.prod_filter]
  calc
    _ ≤ ∏ p ∈ n.primeFactors, f p := by
      apply prod_le_prod_of_subset_of_one_le₀ incl
      · intro p h
        have := hp p (incl h)
        exact div_nonneg (Nat.cast_nonneg p) (by linarith)
      · intro p h _
        have := hp p h
        exact (one_le_div (by linarith)).mpr (by linarith)
    _ = (∏ p ∈ n.primeFactors, (1-(p:ℝ)⁻¹))⁻¹ := by
      rw [← Finset.prod_inv_distrib]
      refine prod_congr rfl fun p h => ?_
      have h₁ : (p : ℝ) ≠ 0 := by linarith [hp p h]
      unfold f
      field_simp
    _ = _ := by
      have ht := congrArg (fun a : ℚ => (a : ℝ)) (Nat.totient_eq_mul_prod_factors n)
      push_cast at ht
      have hnR : (n : ℝ) ≠ 0 := by exact_mod_cast hn.ne'
      have h : (∏ p ∈ n.primeFactors, (1-(p:ℝ)⁻¹)) = n.totient/(n:ℝ) := by
        apply (eq_div_iff hnR).mpr
        linarith only [ht]
      rw [h,inv_div]

noncomputable def primeLog (p : ℕ) : ℝ := if p.Prime then Real.log p else 0

noncomputable def orderedWeight (n : ℕ) : ℝ :=
  ∑ p ∈ range (n+1), primeLog p * primeLog (n-p)

noncomputable def candidates (n : ℕ) : ℝ := ((hits n).card : ℝ)*(Real.log n)^2

noncomputable def signedLoss (n : ℕ) : ℝ :=
  ((hits n).sum (fun p => (ArithmeticFunction.liouville (n-p) : ℝ)) +
    2 * (((hits n).filter (fun p => ArithmeticFunction.cardFactors (n-p)=3)).card : ℝ)) *
    (Real.log n)^2

private theorem central_log {n p : ℕ} (hn : 9 ≤ n) (hp : n < 3*p) :
    Real.log (n:ℝ)/2 ≤ Real.log (p:ℝ) := by
  have hp3 : 3 ≤ p := by omega
  have hsq : n ≤ p^2 := by nlinarith only [hp, hp3, Nat.zero_le (p*(p-3))]
  have hN : (0:ℝ) < n := by exact_mod_cast (by omega : 0 < n)
  have hle : (n:ℝ) ≤ ((p^2 : ℕ):ℝ) := by exact_mod_cast hsq
  have h := Real.log_le_log hN hle
  rw [Nat.cast_pow, Real.log_pow] at h
  norm_num at h
  linarith only [h]

/-- On the actual central fifth-root table every ordered prime pair entails genuine log weight. -/
theorem exact_surplus_le_weight {n : ℕ} (hn : 9 ≤ n) :
    candidates n - signedLoss n ≤ 8 * orderedWeight n := by
  let s := (hits n).filter (fun p => (n-p).Prime)
  have incl : s ⊆ range (n+1) := by
    intro p h
    have := mem_range.mp (mem_filter.mp (mem_filter.mp h).1).1
    exact mem_range.mpr (by omega)
  have nonneg (p : ℕ) : 0 ≤ primeLog p := by
    unfold primeLog
    split_ifs <;> simp [Real.log_natCast_nonneg]
  have floor : (s.card:ℝ)*((Real.log n/2)^2) ≤ orderedWeight n := by
    calc
      _ = ∑ _p ∈ s, (Real.log n/2)^2 := by simp
      _ ≤ ∑ p ∈ s, primeLog p * primeLog (n-p) := by
        apply sum_le_sum
        intro p h
        obtain ⟨hc,hr⟩ := mem_filter.mp h
        obtain ⟨_,hprime,hlo,hhi,_⟩ := mem_filter.mp hc
        have hy : n < 3*(n-p) := by omega
        simp only [primeLog, hprime, hr, ite_true, sq]
        exact mul_le_mul (central_log hn hlo) (central_log hn hy)
          (div_nonneg (Real.log_natCast_nonneg _) (by norm_num)) (Real.log_natCast_nonneg _)
      _ ≤ _ := sum_le_sum_of_subset_of_nonneg incl (fun p _ _ => mul_nonneg (nonneg _) (nonneg _))
  have bridge := Conjectures.Goldbach.RoughFifthBridge n
  change 2 * (s.card : ℝ) = ((hits n).card : ℝ) -
    (hits n).sum (fun p => (ArithmeticFunction.liouville (n-p) : ℝ)) -
    2 * (((hits n).filter (fun p => ArithmeticFunction.cardFactors (n-p)=3)).card : ℝ) at bridge
  have eq : candidates n - signedLoss n = 2*(s.card:ℝ)*(Real.log n)^2 := by
    unfold candidates signedLoss
    rw [bridge]
    ring
  rw [eq]
  linarith only [floor]

/-- A strict joint saving in the two actual tables is sufficient for the frozen normalization. -/
theorem parent_from_fractional_saving :
    ∃ c : ℝ, 0 < c ∧ ∃ n₀ : ℕ, ∀ n ≥ n₀, ∀ w : ℕ, Even n → ∀ δ : ℝ, 0 < δ →
    signedLoss n + signedLoss (n+w) ≤ (1-δ)*(candidates n + candidates (n+w)) →
    c*δ*n*(∏ p ∈ w.primeFactors, if p ∣ n then (p:ℝ)/(p-1) else 1) ≤
      orderedWeight n + orderedWeight (n+w) := by
  obtain ⟨b,hb,m,mass⟩ := candidate_mass
  refine ⟨b/8,by positivity,max 9 m,?_⟩
  intro n hn w he δ hδ save
  have h9 : 9 ≤ n := (le_max_left ..).trans hn
  have hpos : 0 < n := by omega
  have norm := shared_wheel_le hpos w
  have hm : b*n*((n:ℝ)/n.totient) ≤ candidates n := mass n ((le_max_right ..).trans hn) he
  have nlower := (mul_le_mul_of_nonneg_left norm (show 0 ≤ b*(n:ℝ) by positivity)).trans
    (by simpa only [mul_assoc] using hm)
  have add : 0 ≤ candidates (n+w) := by unfold candidates; positivity
  have whole := mul_le_mul_of_nonneg_left
    (nlower.trans (le_add_of_nonneg_right add)) hδ.le
  have h₁ := exact_surplus_le_weight h9
  have h₂ := exact_surplus_le_weight (show 9 ≤ n+w by omega)
  linarith only [save,whole,h₁,h₂]

#print axioms compare_dyadic_density
#print axioms density_with_totient
#print axioms candidate_mass
#print axioms shared_wheel_le
#print axioms exact_surplus_le_weight
#print axioms parent_from_fractional_saving

end GoldbachRoughFifth.Normalized
