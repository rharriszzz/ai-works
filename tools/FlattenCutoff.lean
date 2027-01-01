/-
An integer-only way to evaluate Cahill's losing cutoff. Compile in the
Lean 4.19.0 project accompanying Hexagon 2612.13554v1, with Hida.Counts built.
-/
import Hida.Counts

namespace BackwardCutoff
open Hida

theorem first (n : ℕ) (hn : 0 < n) : cutoff n n = 1 := by
  have h : 0 < (n : ℝ) := by exact_mod_cast hn
  have hb := beta_pos hn
  have ht : (n : ℝ) * beta n < 1 := by
    rw [mul_comm]
    exact (lt_div_iff₀ h).mp (beta_upper hn)
  have he : ⌊(n : ℝ) * beta n⌋₊ < 1 := (Nat.floor_lt_one (by positivity)).mpr ht
  unfold cutoff
  omega

-- Set x = n βₖ and y = n βₖ₊₁. Then k x + y = n and y is never an integer.
theorem step (n k : ℕ) (hn : 0 < n) (hk : 0 < k) :
    cutoff n k = (n - cutoff n (k+1)) / k + 1 := by
  have hn' : 0 < (n : ℝ) := by exact_mod_cast hn
  have hk' : 0 < (k : ℝ) := by exact_mod_cast hk
  let x := (n : ℝ) * beta k
  let y := (n : ℝ) * beta (k+1)
  let a := ⌊x⌋₊
  let b := ⌊y⌋₊
  have hsum : (k : ℝ) * x + y = n := by
    unfold x y
    linear_combination (n : ℝ) * beta_step hk
  have hx : 0 ≤ x := (mul_pos hn' (beta_pos hk)).le
  have hy : 0 ≤ y := (mul_pos hn' (beta_pos (Nat.succ_pos k))).le
  have ha : (a : ℝ) ≤ x := Nat.floor_le hx
  have hb : (b : ℝ) < y := by
    refine lt_of_le_of_ne (Nat.floor_le hy) ?_
    intro e
    apply beta_ne_ratio b n (k+1) hn (Nat.succ_pos k)
    rw [div_eq_iff hn'.ne', mul_comm]
    exact e
  have hlo : a*k + b < n := by
    have h : (a : ℝ) * k + b < n := by
      nlinarith [mul_le_mul_of_nonneg_right ha hk'.le]
    exact_mod_cast h
  have hhi : n < (a+1)*k + (b+1) := by
    have ha' : x < (a : ℝ)+1 := Nat.lt_floor_add_one x
    have hb' : y < (b : ℝ)+1 := Nat.lt_floor_add_one y
    have h : (n : ℝ) < ((a : ℝ)+1) * k + ((b : ℝ)+1) := by
      nlinarith [mul_lt_mul_of_pos_right ha' hk']
    exact_mod_cast h
  have lo : a ≤ (n - (b+1)) / k := (Nat.le_div_iff_mul_le hk).mpr (by omega)
  have hi : (n - (b+1)) / k < a+1 := (Nat.div_lt_iff_lt_mul hk).mpr (by omega)
  change a+1 = (n - (b+1)) / k + 1
  omega

/-- Start at row count n and take one step for each unused row. -/
def back (n : ℕ) : ℕ → ℕ
  | 0 => 1
  | d+1 => (n - back n d) / (n - (d+1)) + 1

theorem correct (n d : ℕ) (hd : d < n) : back n d = cutoff n (n-d) := by
  induction d with
  | zero => simpa [back] using (first n hd).symm
  | succ d ih =>
    rw [back, ih (by omega), step n (n-(d+1)) (by omega) (by omega)]
    rw [show n-(d+1)+1 = n-d by omega]

theorem losing (l : List ℕ) (h : Part l) (hn : l ≠ []) :
    PPos l ↔ back l.sum (l.sum-l.length) ≤ small l := by
  have hp : 0 < l.length := List.length_pos_iff.mpr hn
  have hs := small_pos h hn
  have hm : l.length ≤ l.sum := by
    have decomp := sum_decomp h hn
    have hm' := Nat.mul_le_mul_left l.length hs
    simpa using (show l.length ≤ l.sum by omega)
  rw [PPos_iff l h hn, T_cutoff h hn, correct l.sum (l.sum-l.length) (by omega),
      Nat.sub_sub_self hm]

#print axioms step
#print axioms losing
end BackwardCutoff
