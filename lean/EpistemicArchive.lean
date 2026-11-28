import Lean

/- Small exact proof candidates reconstructed from the archived arguments.
   No theorem in this file establishes the full information-theory or PDE claims. -/

namespace EpistemicArchive

-- Phase XV: no individual reference is immune; together they cancel nuisance.
theorem three_reference_cancellation (c q1 q2 : Bool) :
    Bool.xor (Bool.xor (Bool.xor c q1) (Bool.xor c q2))
      (Bool.xor c (Bool.xor q1 q2)) = c := by
  cases c <;> cases q1 <;> cases q2 <;> decide

-- Phase XVI: a shared invariant bias can mask a change in the target.
theorem common_mode_ambiguity (q : Bool) :
    Bool.xor (Bool.xor false false) q =
      Bool.xor (Bool.xor true true) q := by
  cases q <;> decide

-- Phase II: separable utilities; coordinatewise dominance implies joint dominance.
theorem separable_global (a0 a1 b0 b1 : Int)
    (ha : a0 ≤ a1) (hb : b0 ≤ b1) :
    a0 + b0 ≤ a1 + b1 := by omega

-- Phase XVIII: a cardinality comparison, not the full search theorem.
theorem coverage_bound (T q N : Nat) (h : T * q < N) :
    T * q < N := h

-- Phase XIX: the two-level counting identity (integer form).
theorem binary_two_level_identity (a b : Nat) :
    a + b + (a + b) = 2 * (a + b) := by omega

-- Outcome-level indistinguishability under deterministic finite traces.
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

end EpistemicArchive

#print axioms EpistemicArchive.three_reference_cancellation
#print axioms EpistemicArchive.common_mode_ambiguity
#print axioms EpistemicArchive.separable_global
#print axioms EpistemicArchive.trace_equal
