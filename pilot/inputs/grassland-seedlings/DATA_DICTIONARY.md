# Data dictionary — case C1

## Files

- `survival_data.csv` — 10,563 rows, 13 columns.
- `species_traits_all.csv` — 16 rows, 11 columns.
- `plot_richness.csv` — 288 rows, 2 columns.
- `siteNMDS.csv` — 2,606 rows, 111 columns.

## survival_data.csv

Columns, in file order:
- `species`: 5-letter species code (16 values).
- `functional`: `forb` or `grass`.
- `treatment`: `C`, `I`, or `IF`.
- `stage`: `E` or `M`.
- `replicate`: `a`, `b`, or `c`.
- `plantnumber`: identifying number for each plant in the plot (1–6).
- `plotnumber `: experimental plot (1–288). Note: the header in the file
  carries a trailing space after `plotnumber`.
- `awMPD`: abundance-weighted mean phylogenetic distance (numeric, unitless).
- `moisture`: moisture level of the plot (percent).
- `lightavailable`: percentage of available light through the canopy (percent).
- `heightinitial`: seedling height when planted (mm).
- `date`: time period of the observation (1–7).
- `survived`: whether the seedling was alive (`1`) or dead (`0`).

Codes: `C` = control, `I` = insecticide, `IF` = insecticide + fungicide;
`E` = early-successional site, `M` = mid-successional site.

## species_traits_all.csv

Columns, in file order:
- `species`: full species name (16 values).
- `funcgroup`: `Forb` or `Grass`.
- `LDMC`: mean leaf dry matter content (mg g-1).
- `leaf_area`: mean leaf area (mm2).
- `SLA`: mean specific leaf area (mm2 mg-1).
- `N`: mean leaf nitrogen content (percent).
- `P`: mean leaf phosphorus content (percent).
- `leaf_dry_mass`: mean dry mass of a leaf (g).
- `leaf_fresh_mass`: mean fresh mass of a leaf (g).
- `height`: mean height of plant (cm).
- `seed_mass`: mean mass of a single seed (g).

## plot_richness.csv

Columns: `plotnumber` (experimental plot, 1–288), `richness` (number of
species naturally occurring in the plot, count).

## siteNMDS.csv

Columns: `number` (row number), `Plot` (plot code), `group` (`Early` or
`Mid`), `exp` (`Old_fields` or `MechER`), followed by 107 species columns.
Values in the species columns are percent cover of that species in the plot.
