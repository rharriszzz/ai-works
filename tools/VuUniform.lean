import Mathlib.Combinatorics.SimpleGraph.Finite
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Tactic.Choose
import Mathlib.Tactic.Linarith

/-!
A finite grid makes the degree threshold uniform in the codegree ratio.
Input type from the real-valued challenge in methuku-git-hub/vu-list-coloring
at 8a54f935dfd47a17174ca3002a8373bd3ff49cc5 (Apache-2.0, Abhishek Methuku).
The input is a hypothesis throughout. No solution or placeholder proof is imported.
-/

namespace VuUniform

def Colourable (D ζ ε : ℝ) : Prop :=
  ∀ (V C : Type) [Fintype V] (G : SimpleGraph V) [DecidableRel G.Adj],
    (∀ v, (G.degree v : ℝ) ≤ D) →
    (∀ x y : V, x ≠ y → (Fintype.card (G.commonNeighbors x y) : ℝ) ≤ ζ * D) →
    ∀ L : V → Finset C, (∀ v, ⌊(ζ + ε) * D⌋₊ ≤ (L v).card) →
    ∃ f : V → C, (∀ v, f v ∈ L v) ∧ ∀ ⦃x y⦄, G.Adj x y → f x ≠ f y

def FixedRatio : Prop :=
  ∀ ζ : ℝ, 0 < ζ → ∀ ε : ℝ, 0 < ε →
    ∃ D₀ : ℕ, ∀ D : ℝ, (D₀ : ℝ) ≤ D → Colourable D ζ ε

def Uniform : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ D₀ : ℕ, ∀ D : ℝ, (D₀ : ℝ) ≤ D →
    ∀ ζ : ℝ, 0 < ζ → Colourable D ζ ε

theorem uniform_of_fixed (h : FixedRatio) : Uniform := by
  intro ε hε
  let δ := ε / 2
  have hδ : 0 < δ := half_pos hε
  -- Use finitely many positive grid points, allowing the last to exceed one.
  have grid : ∀ j : ℕ, ∃ d : ℕ, ∀ D : ℝ, (d : ℝ) ≤ D →
      Colourable D (max δ (j * δ)) δ :=
    fun j => h _ (lt_of_lt_of_le hδ (le_max_left _ _)) δ hδ
  choose d hd using grid
  let s := Finset.range (⌈1 / δ⌉₊ + 1)
  refine ⟨s.sup d, ?_⟩
  intro D hD ζ hζ V C _ G _ hdeg hpair L hL
  have hD0 : 0 ≤ D := le_trans (Nat.cast_nonneg _) hD
  let r := min ζ 1
  have hr : 0 < r := lt_min hζ one_pos
  let j := ⌈r / δ⌉₊
  have hj : j ∈ s := Finset.mem_range.mpr (Nat.lt_succ_of_le
    (Nat.ceil_mono (div_le_div_of_nonneg_right (min_le_right ζ 1) hδ.le)))
  have large : (d j : ℝ) ≤ D := le_trans (Nat.cast_le.mpr (Finset.le_sup hj)) hD
  have down : r ≤ max δ (j * δ) :=
    le_trans ((div_le_iff₀ hδ).mp (Nat.le_ceil (r / δ))) (le_max_right _ _)
  have up : (j : ℝ) * δ < r + δ := by
    have hround : (j : ℝ) < r / δ + 1 := Nat.ceil_lt_add_one (div_nonneg hr.le hδ.le)
    have hh := mul_lt_mul_of_pos_right hround hδ
    rwa [add_mul, div_mul_cancel₀ _ hδ.ne', one_mul] at hh
  have budget : max δ (j * δ) + δ ≤ ζ + ε := by
    have hh : max δ (j * δ) ≤ r + δ :=
      max_le (le_add_of_nonneg_left hr.le) up.le
    have half : δ + δ = ε := add_halves ε
    linarith only [hh, half, show r ≤ ζ from min_le_left _ _]
  refine hd j D large V C G hdeg ?_ L ?_
  · intro x y hxy
    refine le_trans ?_ (mul_le_mul_of_nonneg_right down hD0)
    dsimp [r]
    rw [min_mul_of_nonneg _ _ hD0, one_mul]
    exact le_min (hpair x y hxy) (le_trans
      (Nat.cast_le.mpr (G.card_commonNeighbors_le_degree_left x y)) (hdeg x))
  · intro v
    exact le_trans (Nat.floor_mono (mul_le_mul_of_nonneg_right budget hD0)) (hL v)

#print axioms uniform_of_fixed

end VuUniform
