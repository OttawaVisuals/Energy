# New Homes Explorer

**Page:** [newhomes.html](../newhomes.html) · **Live:** https://ottawavisuals.github.io/Energy/newhomes

How energy-efficient Canada's **new** homes are, from the same NRCan EnerGuide/ERS
open data as the Retrofit Explorer, using the new-construction evaluation types:

- **P ("Plan")**: the home as designed, evaluated from plans before construction.
- **N ("As-built")**: the home as built, evaluated and blower-door tested.

One row per finished, tested home (N), with its plan record (P) joined where it exists.
Homes with a plan but no as-built record are excluded.

## Pipeline

```
Python/newhomes_pipeline.py     # ERS raw CSVs (C:\ERS\<year>.csv), filtered to P/N
                                #   -> per-province parquet
Python/newhomes_precompute.py   # parquet -> newhomes_json/ (province summaries)
                                #          + newhomes_fsa/ (per postal area)
Python/newhomes_insights.py     # -> newhomes_json/insights.json + insights_fsa.json
```

Shared conventions (postal areas, unit conversions, fetch pattern) are in
[RETROFITS.md](RETROFITS.md). The data trees are separate from the retrofit ones.

`newhomes_fsa/` ships only the columns the pages read (`_FSA_SHIPPED`). To ship another,
add its name there and re-run. Floats are rounded by size: 100 and over to a whole
number, 10-100 to one decimal, under 10 to two.

**Refresh:** re-run the scripts after new ERS year files arrive.

## Rules and assumptions

- **ENERGY STAR template files (Ontario).** 45,894 evaluations carry the upgrade package
  `ESTARcchtPres` and a floor area of exactly 338 m². We read them as one reference house
  filed for many real homes; **NRCan has not confirmed this.** `blank_template_values()`
  (Python) and `blankTemplateValues()` (page) blank their floor area, energy use per m²,
  GHG and insulation, so those charts leave them out. They still count in the number of
  homes and in every other chart. The other 2,550 files on the same path have varied floor
  areas and are kept. A postal area with fewer than 30 other homes shows no energy use per m².
- **`ERSRating` of 0 is a blank**, not a net-zero home: the file was rated on the older
  0-100 scale. It is nulled when loaded.
- **Few tier records in Ontario and Québec.** Ontario has 0 homes with an NBC 9.36 tier out
  of 70,568 and Québec 1 of 2,577, against 25% in Alberta and 22% in BC. We think this is
  because both provinces use their own energy codes; NRCan has not confirmed it. Below
  `TIER_MIN` (50) tiered homes, `renderTierSection()` hides the tier charts and shows the
  reason. Any new tier chart must check `TIER_SUPPRESSED`.

## Limitations

- **What the data can't tell us:** metered energy use, or anything about new homes that
  never had an EnerGuide evaluation.
- **What we assumed:** the template-file reading and the reason for missing tiers, above.
- **What would change the answer:** NRCan's reply on either point. Tier, airtightness and
  rating fields start in different years; the page states the years for each.
