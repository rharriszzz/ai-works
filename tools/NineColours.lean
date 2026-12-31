import EarthMoon
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FunProp
import Mathlib.Data.Fin.VecNotation

/-!
# A lower bound in the same model as Volec's upper bound

Use the EarthMoonRevised certificate in Zenodo 25842339 with Lean 4.34.1.
These two drawings of Thom Sulanke's graph are the ones in the interactive.
The only numerical checks use the Lean kernel on finite sets and integers.
-/

namespace NineColours
open SimpleGraph

set_option maxHeartbeats 8000000
set_option maxRecDepth 8192

abbrev V := Fin 11
abbrev Grid := ℤ × ℤ
abbrev Plane := ℝ × ℝ

def earth : V → Grid :=
  ![(0, 0), (341, 376), (718, 209), (923, 718), (1000, 0), (1000, 1000),
    (758, 591), (575, 492), (486, 228), (77, 265), (0, 1000)]
def moon : V → Grid :=
  ![(0, 0), (187, 268), (835, 80), (278, 658), (298, 445), (1000, 0),
    (176, 85), (136, 774), (87, 1000), (496, 334), (503, 150)]

-- Bit j of row i records the edge i--j once, with i < j.
def earthRows : V → ℕ := ![1552, 932, 144, 96, 992, 1728, 128, 0, 512, 0, 0]
def moonRows : V → ℕ := ![494, 1112, 1896, 1936, 1024, 256, 1024, 256, 0, 1024, 0]

abbrev layer (rows : V → ℕ) := SimpleGraph.fromRel fun i j : V => (rows i).testBit j.val = true
abbrev both := layer earthRows ⊔ layer moonRows

def det (a b c : Grid) : ℤ :=
  (b.1-a.1)*(c.2-a.2) - (b.2-a.2)*(c.1-a.1)

def pt (a : Grid) : Plane := (a.1, a.2)
def line (a b : Plane) (t : ℝ) : Plane :=
  ((1-t)*a.1+t*b.1, (1-t)*a.2+t*b.2)
def side (a b c : Plane) : ℝ :=
  (b.1-a.1)*(c.2-a.2) - (b.2-a.2)*(c.1-a.1)

lemma side_cast (a b c : Grid) : side (pt a) (pt b) (pt c) = (det a b c : ℝ) := by
  simp [side, pt, det]

lemma on_line (a b : Plane) (t : ℝ) : side a b (line a b t) = 0 := by
  unfold side line
  dsimp
  ring

lemma mix_pos {x y t : ℝ} (hx : 0 < x) (hy : 0 < y) (ht : t ∈ Set.Icc (0:ℝ) 1) :
    0 < (1-t)*x + t*y := by
  rcases ht.1.eq_or_lt with e | e
  · rw [← e]
    simpa using hx
  exact add_pos_of_nonneg_of_pos (mul_nonneg (sub_nonneg.mpr ht.2) hx.le) (mul_pos e hy)

-- A closed segment on one strict side of the other edge cannot intersect it.
lemma separate (a b c d : Grid) (t u : ℝ) (hu : u ∈ Set.Icc (0:ℝ) 1)
    (h : 0 < det a b c * det a b d) :
    line (pt a) (pt b) t ≠ line (pt c) (pt d) u := by
  intro eq
  have hx : 0 < side (pt a) (pt b) (pt c) * side (pt a) (pt b) (pt d) := by
    rw [side_cast, side_cast]
    exact_mod_cast h
  have hz := on_line (pt a) (pt b) t
  rw [eq] at hz
  let x := side (pt a) (pt b) (pt c)
  let y := side (pt a) (pt b) (pt d)
  have mix : (1-u)*x + u*y = 0 := by
    rw [← hz]
    unfold x y side line
    dsimp
    ring
  rcases mul_pos_iff.mp hx with hpos | hneg
  · exact (mix_pos hpos.1 hpos.2 hu).ne mix.symm
  · have hn := mix_pos (neg_pos.mpr hneg.1) (neg_pos.mpr hneg.2) hu
    change 0 < (1-u)*(-x)+u*(-y) at hn
    rw [mul_neg, mul_neg, ← neg_add, mix, neg_zero] at hn
    exact lt_irrefl _ hn

def draw (p : V → Grid) (g : SimpleGraph V)
    (unique : ∀ i j, p i = p j → i = j)
    (avoid : ∀ i j, g.Adj i j → ∀ k, k ≠ i → k ≠ j → det (p i) (p j) (p k) ≠ 0)
    (apart : ∀ i j, g.Adj i j → ∀ k l, g.Adj k l → i ≠ k → i ≠ l → j ≠ k → j ≠ l →
      0 < det (p i) (p j) (p k) * det (p i) (p j) (p l) ∨
      0 < det (p k) (p l) (p i) * det (p k) (p l) (p j)) : EM.Drawing g where
  point i := pt (p i)
  inj := by
    intro i j h
    apply unique
    apply Prod.ext
    · exact_mod_cast (show ((p i).1 : ℝ) = ((p j).1 : ℝ) from congrArg Prod.fst h)
    · exact_mod_cast (show ((p i).2 : ℝ) = ((p j).2 : ℝ) from congrArg Prod.snd h)
  curve i j := line (pt (p i)) (pt (p j))
  cont := by intros; unfold line; fun_prop
  start := by intros; simp [line]
  stop := by intros; simp [line]
  avoid := by
    rintro i j k hij hki hkj ⟨t, _, eq⟩
    have h := on_line (pt (p i)) (pt (p j)) t
    rw [eq, side_cast] at h
    exact avoid i j hij k hki hkj (by exact_mod_cast h)
  apart := by
    intro i j k l hij hkl hik hil hjk hjl
    apply Set.disjoint_left.mpr
    rintro _ ⟨t, ht, rfl⟩ ⟨u, hu, eq⟩
    rcases apart i j hij k l hkl hik hil hjk hjl with h | h
    · exact separate _ _ _ _ t u hu h eq.symm
    · exact separate _ _ _ _ u t ht h eq

def earthMap := draw earth (layer earthRows) (by decide +kernel)
  (by decide +kernel) (by decide +kernel)
def moonMap := draw moon (layer moonRows) (by decide +kernel)
  (by decide +kernel) (by decide +kernel)

def paint : V → Fin 9 := ![0, 1, 2, 3, 4, 5, 6, 7, 6, 7, 8]

theorem nine : both.Colorable 9 :=
  ⟨Coloring.mk paint (by
    have h : ∀ i j, both.Adj i j → paint i ≠ paint j := by decide +kernel
    exact fun {i j} => h i j)⟩

def first (i : Fin 8) : V := ⟨i.val, by omega⟩

theorem no_eight : ¬ both.Colorable 8 := by
  rintro ⟨c⟩
  have clique : ∀ i j : Fin 8, i ≠ j → both.Adj (first i) (first j) := by decide +kernel
  have inj : Function.Injective (fun i => c (first i)) := by
    intro i j h
    exact by_contra fun ne => c.valid (clique i j ne) h
  have avail (i : V) (hi : 8 ≤ i.val) : c i = c 6 ∨ c i = c 7 := by
    obtain ⟨j,h⟩ := Finite.surjective_of_injective inj (c i)
    have links : ∀ i : V, 8 ≤ i.val → ∀ j : Fin 8, j.val < 6 → both.Adj (first j) i := by
      decide +kernel
    have large : 6 ≤ j.val := by
      exact le_of_not_gt fun hj => c.valid (links i hi j hj) h
    have : j = 6 ∨ j = 7 := by omega
    rcases this with rfl | rfl
    · exact Or.inl h.symm
    · exact Or.inr h.symm
  have h8 : c 8 = c 6 := (avail 8 (by decide)).resolve_right (c.valid (by decide +kernel))
  have h9 : c 9 = c 7 := (avail 9 (by decide)).resolve_left fun h =>
    c.valid (show both.Adj 9 8 by decide +kernel) (h.trans h8.symm)
  rcases avail 10 (by decide) with h | h
  · exact c.valid (show both.Adj 10 6 by decide +kernel) h
  · exact c.valid (show both.Adj 10 9 by decide +kernel) (h.trans h9.symm)

theorem example_needs_nine : both.chromaticNumber = 9 :=
  (chromaticNumber_eq_iff_colorable_not_colorable (G := both) (n := 8)).2 ⟨nine, no_eight⟩

theorem bounds : 9 ≤ EM.chi₂ ∧ EM.chi₂ ≤ 11 := by
  refine ⟨?_, EM.chi₂_le_eleven⟩
  have h : EM.Drawn both := ⟨_, _, ⟨earthMap⟩, ⟨moonMap⟩, le_rfl⟩
  rw [← example_needs_nine]
  unfold EM.chi₂
  exact le_iSup_of_le 11 (le_iSup_of_le both (le_iSup_of_le h le_rfl))

#print axioms example_needs_nine
#print axioms bounds

end NineColours
