module
public import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
A conditional improvement to the final volume calculation in
https://hexagonmath.org/2701.01268v1, Section 4.

In dimension d, H(s) is the volume of the target set inside the simplex of
radius sT divided by the volume of the whole simplex of radius T. The paper's
weighted integral supplies the hypothesis 'weight', after slicing. No sieve
estimate, prime-gap assertion or measure-theoretic change of variables is assumed
to have been verified by this file.
-/

open MeasureTheory Set
public section
namespace GapDensity

/-- The only properties of a normalized cumulative volume needed below. -/
structure Bounds (d : ℕ) (H : ℝ → ℝ) : Prop where
  integrable : IntervalIntegrable H volume 0 1
  cap : ∀ s ∈ Icc (0 : ℝ) 1, H s ≤ s ^ d
  total : ∀ s ∈ Icc (0 : ℝ) 1, H s ≤ H 1

/-- Integrate the simplex cap up to r, then the constant cap. -/
theorem cut {d : ℕ} {H : ℝ → ℝ} (bounds : Bounds d H)
    (r : ℝ) (hr : r ∈ Icc (0 : ℝ) 1) :
    (∫ s in (0 : ℝ)..1, H s) ≤ r ^ (d+1) / (d+1 : ℝ) + (1-r) * H 1 := by
  have hu : r ∈ uIcc (0 : ℝ) 1 := by rwa [uIcc_of_le zero_le_one]
  have left := bounds.integrable.mono_set (uIcc_subset_uIcc_left hu)
  have right := bounds.integrable.mono_set (uIcc_subset_uIcc_right hu)
  have hpow : IntervalIntegrable (fun x : ℝ => x ^ d) volume 0 r :=
    (continuous_id.pow d).intervalIntegrable 0 r
  have h₁ := intervalIntegral.integral_mono_on hr.1 left hpow
    (fun s hs => bounds.cap s ⟨hs.1, hs.2.trans hr.2⟩)
  have h₂ := intervalIntegral.integral_mono_on hr.2 right
    (intervalIntegrable_const (c := H 1))
    (fun s hs => bounds.total s ⟨hr.1.trans hs.1, hs.2⟩)
  rw [← intervalIntegral.integral_add_adjacent_intervals left right]
  simpa only [integral_pow, zero_pow (Nat.succ_ne_zero d), sub_zero,
    intervalIntegral.integral_const, smul_eq_mul] using add_le_add h₁ h₂

theorem two {H : ℝ → ℝ} (bounds : Bounds 2 H)
    (weight : 1 / (300 : ℝ) ≤ 3 * ∫ s in (0 : ℝ)..1, H s) :
    1 / (880 : ℝ) < H 1 := by
  have u := cut bounds (1/30) (by constructor <;> norm_num)
  norm_num at u
  linarith only [weight, u]

theorem three {H : ℝ → ℝ} (bounds : Bounds 3 H)
    (weight : 1 / (35990 : ℝ) ≤ 4 * ∫ s in (0 : ℝ)..1, H s) :
    1 / (141890 : ℝ) < H 1 := by
  have u := cut bounds (69/3599) (by constructor <;> norm_num)
  norm_num at u
  linarith only [weight, u]

theorem four {H : ℝ → ℝ} (bounds : Bounds 4 H)
    (weight : 1 / (6210820 : ℝ) ≤ 5 * ∫ s in (0 : ℝ)..1, H s) :
    1 / (30720404 : ℝ) < H 1 := by
  have u := cut bounds (1896/141155) (by constructor <;> norm_num)
  norm_num at u
  linarith only [weight, u]

/-- Using just the polynomial premise from the author's two-dimensional result. -/
theorem fromPolynomial (t : ℝ) (ht : 0 ≤ t)
    (weight : 1 / (300 : ℝ) ≤ 3*t^2 - 2*t^3) : 1 / (880 : ℝ) < t^2 := by
  have a := mul_nonneg (sq_nonneg (t - 1/30)) (show 0 ≤ 2*t+1/30 by linarith)
  linarith only [a, weight]

/-- The next reciprocal cannot follow from the polynomial premise alone. -/
theorem endpoint :
    ∃ t ∈ Icc (0 : ℝ) 1, 1 / (300 : ℝ) ≤ 3*t^2 - 2*t^3 ∧ t^2 < 1 / 879 := by
  exact ⟨20/593, by constructor <;> norm_num, by norm_num, by norm_num⟩

#print axioms cut
#print axioms two
#print axioms three
#print axioms four
#print axioms fromPolynomial
#print axioms endpoint
end GapDensity
