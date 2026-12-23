# New Homes Explorer

2026-10-31: shared artwork/header and chart polish, with usable postal-area
filter widths on phones; see [Visual polish](VISUAL_POLISH.md). Publication pending.

2026-10-30: matching tab icon and social preview added; see [branding](BRANDING.md).

2026-10-30: approved landing-page icon option 1 pairs an architectural plan with
a finished home (`assets/icons/new-homes.png`). It conveys plan-to-built comparison,
without implying the built home performs better. Applied locally; Published 2026-10-30.

`newhomes.html` — how energy-efficient Canada's **new** homes actually are, built
from the same NRCan EnerGuide/ERS open data as the Retrofit Explorer, but using
the **new-construction** evaluation types instead of the retrofit ones:

- **P ("Plan")** — the home *as designed*, evaluated from architectural plans
  before construction;
- **N ("As-built")** — the home *as built*, evaluated and blower-door tested
  after construction.

One row per finished, tested new home (N), with its matching plan record (P)
left-joined so as-designed vs as-built can be compared. Homes with a plan file
but no as-built record are excluded. New construction is small (~30k homes/yr,
~300k total), so the pipeline pairs everything in memory.

**Live:** https://ottawavisuals.github.io/Energy/newhomes

## Pipeline

```
Python/newhomes_pipeline.py     # ERS raw CSVs (C:\ERS\<year>.csv), filtered to
                                #   P/N -> per-province parquet
Python/newhomes_precompute.py   # parquet -> newhomes_json/ (province summaries)
                                #          + newhomes_fsa/ (per-FSA drill-down)
```

Same architecture as the Retrofit Explorer (see [RETROFITS.md](RETROFITS.md) for
the shared conventions: FSA handling, unit conversions, BASE_URL fetch pattern).
Data trees are fully separate: `newhomes_json/` + `newhomes_fsa/` vs the
retrofit `province_json/` + `fsa_json/`.

## Notes

- **ENERGY STAR template files (Ontario).** 45,894 Ontario evaluations carry the
  upgrade package `ESTARcchtPres` and a floor area of exactly 338 m². We read
  them as one reference house filed for many real homes; **NRCan has not
  confirmed this.** `blank_template_values()` (Python) and
  `blankTemplateValues()` (page) blank their floor area, energy use per m²,
  GHG and insulation values, so those medians and charts leave them out. They
  still count in the number of homes and in every other chart. The other 2,550
  files on the same path have real, varied floor areas and are kept as they are.
  In `newhomes_insights.py`, a postal area with fewer than 30 other homes shows
  no energy use per m².
- Tier / ACH / ERS-rating availability varies by audit year — the page states
  year coverage per metric.
- **NBC 9.36 tier coverage varies enormously by province, and is effectively
  zero in Ontario and Québec** — ON has 0 tiered evaluations out of 70,568, QC
  1 out of 2,577, versus 25% in Alberta and 22% in BC. Both provinces regulate
  new-construction energy performance under their own codes rather than
  adopting the NBC tier ladder, so `ENERGYPERFORMANCETIER` arrives blank. This
  is a source gap, not a pipeline fault — the same extraction populates every
  other province.

  `renderTierSection()` handles it: below `TIER_MIN` (50) tiered evaluations,
  the two tier charts are suppressed via `TIER_SUPPRESSED` and a `#tier-empty`
  card explains the counts and the reason. The floor exists because QC's single
  tiered home would otherwise render a one-bar "distribution" at 100%. **Any
  new tier chart must check `TIER_SUPPRESSED` too.**
- Refreshes with the same ERS CSV drops as the Retrofit Explorer (no separate
  download); rerun the two scripts above after `ers_web_pipeline.py`'s source
  files update.

## Published-size trim (2026-11-09)

`newhomes_fsa/` was 139 MiB, over a quarter of it dead weight against GitHub Pages' 1 GB limit. `Python/newhomes_precompute.py` now ships 26 of the 102 columns (`_FSA_SHIPPED`): the ones `newhomes.html` and `newhomes_insights.py` read, audited including the `col('X')` and `p.col` keys. The other 76 (`Designed_*` twins of fuels, heat-loss parts, insulation and heat-pump fields, `GHG<fuel>`, `HeatLoss*`, `HeatAFUE`, `HPCOP` and similar) stay in `FSA_COLS_ALL`; add a name to `_FSA_SHIPPED` and re-run to ship it. Floats are also rounded by magnitude (>=100 whole, 10-100 one decimal, <10 two). Result: 139 to 39 MiB, rows and `_index.json` unchanged, largest value change 0.5. Not run in a browser.
