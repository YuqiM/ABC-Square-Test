/- The uniform-to-finite cutoff is adapted from openai/math at d8a83e95f278,
   lean/OAI/NumberTheory/ABC/Main.lean, under Apache 2.0.
   Copyright 2025 The Formal Conjectures Authors. Changes here use a strict
   uniform bound, gcd of the inputs and an independent local radical. -/
import ABCSquares

namespace ABCSquares

/-- The constant formulation with the strict inequality used on MathDB. -/
def Uniform : Prop := ∀ e : ℝ, 0 < e → ∃ K : ℝ, 0 < K ∧
  ∀ a b c : ℕ, 0 < a → 0 < b → 0 < c → a.Coprime b → a+b=c →
    (c : ℝ) < K * (rad (a*b*c) : ℝ)^(1+e)

/-- The largest exceptional height plus two suffices. -/
theorem from_finite (h : Ordinary) : Uniform := by
  intro e he
  obtain ⟨N,hN⟩ := ((h e he).image (fun t => t.2.2)).bddAbove
  refine ⟨N+2,by positivity,?_⟩
  intro a b c ha hb hc hp s
  have hr : 1 ≤ (rad (a*b*c) : ℝ) := by exact_mod_cast (rad_pos (a*b*c) : 1 ≤ _)
  have hd := Real.one_le_rpow hr (by linarith : (0:ℝ) ≤ 1+e)
  by_cases ex : (rad (a*b*c) : ℝ)^(1+e) < c
  · have hcN : c ≤ N := hN (Set.mem_image_of_mem (fun t : ℕ × ℕ × ℕ => t.2.2)
      (show (a,b,c) ∈ {t : ℕ × ℕ × ℕ | Hit e t.1 t.2.1 t.2.2} from ⟨ha,hb,hc,hp,s,ex⟩))
    have ht : (c : ℝ) ≤ N := by exact_mod_cast hcN
    exact lt_of_lt_of_le (by linarith : (c:ℝ) < N+2) (le_mul_of_one_le_right (by positivity) hd)
  · exact lt_of_le_of_lt (le_of_not_gt ex)
      (lt_mul_of_one_lt_left (by linarith) (by have := Nat.cast_nonneg (α:=ℝ) N; linarith))

/-- Use half the margin, so the unknown constant bounds the entire radical. -/
theorem to_finite (h : Uniform) : Ordinary := by
  intro e he
  have hd : 0 < e/2 := by positivity
  obtain ⟨K,hK,hbnd⟩ := h (e/2) hd
  obtain ⟨N,hN⟩ := exists_nat_gt (K * (K ^ (e/2)⁻¹) ^ (1+e/2))
  refine (Set.finite_Iic (N,N,N)).subset ?_
  rintro ⟨a,b,c⟩ (ht : Hit e a b c)
  obtain ⟨ha,hb,hc,hp,s,ex⟩ := ht
  have bd := hbnd a b c ha hb hc hp s
  let R : ℝ := rad (a*b*c)
  have hr : 0 < R := by unfold R; exact_mod_cast rad_pos (a*b*c)
  have low : R^(e/2) < K := by
    apply lt_of_mul_lt_mul_right _ (Real.rpow_pos_of_pos hr (1+e/2)).le
    rw [← Real.rpow_add hr,show e/2+(1+e/2)=1+e by ring]
    exact ex.trans bd
  have small := (Real.lt_rpow_inv_iff_of_pos hr.le hK.le hd).mpr low
  have hcN : c < N := by
    apply (Nat.cast_lt (α:=ℝ)).mp
    exact bd.trans ((mul_lt_mul_of_pos_left
      (Real.rpow_lt_rpow hr.le small (by positivity : 0 < 1+e/2)) hK).trans hN)
  exact ⟨show a ≤ N by omega,show b ≤ N by omega,hcN.le⟩

theorem uniform_iff_squares : Uniform ↔ Squares :=
  Iff.trans ⟨to_finite,from_finite⟩ equivalence
end ABCSquares
#print axioms ABCSquares.from_finite
#print axioms ABCSquares.to_finite
#print axioms ABCSquares.uniform_iff_squares
