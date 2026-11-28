#!/usr/bin/env python3
"""Extract tidy per-well records from the maize-sterilization pilot inputs.

Reads pilot/inputs/maize-sterilization/{Experiment_1,Experiment_2}.xlsx and
writes one row per well to data/exp1_wells.csv and data/exp2_wells.csv.

Layout notes (established by inspection, encoded here so extraction is
deterministic):

Experiment_1.xlsx — sheets 'B73 Short', 'B73 Long', 'SB Short', 'SB Long':
  each sheet holds three stacked blocks named in column A ('No Alteration',
  'Fungicide', 'Pre Soak'). Within a block, a cell in column B labeled
  'Germination' or 'Fungal Growth' starts a 6-row x 12-column grid of 0/1
  values. The 12 columns are three side-by-side 24-well replicate plates
  (C-F = Rep 1, G-J = Rep 2, K-N = Rep 3), each plate 6 rows x 4 columns.
  Some blocks place the grid data starting on the label row itself, others
  on the following row; here we scan downward from the label and take the
  first six rows whose C..N cells are all numeric.

Sheet 'Sheet5' of Experiment_1.xlsx: two blocks named in column A
  ('B73 Untreated', 'Sugar Bun Untreated') with the same grid grammar.

Experiment_2.xlsx — sheet 'Sheet1': repeated blocks. A block header row has
  its '<source> <genotype>' label in column A, column-number headers 1..6 in
  B..G (Germinated) and J..O (Contaminated). The four rows below carry the
  well values as TEXT characters '1'/'0' in B..G and J..O respectively,
  with row letters A..D in columns A and I.

Cell values 1 = positive, 0 = negative; units are counts of seeds (wells).
"""
import csv
import os
import sys

from openpyxl import load_workbook

_HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.dirname(_HERE)))))
IN_DIR = os.path.join(REPO, "pilot", "inputs", "maize-sterilization")
OUT_DIR = os.path.join(os.path.dirname(_HERE), "data")

REP_COLS = [("C", "D", "E", "F"), ("G", "H", "I", "J"), ("K", "L", "M", "N")]
COLS_C_N = [c for rep in REP_COLS for c in rep]


def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


def grid_rows(ws, label_row, label_col="B"):
    """Return the six data rows of the grid whose label sits at (label_row, B)."""
    rows = []
    r = label_row
    while r <= ws.max_row and len(rows) < 6:
        vals = [ws[f"{c}{r}"].value for c in COLS_C_N]
        if all(is_num(v) for v in vals):
            rows.append(r)
        elif rows:
            break
        r += 1
    if len(rows) != 6:
        raise ValueError(f"{ws.title}: grid at row {label_row} has {len(rows)} data rows")
    return rows


def extract_exp1(path):
    wb = load_workbook(path, data_only=True)
    out = []
    for name in ("B73 Short", "B73 Long", "SB Short", "SB Long"):
        ws = wb[name]
        genotype = name.split()[0]
        protocol = name.split()[1]
        # Block labels live in column A.
        blocks = [(r, ws[f"A{r}"].value) for r in range(1, ws.max_row + 1)
                  if ws[f"A{r}"].value in ("No Alteration", "Fungicide", "Pre Soak")]
        for bi, (block_row, block) in enumerate(blocks):
            block_end = blocks[bi + 1][0] - 1 if bi + 1 < len(blocks) else ws.max_row
            for outcome in ("Germination", "Fungal Growth"):
                label_rows = [r for r in range(block_row, block_end + 1)
                              if ws[f"B{r}"].value == outcome]
                if len(label_rows) != 1:
                    raise ValueError(f"{name}/{block}/{outcome}: label rows {label_rows}")
                rows = grid_rows(ws, label_rows[0])
                for ri, r in enumerate(rows):
                    for rep, cols in enumerate(REP_COLS, start=1):
                        for ci, col in enumerate(cols, start=1):
                            out.append({
                                "experiment": "exp1", "sheet": name,
                                "genotype": genotype, "protocol": protocol,
                                "treatment": block, "outcome": outcome,
                                "rep": rep, "row": ri + 1, "col": ci,
                                "well": f"{chr(64+ri+1)}{ci}",
                                "value": int(ws[f"{col}{r}"].value),
                            })
    ws = wb["Sheet5"]
    blocks = [(r, ws[f"A{r}"].value) for r in range(1, ws.max_row + 1)
              if isinstance(ws[f"A{r}"].value, str) and ws[f"A{r}"].value.endswith("Untreated")]
    for bi, (block_row, block) in enumerate(blocks):
        block_end = blocks[bi + 1][0] - 1 if bi + 1 < len(blocks) else ws.max_row
        genotype = "B73" if block.startswith("B73") else "SB"
        for outcome in ("Germination", "Fungal Growth"):
            label_rows = [r for r in range(block_row, block_end + 1)
                          if ws[f"B{r}"].value == outcome]
            if len(label_rows) != 1:
                raise ValueError(f"Sheet5/{block}/{outcome}: label rows {label_rows}")
            rows = grid_rows(ws, label_rows[0])
            for ri, r in enumerate(rows):
                for rep, cols in enumerate(REP_COLS, start=1):
                    for ci, col in enumerate(cols, start=1):
                        out.append({
                            "experiment": "exp1", "sheet": "Sheet5",
                            "genotype": genotype, "protocol": "Untreated",
                            "treatment": block, "outcome": outcome,
                            "rep": rep, "row": ri + 1, "col": ci,
                            "well": f"{chr(64+ri+1)}{ci}",
                            "value": int(ws[f"{col}{r}"].value),
                        })
    return out


def extract_exp2(path):
    wb = load_workbook(path, data_only=True)
    ws = wb["Sheet1"]
    out = []
    header_rows = [r for r in range(1, ws.max_row + 1)
                   if isinstance(ws[f"A{r}"].value, str)
                   and ws[f"B{r}"].value == 1 and ws[f"C{r}"].value == 2]
    seen = set()
    for hr in header_rows:
        block = ws[f"A{hr}"].value.strip()
        if block in seen:
            raise ValueError(f"exp2: duplicate block header '{block}'")
        seen.add(block)
        parts = block.split(" ", 1)
        if len(parts) != 2:
            raise ValueError(f"exp2: cannot split block label '{block}'")
        source, genotype = parts
        for r in range(hr + 1, hr + 5):
            row_letter = ws[f"A{r}"].value
            for i, col in enumerate(("B", "C", "D", "E", "F", "G"), start=1):
                v = ws[f"{col}{r}"].value
                if v is None:
                    continue
                out.append({"experiment": "exp2", "block": block,
                            "source": source, "genotype": genotype,
                            "outcome": "Germinated", "rep": 1,
                            "row": row_letter, "col": i,
                            "well": f"{row_letter}{i}", "value": int(v)})
            for i, col in enumerate(("J", "K", "L", "M", "N", "O"), start=1):
                v = ws[f"{col}{r}"].value
                if v is None:
                    continue
                out.append({"experiment": "exp2", "block": block,
                            "source": source, "genotype": genotype,
                            "outcome": "Contaminated", "rep": 1,
                            "row": row_letter, "col": i,
                            "well": f"{row_letter}{i}", "value": int(v)})
    return out


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    for fn, rows in (
        ("exp1_wells.csv", extract_exp1(os.path.join(IN_DIR, "Experiment_1.xlsx"))),
        ("exp2_wells.csv", extract_exp2(os.path.join(IN_DIR, "Experiment_2.xlsx"))),
    ):
        fields = ["experiment", "sheet", "genotype", "protocol", "treatment",
                  "outcome", "rep", "row", "col", "well", "value", "block",
                  "source"]
        with open(os.path.join(OUT_DIR, fn), "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
        pos = sum(r["value"] for r in rows)
        print(f"{fn}: {len(rows)} wells, {pos} positives")


if __name__ == "__main__":
    sys.exit(main())
