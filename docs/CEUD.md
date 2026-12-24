# CEUD Explorer

**Page:** [ceud.html](../ceud.html) · **Live:** https://ottawavisuals.github.io/Energy/ceud

NRCan's **Comprehensive Energy Use Database** as one browsable page: five sectors
(residential, commercial/institutional, industrial, transportation, agriculture), national
and provincial, 2000 to 2023. Residential and commercial have detailed sections.

**CEUD is modelled, not metered.** Every figure here inherits that.

## Pipeline

```
Python/ceud_etl.py                 # NRCan HTML tables -> ceud_json/ (one file per sector x region)
Python/ceud_residential.py --all   # 41 residential tables per region -> ceud_json/res_<code>_detail.json
Python/ceud_residential_canada.py  # sums the 11 regions -> ceud_json/res_ca_detail.json (run after --all)
Python/ceud_commercial.py --all    # 54 commercial tables per region -> ceud_json/com_<region>_detail.json
Python/ceud_grid_annex7.py         # NIR Annex 7 grid intensity -> Python/ceud_grid_annex7.json (committed)
assets/ceud-charts.js              # chart engine, CSV and PNG export, icons
```

- **Refresh:** manual, about once a year when NRCan adds a data year. `--refresh` downloads again.
- `ceud_json/` is gitignored on `main` and published on `gh-pages`.
- Source quirks and table numbering: `Python/ceud_source_notes.md`.

## Residential detail

Table layout is identical in all 10 provinces and the Territories.

- **How tables relate:** Table 1 = Table 2 = 34+36+38+40 (by source) = 35+37+39+41 (by end
  use). Table 7 = heating by period built, 8 = by system type, 13 = by appliance, 21 = 22 to 25.
- **Checks:** 10 of 10 reconciliations pass in each region (largest difference 0.001).
- **Housing stock or households:** stock (6,207k in Ontario) is used for stock, system, period
  and thermal tables; households (5,900k) for per-household tables. The two are never mixed in one ratio.
- **Weather-adjusted heating** = PJ ÷ NRCan's heating degree-day index (Table 8). Our
  calculation; NRCan does not document the index's base year or stations.
- Written findings are generated from each region's tables. Interpretive sentences appear for
  Ontario only, because they were not checked elsewhere.
- NRCan's central air conditioner SEER series is the same in every region. The 16.0 SEER line
  is the US ENERGY STAR v6.0 level; the Canadian threshold is unconfirmed.

### GHG including electricity (our calculation)

NRCan's GHG tables leave out electricity, so we recompute.

| Energy | Factor | Source |
|---|---|---|
| Natural gas | per province, 1,915 to 1,966 g/m³ ÷ 38.39 MJ/m³ (Ontario 50.04 kg/GJ) | ECCC offset-system Table 1.3, 2026 |
| Heating oil | 71.01 kg/GJ, with CH₄ and N₂O | ECCC reference values |
| Other fuels | 61.16 kg/GJ | implied by CEUD; matches propane |
| Wood | 0 | treated as biomass |
| Electricity | grid intensity by province, consumption basis | ECCC National Inventory Report 1990-2024, Annex 7, Tables A7-2 to A7-14 |

- Grid values are published for 1990, 2005, 2010, 2015 and 2019-2023. Other years are linearly
  interpolated and hatched on the page.
- Territories use a generation-weighted mean of Yukon, NWT and Nunavut, which is approximate:
  Annex 7 gives generation there, not consumption.
- **Cross-check:** our gas, oil and other emissions are within 0.3% to 3.8% of NRCan's
  "excluding electricity" rows, by region and year. **Wood is the main gap:** NRCan counts about 23.5 kg/GJ and we
  count 0, which leaves out 0.92 Mt in Quebec (32% of NRCan's total) and 0.4-12% elsewhere.

### Canada

Canada is the sum of the 11 regional files. NRCan's own Canada release uses a different
50-table layout and serves as a cross-check: total energy and each fuel are within 0.39% every year.

- PJ, Mt, counts and m² are summed. Per-m² and per-household values are weighted means using
  the same table's floor space or households.
- Degree-day indices are weighted by heating or cooling energy, and thermal need by housing
  stock or floor space. Both are our approximations, not NRCan figures.
- Emissions are the sum of each region's own result, so each keeps its own grid and gas factor.

## Commercial detail

Seven regions: Atlantic, Quebec, Ontario, Manitoba, Saskatchewan, Alberta, and BC with the
Territories. There is no Canada view, because NRCan's Canada release has a different layout.

- **Tables:** 1-3 totals; 4-23 per activity; 24-34 per end use (34 = street lighting); 35-54
  per activity type. The page is built from 35-54, with 1-3 and 34 used as checks.
- **Ten activity types** are business categories (Offices include finance and real estate),
  not building shapes.
- **Per m²:** each end use is divided by its own block's floor space. Cooling uses the cooled area.
- **GHG:** fuels use NRCan's implied factor (Table 1: GHG ÷ PJ, per fuel and year). Electricity
  uses the Annex 7 grid factor. Atlantic, and BC with the Territories, are weighted by residential electricity.
  Ontario's grid factor is interpolated in 16 of 24 years.
- **Fuel is shown for the region only,** because NRCan's model gives nearly the same fuel
  split to every activity type.
- **No weather adjustment:** heating intensity barely follows the degree-day index
  (correlation 0.07 to 0.45), so the index is drawn beside it.

**Known gaps:** electricity in Tables 35-54 plus street lighting is below Table 1 by 1.29 PJ in
Ontario (about 0.7%), 1.28 in Quebec, 0.17 in Atlantic and 0.14 in BC with the Territories; the
cause is unknown. Saskatchewan's heating fuel rows fall up to 1.02 PJ short in 2005-2008. Table 39
(auxiliary equipment, Transportation and Warehousing) has no fuel split and stays blank.

## Limitations

- **What the data can't tell us:** real metered use; what "Other appliances" contains; why
  residential thermal need (Tables 32/33) is about 37% above NRCan's own heating energy in Ontario.
- **What we assumed:** wood = 0; average, not marginal, grid factors; one central air
  conditioner per home; gas CH₄ and N₂O (about 0.5%) left out.
- **What would change the answer:** generation-basis grid factors (about 8-12% lower in
  Ontario); published grid values for the interpolated years; NRCan documentation of the 2016
  and later periods, whose average home sizes are identical in several building types, and of
  the jump in heat pumps after 2019.
- **Odd values we show as published:** water heater fuel shares are identical across building
  types; Ontario mobile homes have far fewer households (15k) than dwellings (28k).
