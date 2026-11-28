# Data dictionary — case A2

## Files

- `Experiment_1.xlsx`
- `Experiment_2.xlsx`

## Experiment_1.xlsx

Sheets: `B73 Short`, `B73 Long`, `SB Short`, `SB Long`, `Sheet5`.

Each of the first four sheets contains three blocks stacked vertically, in this order:
`No Alteration`, `Fungicide`, `Pre Soak`. Each block contains a Germination grid
and a Fungal Growth grid. Each grid is 6 rows by 12 columns, 72 cells.

Cell values in the grids: `1` = positive, `0` = negative. Values are stored as numbers.

`Sheet5` contains two blocks, `B73 Untreated` and `Sugar Bun Untreated`, each with
a Germination grid and a Fungal Growth grid in the same 6 by 12 layout.

Codes:
- Protocol: `Short`, `Long`.
- Genotype: `B73`, `SB` (Sugar Bun).
- Block: `No Alteration`, `Fungicide`, `Pre Soak`.
- Units: counts of seeds (wells). No other units are present in this file.

## Experiment_2.xlsx

One sheet, `Sheet1`. Data are arranged in blocks, one block per seed source and
genotype. Each block header names the seed source and the genotype.

Each block contains a Germinated grid (4 rows by 6 columns) and a Contaminated
grid (4 rows by 6 columns), 24 wells per block. Cell values are the text
characters `1` and `0` (stored as text, not as numbers).

Codes:
- Seed source: `CL21`, `CL22`, `GH21/22`, `MX21/22`.
- Genotype: `B73`, `Mo17`, `B73 x Mo17`, `Mo17 x B73`.
- Units: counts of seeds (wells). No other units are present in this file.
