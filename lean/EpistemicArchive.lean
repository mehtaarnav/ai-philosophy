import Lean

/- Core Lean proof reconstruction. No Mathlib dependency.
   These statements are exact but do not assert the full historical theorems. -/
namespace EpistemicArchive

-- Phase II: the complete two-coordinate equivalence (integer utilities and tilts).
def perturb (u : Bool → Bool → Int) (p q : Int) (x y : Bool) : Int :=
  u x y + (if x then p else 0) + (if y then q else 0)

def localMax (u : Bool → Bool → Int) (x y : Bool) : Prop :=
  u (!x) y ≤ u x y ∧ u x (!y) ≤ u x y

def globalMax (u : Bool → Bool → Int) (x y : Bool) : Prop :=
  ∀ a b, u a b ≤ u x y

def mixedDifference (u : Bool → Bool → Int) : Int :=
  u false false + u true true - u true false - u false true

theorem two_bit_equivalence (u : Bool → Bool → Int) :
    mixedDifference u = 0 ↔
    ∀ p q : Int, ∀ x y : Bool,
      localMax (perturb u p q) x y → globalMax (perturb u p q) x y := by
  constructor
  · intro h p q x y hl
    intro a b
    cases x <;> cases y <;> cases a <;> cases b <;>
      simp [mixedDifference, localMax, perturb] at * <;> omega
  · intro h
    by_cases he : mixedDifference u = 0
    · exact he
    · unfold mixedDifference at he ⊢
      by_cases hd : u false false + u true true > u true false + u false true
      · let p := u false false - u true false
        let q := u false false - u false true
        have hl : localMax (perturb u p q) false false := by
          simp [localMax, perturb, p, q] <;> omega
        have hg := h p q false false hl true true
        simp [perturb, p, q] at hg
        omega
      · let p := u false false - u true false
        let q := u true false - u true true
        have hl : localMax (perturb u p q) true false := by
          simp [localMax, perturb, p, q] <;> omega
        have hg := h p q true false hl false true
        simp [perturb, p, q] at hg
        omega

-- Phase XV: every individual reference has nuisance, but XOR cancels it.
theorem three_reference_cancellation (c q1 q2 : Bool) :
    Bool.xor (Bool.xor (Bool.xor c q1) (Bool.xor c q2))
      (Bool.xor c (Bool.xor q1 q2)) = c := by
  cases c <;> cases q1 <;> cases q2 <;> decide

def majority3 (a b c : Bool) : Bool :=
  (a && b) || (a && c) || (b && c)

theorem majority_one_error (c e1 e2 e3 : Bool)
    (h : (if e1 then 1 else 0) + (if e2 then 1 else 0) +
      (if e3 then 1 else 0) ≤ (1 : Nat)) :
    majority3 (Bool.xor c e1) (Bool.xor c e2) (Bool.xor c e3) = c := by
  cases c <;> cases e1 <;> cases e2 <;> cases e3 <;>
    simp [majority3, Bool.xor] at h ⊢

-- Hamming distance; unused length mismatch cases are explicitly defined.
def hdist : List Bool → List Bool → Nat
  | [], ys => ys.length
  | xs, [] => xs.length
  | a :: as, b :: bs => (if a = b then 0 else 1) + hdist as bs

theorem hdist_triangle (xs ys zs : List Bool)
    (hxy : xs.length = ys.length) (hyz : ys.length = zs.length) :
    hdist xs zs ≤ hdist xs ys + hdist ys zs := by
  induction xs generalizing ys zs with
  | nil =>
    cases ys with
    | nil =>
      cases zs with
      | nil => decide
      | cons z zs => simp at hyz
    | cons y ys => simp at hxy
  | cons x xs ih =>
    cases ys with
    | nil => simp at hxy
    | cons y ys =>
      cases zs with
      | nil => simp at hyz
      | cons z zs =>
        have hxy' : xs.length = ys.length := by simpa using hxy
        have hyz' : ys.length = zs.length := by simpa using hyz
        have ht := ih ys zs hxy' hyz'
        cases x <;> cases y <;> cases z <;> simp [hdist] <;> omega

theorem hamming_disjoint_balls (x y z : List Bool) (t : Nat)
    (hxz : x.length = z.length) (hzy : z.length = y.length)
    (hsep : 2 * t < hdist x y)
    (ha : hdist x z ≤ t) (hb : hdist z y ≤ t) : False := by
  have ht := hdist_triangle x z y hxz hzy
  omega

-- Phase XVI: the unknown nuisance space cannot contain the all-one vector.
abbrev Vec (n : Nat) := Fin n → Bool

def vxor {n : Nat} (x y : Vec n) : Vec n :=
  fun i => Bool.xor (x i) (y i)

def ones (n : Nat) : Vec n := fun _ => true

theorem affine_cosets_disjoint {n : Nat} (U : Vec n → Prop)
    (closed : ∀ x y, U x → U y → U (vxor x y))
    (exclude : ¬ U (ones n)) (u v : Vec n)
    (hu : U u) (hv : U v) (he : u = vxor (ones n) v) : False := by
  have h := closed u v hu hv
  have hh : vxor u v = ones n := by
    rw [he]
    funext i
    simp only [vxor, ones]
    cases v i <;> decide
  rw [hh] at h
  exact exclude h

theorem common_mode_ambiguity (q : Bool) :
    Bool.xor (Bool.xor false false) q =
      Bool.xor (Bool.xor true true) q := by
  cases q <;> decide

-- Phase XVII: equality of traces under a relation closed under all operations.
def trace {S A O : Type} (step : S → A → S) (obs : S → O) :
    S → List A → List O
  | s, [] => [obs s]
  | s, a :: as => obs s :: trace step obs (step s a) as

theorem trace_equal {S A O : Type} (step : S → A → S) (obs : S → O)
    (R : S → S → Prop)
    (hobs : ∀ s t, R s t → obs s = obs t)
    (hstep : ∀ s t a, R s t → R (step s a) (step t a))
    (s t : S) (h : R s t) (as : List A) :
    trace step obs s as = trace step obs t as := by
  induction as generalizing s t with
  | nil => simp [trace, hobs s t h]
  | cons a tail ih =>
    simp only [trace]
    rw [hobs s t h, ih (step s a) (step t a) (hstep s t a h)]

-- Phase XIX: algebraic specialization of the weighted formula, not its lower bound.
theorem weighted_binary_two_stage (a b : Nat) :
    min (a + b) (3 * b) = min a (2 * b) + b := by
  by_cases h : a ≤ 2 * b
  · have h' : a + b ≤ 3 * b := by omega
    simp [Nat.min_eq_left h, Nat.min_eq_left h']
  · have h' : 2 * b ≤ a := by omega
    have h'' : 3 * b ≤ a + b := by omega
    rw [Nat.min_eq_right h'', Nat.min_eq_right h']
    omega

-- Post-XIX: exact rational comparison, using the common scale 2*40^4.
-- x = 40*|2p-1|; the three posteriors have x=24,25,26.
def scoreA (x : Nat) : Nat := 2 * x^2 * 40^2
def scoreB (x : Nat) : Nat := x * 40^3 + x^4
def scoreH (x : Nat) : Nat := min (scoreA x) (scoreB x)

theorem exact_information_aversion :
    2 * scoreA 25 < scoreA 24 + scoreA 26 ∧
    2 * scoreB 25 < scoreB 24 + scoreB 26 ∧
    scoreH 24 + scoreH 26 < 2 * scoreH 25 := by decide

end EpistemicArchive

#print axioms EpistemicArchive.two_bit_equivalence
#print axioms EpistemicArchive.three_reference_cancellation
#print axioms EpistemicArchive.majority_one_error
#print axioms EpistemicArchive.hdist_triangle
#print axioms EpistemicArchive.hamming_disjoint_balls
#print axioms EpistemicArchive.affine_cosets_disjoint
#print axioms EpistemicArchive.common_mode_ambiguity
#print axioms EpistemicArchive.trace_equal
#print axioms EpistemicArchive.weighted_binary_two_stage
#print axioms EpistemicArchive.exact_information_aversion
