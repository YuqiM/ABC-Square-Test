import Mathlib.Data.Nat.PrimeFin
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Order.Interval.Finset.Nat

/-! An elementary reduction, independent of any proof of abc.
The statements below quantify over all positive real margins. -/
namespace ABCSquares

def rad (n : ℕ) : ℕ := n.primeFactors.prod id

def Hit (e : ℝ) (a b c : ℕ) : Prop :=
  0 < a ∧ 0 < b ∧ 0 < c ∧ a.Coprime b ∧ a+b=c ∧
    (rad (a*b*c) : ℝ) ^ (1+e) < c

def IsOddSquare (n : ℕ) : Prop := ∃ r : ℕ, Odd r ∧ n = r^2

def Ordinary : Prop := ∀ e : ℝ, 0 < e →
  {t : ℕ × ℕ × ℕ | Hit e t.1 t.2.1 t.2.2}.Finite

def Squares : Prop := ∀ d : ℝ, 0 < d →
  {t : ℕ × ℕ × ℕ | Hit d t.1 t.2.1 t.2.2 ∧
    IsOddSquare t.1 ∧ IsOddSquare t.2.2}.Finite

theorem rad_pos (n : ℕ) : 0 < rad n :=
  Finset.prod_pos fun _ hp => (Nat.prime_of_mem_primeFactors hp).pos

theorem rad_le {n : ℕ} (h : 0 < n) : rad n ≤ n :=
  Nat.le_of_dvd h (Nat.prod_primeFactors_dvd n)

theorem formula {a b c : ℕ} (s : a+b=c) : a^2+4*b*c=(b+c)^2 := by
  subst c
  ring

theorem prim {a b c : ℕ} (s : a+b=c) (hp : a.Coprime b) (ho : Odd a) :
    (a^2).Coprime (4*b*c) := by
  have p : a.Coprime c := by
    rw [← s, add_comm]
    exact Nat.coprime_add_self_right.mpr hp
  have q : a.Coprime 4 := (Nat.coprime_two_right.mpr ho).pow_right 2
  exact ((q.mul_right hp).mul_right p).pow_left 2

theorem no_overlap {a b c : ℕ} (s : a+b=c) (hp : a.Coprime b) (ho : Odd a) :
    (a*b*c).Coprime (b+c) := by
  have p : c.Coprime b := by rw [← s]; exact Nat.coprime_add_self_left.mpr hp
  have t : a.Coprime (b+c) := by
    rw [show b+c=2*b+a by omega, Nat.coprime_add_self_right]
    exact (Nat.coprime_two_right.mpr ho).mul_right hp
  exact (t.mul_left (by rw [add_comm]; exact Nat.coprime_add_self_right.mpr p.symm)).mul_left
    (Nat.coprime_add_self_right.mpr p)

theorem support {a b c : ℕ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (s : a+b=c) (ho : Odd a) :
    (a^2*(4*b*c)*(b+c)^2).primeFactors =
      (a*b*c).primeFactors ∪ (b+c).primeFactors := by
  have hd : 2 ∣ b*c := by
    rw [Nat.odd_iff] at ho
    rcases (show 2 ∣ b ∨ 2 ∣ c by omega) with h|h
    · exact dvd_mul_of_dvd_left h _
    · exact dvd_mul_of_dvd_right h _
  have hm : 2 ∈ (b*c).primeFactors :=
    Nat.mem_primeFactors.mpr ⟨Nat.prime_two, hd, by positivity⟩
  rw [show (4:ℕ)*b*c=2^2*(b*c) by ring, mul_assoc a b c,
      Nat.primeFactors_mul (by positivity) (by positivity),
      Nat.primeFactors_mul (by positivity) (by positivity),
      Nat.primeFactors_mul (by positivity) (by positivity),
      Nat.primeFactors_pow _ (by decide), Nat.primeFactors_pow _ (by decide),
      Nat.primeFactors_pow _ (by decide), Nat.prime_two.primeFactors,
      Finset.union_eq_right.mpr (Finset.singleton_subset_iff.mpr hm),
      Nat.primeFactors_mul ha.ne' (by positivity)]

theorem exact_cost {a b c : ℕ} (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (s : a+b=c) (hp : a.Coprime b) (ho : Odd a) :
    rad (a^2*(4*b*c)*(b+c)^2) = rad (a*b*c) * rad (b+c) := by
  unfold rad
  rw [support ha hb hc s ho, Finset.prod_union (no_overlap s hp ho).disjoint_primeFactors]

theorem margin {R X e : ℝ} (hr : 0 < R) (hx : 0 < X) (he : 0 < e)
    (h : R^(1+e) < X) :
    (R*X)^(1+e/(2+e)) < X^2 := by
  let d := e/(2+e)
  have hd : 0 < 1-d := sub_pos.mpr ((div_lt_one (by positivity : 0 < 2+e)).mpr (by linarith))
  have id : (1+e)*(1-d) = 1+d := by unfold d; field_simp; ring
  have lt := Real.rpow_lt_rpow (Real.rpow_pos_of_pos hr (1+e)).le h hd
  rw [← Real.rpow_mul hr.le, id] at lt
  change (R*X)^(1+d) < X^2
  rw [Real.mul_rpow hr.le hx.le]
  calc
    _ < X^(1-d) * X^(1+d) := mul_lt_mul_of_pos_right lt (Real.rpow_pos_of_pos hx _)
    _ = X^2 := by rw [← Real.rpow_add hx, show 1-d+(1+d) = (2:ℝ) by ring, Real.rpow_two]

theorem transfer {a b c : ℕ} {e : ℝ} (he : 0 < e) (h : Hit e a b c) (ho : Odd a) :
    Hit (e/(2+e)) (a^2) (4*b*c) ((b+c)^2) ∧
    IsOddSquare (a^2) ∧ IsOddSquare ((b+c)^2) := by
  obtain ⟨ha,hb,hc,hp,s,ex⟩ := h
  refine ⟨⟨by positivity, by positivity, by positivity, prim s hp ho, formula s, ?_⟩,
    ⟨a,ho,rfl⟩, ⟨b+c, Nat.odd_iff.mpr (by rw [Nat.odd_iff] at ho; omega),rfl⟩⟩
  rw [exact_cost ha hb hc s hp ho, Nat.cast_mul, Nat.cast_pow]
  have hr : (0:ℝ) < rad (a*b*c) := by exact_mod_cast rad_pos (a*b*c)
  have hx : (0:ℝ) < ↑(b+c) := by positivity
  have ex' := ex.trans_le (show (c:ℝ) ≤ ↑(b+c) by exact_mod_cast Nat.le_add_left c b)
  exact lt_of_le_of_lt (Real.rpow_le_rpow (by positivity)
    (mul_le_mul_of_nonneg_left (Nat.cast_le.mpr (rad_le (show 0 < b+c by omega))) hr.le)
      (by positivity)) (margin hr hx he ex')

theorem equivalence : Ordinary ↔ Squares := by
  constructor
  · intro h e he
    exact (h e he).subset fun _ ht => ht.1
  intro h e he
  have fin := h (e/(2+e)) (by positivity)
  obtain ⟨N,hN⟩ := (fin.image (fun t => t.2.2)).bddAbove
  have bound : ∀ a b c : ℕ, Hit e a b c → Odd a → c ≤ N := by
    intro a b c ht ho
    have p := transfer he ht ho
    have q : (b+c)^2 ≤ N :=
      hN (Set.mem_image_of_mem (fun t : ℕ × ℕ × ℕ => t.2.2)
        (show (a^2,4*b*c,(b+c)^2) ∈ _ from p))
    exact le_trans (by have hp : 1 ≤ b+c := by have := ht.2.2.1; omega
                       exact le_trans (Nat.le_add_left c b) (by rw [pow_two]; exact Nat.le_mul_of_pos_right _ hp) : c ≤ (b+c)^2) q
  refine (Set.finite_Iic (N,N,N)).subset ?_
  rintro ⟨a,b,c⟩ (ht : Hit e a b c)
  have hs := ht.2.2.2.2.1
  have u : c ≤ N := by
    by_cases o : Odd a
    · exact bound a b c ht o
    have ob : Odd b := by
      rw [Nat.odd_iff] at o ⊢
      by_contra n
      exact Nat.not_coprime_of_dvd_of_dvd (by decide : 1 < 2)
        (show 2 ∣ a by omega) (show 2 ∣ b by omega) ht.2.2.2.1
    obtain ⟨ha,hb,hc,hp,s,x⟩ := ht
    exact bound b a c ⟨hb,ha,hc,hp.symm,by omega,by rw [mul_comm b a]; exact x⟩ ob
  exact ⟨show a ≤ N by omega, show b ≤ N by omega, u⟩

/-- Recover the oriented parent from the two square coordinates. -/
theorem recover {a b c : ℕ} (s : a+b=c) :
    (Nat.sqrt (a^2), (Nat.sqrt ((b+c)^2) - Nat.sqrt (a^2))/2,
      (Nat.sqrt ((b+c)^2) + Nat.sqrt (a^2))/2) = (a,b,c) := by
  simp only [Nat.sqrt_eq', Prod.mk.injEq]
  exact ⟨trivial, by omega, by omega⟩

theorem reverse_formula {u v : ℕ} (hu : Odd u) (hv : Odd v) (lt : u < v) :
    let b := (v-u)/2
    let c := (v+u)/2
    u+b=c ∧ b+c=v ∧ u^2+4*b*c=v^2 := by
  rw [Nat.odd_iff] at hu hv
  dsimp
  have s : u+(v-u)/2=(v+u)/2 := by omega
  have t : (v-u)/2+(v+u)/2=v := by omega
  exact ⟨s,t,by rw [formula s,t]⟩

/-- Every positive primitive odd-square triple has a positive primitive parent. -/
theorem inverse {u v w : ℕ} (hu : Odd u) (hv : Odd v) (hw : 0 < w)
    (hs : u^2+w=v^2) (hp : (u^2).Coprime w) :
    ∃ b c : ℕ, 0 < b ∧ 0 < c ∧ u.Coprime b ∧ u+b=c ∧ b+c=v ∧ 4*b*c=w := by
  have lt : u < v := by
    by_contra! h
    have := Nat.pow_le_pow_left h 2
    omega
  obtain ⟨s,t,q⟩ := reverse_formula hu hv lt
  let b := (v-u)/2
  let c := (v+u)/2
  have hm : 4*b*c=w := Nat.add_left_cancel (q.trans hs.symm)
  have db : b ∣ w := by rw [← hm]; exact dvd_mul_of_dvd_left (dvd_mul_left b 4) c
  have co : u.Coprime b :=
    (hp.of_dvd_left (by rw [pow_two]; exact dvd_mul_right u u)).of_dvd_right db
  have hb : 0 < b := Nat.pos_of_dvd_of_pos db hw
  exact ⟨b,c,hb,by change u+b=c at s; omega,co,s,t,hm⟩

/-- The margin loss is real. The two tests at margin 1/5 disagree.
    The third inequality is the image test at margin 1/11. -/
theorem worked :
    rad (1*80*81) = 30 ∧ rad (1*25920*25921) = 4830 ∧
    (30:ℕ)^6 < 81^5 ∧ (25921:ℕ)^5 < 4830^6 ∧ (4830:ℕ)^12 < 25921^11 := by
  have p : rad (1*80*81) = 30 := by decide +kernel
  have q := exact_cost (a:=1) (b:=80) (c:=81) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by exact ⟨0,rfl⟩)
  have k : rad (80+81) = 161 := by decide +kernel
  rw [p, k] at q
  exact ⟨p,q,by decide +kernel,by decide +kernel,by decide +kernel⟩


/-- Exact rational dial used by the lab. No floating-point comparison. -/
theorem dial (R c p q : ℕ) (hq : 0 < q) :
    (R : ℝ) ^ (1 + (p:ℝ)/q) < (c:ℝ) ↔ R^(q+p) < c^q := by
  have pos : (0:ℝ) < q := by exact_mod_cast hq
  rw [← pow_lt_pow_iff_left₀ (by positivity) (by positivity) hq.ne',
      ← Real.rpow_mul_natCast (by positivity)]
  rw [show (1+(p:ℝ)/q)*q = ((q+p:ℕ):ℝ) by push_cast; field_simp,
      Real.rpow_natCast]
  exact_mod_cast Iff.rfl

theorem fails_same_margin :
    Hit ((1:ℝ)/5) 1 80 81 ∧ ¬ Hit ((1:ℝ)/5) 1 25920 25921 ∧
    Hit ((1:ℝ)/11) 1 25920 25921 := by
  obtain ⟨r,t,m,n,k⟩ := worked
  refine ⟨⟨by decide,by decide,by decide,by decide,by decide,?_⟩, ?_,
    ⟨by decide,by decide,by decide,by decide,by decide,?_⟩⟩
  · rw [r]
    simpa using (dial 30 81 1 5 (by decide)).mpr m
  · intro h
    have hbad := h.2.2.2.2.2
    rw [t] at hbad
    exact (Nat.not_lt_of_ge n.le) ((dial 4830 25921 1 5 (by decide)).mp (by simpa using hbad))
  · rw [t]
    simpa using (dial 4830 25921 1 11 (by decide)).mpr k

end ABCSquares
#print axioms ABCSquares.equivalence
#print axioms ABCSquares.exact_cost
#print axioms ABCSquares.transfer
#print axioms ABCSquares.recover
#print axioms ABCSquares.reverse_formula
#print axioms ABCSquares.worked
#print axioms ABCSquares.inverse
#print axioms ABCSquares.rad_pos
#print axioms ABCSquares.rad_le
#print axioms ABCSquares.formula
#print axioms ABCSquares.prim
#print axioms ABCSquares.no_overlap
#print axioms ABCSquares.support
#print axioms ABCSquares.margin
#print axioms ABCSquares.dial
#print axioms ABCSquares.fails_same_margin
