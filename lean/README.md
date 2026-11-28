# Lean formalization

Pinned Lean 4.19.0, no third-party mathematical dependencies. From the root:

```sh
lake update
lake build
lake env lean lean/EpistemicArchive.lean
```

The source contains the full two-bit equilibrium equivalence, XOR reference cancellation, one-error majority recovery, the Hamming triangle and separation lemmas, affine coset disjointness, common-mode ambiguity, trace equivalence, a weighted two-stage algebraic identity, and an exact numerical scoring-rule counterexample. The two-stage algebraic identity is not a proof of minimax optimality, and the exact rational comparison is not a proof of propriety. Axiom dependencies are printed explicitly. CI is the authoritative record of compilation; the initial setup run failed before checking Lean because the Lake manifest was missing. The new workflow explicitly installs the pinned toolchain and runs lake update.

The general information-theoretic, statistical minimax, and Fourier/PDE proofs are not formalized. This scope distinction is deliberate.
