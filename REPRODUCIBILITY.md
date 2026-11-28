# Reproduction instructions

Use Node.js 20+ and run `node experiments/reproduce.mjs` at the repository root. It rewrites `data/reproduction-results.json` and exits nonzero on any failed assertion. The numerical work was newly executed during reconstruction in a JavaScript runtime, not recovered from the original Python sessions. CSV and SVG snapshots were generated from that execution; `data/affine_original.csv` preserves the chart printed in the chat and `data/affine_recomputed.csv` is calculated anew. The Fourier test uses the algebraic conjugate to avoid cancellation and visits 16,785,408 nonzero modes. No physical experiment or full PDE proof is implied.

Open `interactive/index.html` locally for the two reconstructed calculators. See `figures/README.md` for reconstructed SVGs. The original inline widgets, screenshots, exact early transcript, original code and citation metadata were not recoverable. The report Markdown is the recovered rendered report text; it is not the original backing JSON.

Lean: follow the instructions in `lean/README.md`. CI must actually pass before any proof is promoted to formally verified.

## Additional commands

Run `python experiments/independent.py` with Python 3.11+ (standard library only). It writes `data/independent-results.json`. To generate PNG figures, install `cairosvg==2.7.1` and run `python experiments/render_figures.py`. The CI workflow generates and uploads these outputs. The 65 recovered original-report source URLs are preserved separately from the archive-derived link list. See `audit/lean-verification.md` for the observed successful formal build.
