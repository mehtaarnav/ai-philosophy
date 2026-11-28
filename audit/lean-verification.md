# Observed Lean verification

The following build passed on GitHub Actions, not merely by inspection:

- Commit: [6b96672](https://github.com/mehtaarnav/ai-philosophy/commit/6b96672f23f41c79fc9271eb82319ebb8a150a90)
- [Run 46114317388](https://github.com/mehtaarnav/ai-philosophy/actions/runs/46114317388)
- Lean 4.19.0, Linux x86-64. Both numerical and Lean jobs completed successfully.
- `lake build` and `lake env lean lean/EpistemicArchive.lean` passed. Source placeholder and printed dependency checks passed.

| Theorem | Observed axiom dependencies |
|---|---|
| two_bit_equivalence | propext, Classical.choice, Quot.sound |
| three_reference_cancellation | none |
| majority_one_error | propext |
| hdist_triangle | propext, Classical.choice, Quot.sound |
| hamming_disjoint_balls | propext, Classical.choice, Quot.sound |
| affine_cosets_disjoint | Quot.sound |
| common_mode_ambiguity | none |
| trace_equal | propext |
| weighted_binary_two_stage | propext, Quot.sound |
| exact_information_aversion | none |

These are the standard logical axioms of Lean, not assumed research conclusions. No placeholder or unproved custom axiom was observed. The exact scope of the statements is defined in the source. The full partition generalization, information-theoretic minimax results, Fourier regularity theorem and Navier–Stokes estimates are not formally verified. The initial run failed at infrastructure setup and float-byte comparison; those problems were repaired before this successful run.
