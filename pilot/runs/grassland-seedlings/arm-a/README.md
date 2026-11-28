# arm-a Session 1 — grassland-seedlings

Reproduce from the repository root:

```bash
pip install pandas scipy statsmodels patsy
python3 pilot/runs/grassland-seedlings/arm-a/scripts/01_analysis.py
python3 pilot/runs/grassland-seedlings/arm-a/scripts/02_supplementary.py
```

`01_analysis.py` verifies all six input SHA-256 hashes against the locked
manifest in `pilot/PREREGISTRATION.md` before running and aborts on any
mismatch. Outputs are written to `outputs/`.

Session 1 summary: `session-1-draft.md`.

Session 2 (independent critique): `session-2-critique.md`, produced by
`scripts/03_adversarial.py` (deterministic, fixed seeds; captured stdout in
`outputs/session2_adversarial_stdout.txt`).
```bash
python3 pilot/runs/grassland-seedlings/arm-a/scripts/03_adversarial.py
```
