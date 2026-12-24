# Retrofit Explorer

**Page:** [retrofits.html](../retrofits.html) · **Live:** https://ottawavisuals.github.io/Energy/retrofits

Real Canadian home-energy retrofits, from NRCan's **EnerGuide Rating System (ERS)** open
audit data, 2004 to 2026. Pick a province, or a postal area, to see what homes changed and
what the audits say it saved.

**All energy figures are modelled in HOT2000, not metered.**

Related docs: [RETROFIT_COSTS.md](RETROFIT_COSTS.md) (cost and payback) ·
[RETROFIT_INSIGHTS.md](RETROFIT_INSIGHTS.md) (national page) · [NEWHOMES.md](NEWHOMES.md) (new homes) ·
[ERS_DATA_DICTIONARY.md](ERS_DATA_DICTIONARY.md) (every source column)

## Contents

- [Data source](#data-source)
- [How homes are matched](#how-homes-are-matched)
- [Pipeline](#pipeline)
- [Unit conversions](#unit-conversions)
- [GHG method](#ghg-method)
- [How each measure is flagged](#how-each-measure-is-flagged)
- [Heat pump data](#heat-pump-data)
- [Data files](#data-files)
- [Page code](#page-code)
- [Bin widths](#bin-widths)
- [Limitations](#limitations)

## Data source

[NRCan EnerGuide / ERS open data](https://open.canada.ca/data/en/dataset/0a7619fd-2ffe-44b5-9027-3dfcec0866fd),
yearly CSV files. Each record has 433 columns; the pipeline reads about 50.

- **D** = first audit, before the retrofit. **E** = follow-up audit, after it.
- `HOUSEID` is an address key. `CLIENTPCODE` gives the postal area (FSA, first three characters).

## How homes are matched

Each address with at least one D and one E audit gives **one row: its oldest D and newest E.**
A home audited many times therefore shows its whole history, which may cover several projects.

A pair is kept only if all of these hold:

| Check | Rule | Pairs removed |
|---|---|---:|
| Order | E is in the same month as D or later | 482 |
| Floor area | changed by 5% or less | 63,236 |
| House type, storeys, units | unchanged | 6,474 |
| HOT2000 weather file (`WTHDATA`) | same file in both audits | 35,940 |

**Result (2026-09-25 build): 1,541,128 pairs, 93.6% of the 1,646,734 homes with both audits.**
Checks run in the order shown and each removed pair is counted once.

- **Why the weather file:** a saving should come from the house, not from a change in the model.
- **Units:** blank or 0 in one audit counts as not recorded, so it does not remove the pair.
- **Type and storeys:** compared without regard to capital letters. A blank on one side counts as a change.
- **Same month:** the source gives only the month. NRCan's EnerGuide team confirmed these pairs are usable.
- **5% floor area:** also the EnerGuide team's advice.
- **Exact records:** `EVALUATIONSID` selects the two chosen audits. It is also NRCan's own D-to-E
  key, but it would give one row per project, not one per address. 8% of address pairs join audits from
  different evaluations.
- **ID format:** a trailing `.0` is removed from `HOUSEID` and `EVALUATIONSID`. Any script that joins to
  raw CSV files must do the same.

Known and left as is:

- 1,187 `HOUSEID`s are reused in different provinces. The unique key is province + `HOUSEID`.
- 3,774 evaluations have a different `HOUSEID` on D and E. Linking them would add at most about 2,930 pairs.
- 146 pairs differ only by the wording `Split entry / Raised basement` and `Split entry/Raised base.`

`Python/diagnose_pairing_drops.py` recounts the checks independently (355 pairs below the pipeline).

## Pipeline

```
yearly ERS CSVs ─[1]─▶ ers_web_<PROV>.parquet ─[1b, 1c: add columns]─┬─[2]─▶ fsa_json/
                                                                     ├─[3]─▶ province_json/<PROV>.json ─[4]─▶ CA.json
                                                                     └─[5]─▶ insights_json/
```

Run in this order. Steps 1b and 1c are required.

```bash
python Python/ers_web_pipeline.py            # 1  match, convert units, flag measures
python Python/join_hp_capacity.py            # 1b add AHRI heat pump ratings
python Python/compute_ghg_scenarios.py       # 1c add Pre_/Post_GHG_current
python Python/build_fsa_audit_totals.py      #    count all audited homes per postal area
python Python/split_fsa_json.py              # 2  one file per postal area
python Python/precompute_province_stats.py   # 3  province summaries
python Python/aggregate_canada.py            # 4  national summary
python Python/build_insights.py              # 5  Retrofit Insights
```

- Input and output folders are set at the top of each script (`C:\ERS`, `C:\ERS\web`).
- Set `PROVINCE_FILTER` in Step 1 to test one province.
- Step 4 needs the parquets for exact national medians. Without them it estimates from bins and says so.
- After a refresh, also run the [cost chain](RETROFIT_COSTS.md#pipeline-and-refresh) and
  [the equipment script for Insights](RETROFIT_INSIGHTS.md#pipeline).
- Needs `pandas`, `numpy` and `pyarrow`.

**Publish:** the data trees are gitignored on `main` and served from `gh-pages`. See
[CLAUDE.md](../CLAUDE.md) for both ways to publish.

**Run locally:** `python -m http.server 8123`, then open `http://localhost:8123/retrofits.html`.

## Unit conversions

Everything is converted to kWh in Step 1, with the factors HOT2000 uses:

| Fuel | Factor |
|---|---|
| Electricity | 1 |
| Natural gas | 10.3611 kWh/m³ |
| Heating oil | 10.7778 kWh/L |
| Propane | 7.0917 kWh/L |
| Wood | `EGHFCONWOODGJ`, then `EGHHEATFCONSW`; else tonnes × 14 GJ/t (about 0.3% of records) |

## GHG method

`tonnes CO₂e = each home's own fuel use × the current (2026) official factor`, before and after
(`Pre_/Post_GHG_current`). The same factors apply to every audit year, so the figure is what the
energy change is worth in emissions **today**, not at the time.

Factors from ECCC, [*Emission factors and reference values*](https://www.canada.ca/en/environment-climate-change/services/climate-change/pricing-pollution-how-it-will-work/output-based-pricing-system/federal-greenhouse-gas-offset-system/emission-factors-reference-values.html), in `Python/ghg_factors.py`, g CO₂e/kWh:

- **Electricity:** AB 438 · BC 18 · MB 2.5 · NB 234 · NL 17 · NS 581 · NT 420 · NU 800 · ON 59 ·
  PE 234 · QC 1.9 · SK 631 · YT 74.
- **Fuels:** natural gas 185-189 by province, oil 255.4, propane 213.6, wood 0 (biomass).

We do not use the audits' own `ERSGHG`: it is reported for about half of the pairs and its factors
were updated irregularly. The EnerGuide team advised using current factors.

National medians: 6.85 → 5.00 t a year. 63,653 homes (4.1%) show a modelled rise.

**Known error:** CH₄ and N₂O are added without their warming weight (28 and 265). Gas emissions
are about 0.5% too low, propane 1.9% and oil 0.1%.

## How each measure is flagged

| Field | Rule |
|---|---|
| `Roof_/Wall_/Foundation_/Floor_Insulation_Upgrade` | RSI after is more than 1.10 × before |
| `Air_Tightness_Upgrade` | ACH50 after is less than 0.90 × before |
| `Windows_Change` | `WINDOWCODE` differs. It describes the largest group of windows, so this reads as a full or main replacement |
| `Windows_Partial` | `WINDOWCODE` is the same but `NUMWINESTAR` (ENERGY STAR windows) rose. 98% of D audits record 0, so some of these windows may be older |
| `Heating_Change` | heating fuel or equipment type differs |
| `Cooling_Change` | air conditioner type differs |
| `HeatPump_Addition` | no heat pump before, one after |
| `FuelSwitch` | main heating fuel differs |
| `Shallow_Retrofit` | uses 90-100% of the energy it did before |
| `Medium_Retrofit` | uses 50-90% |
| `Deep_Retrofit` | uses 50% or less |
| `EnergySavingPct` | `(before − after) / before`. Positive means energy saved |

- Province and national charts, and Retrofit Insights, count a home as "Heating system changed" only
  if it did **not** add a heat pump, so it is not counted twice. The raw column is unchanged in the per-home table.
- Headline EUI and GHG savings are the median of each home's own change, not the gap between two medians.

## Heat pump data

Step 1b joins `Post_HPAHRI` to `lookup/ahri_numbers.json`: capacity at 47 °F and 5 °F, cooling capacity,
HSPF2, SEER2, COP at 5 °F, brand and model.

- **Coverage:** in Ontario, 75.9% of homes with a heat pump find a usable certificate, mostly from 2019 on.
- **Sizing ratio** uses certified capacity. 5 °F (−15 °C) stands in for a Canadian design day.
- **We do not use the auditor-entered `HPCAP`.** Its median is 1.6× the certified value, and the same
  unit often carries different values.
- `COP` is rated at 47 °F, judging by one common unit. `CCASHPCOP` and `CCASHPCAPACITYMAINTENANCE`
  match certificates at 5 °F. None of the three is used on the page.
- For homes with a heat pump, `Post_HeatFuel` and `Post_HeatType` describe the **backup**. The page labels them so.
- `lookup/ahri_numbers.json` is a fixed snapshot from 2026, because AHRI's terms restrict bulk use.

## Data files

**`fsa_json/<PROV>/_index.json`** lists postal areas with row count, median saving and audited homes (`dore_count`).

**`fsa_json/<PROV>/<FSA>.json`** holds one row per home:

```json
{ "columns": ["FSA","BldgType","..."],
  "dict":    { "FSA": ["T0A"], "BldgType": ["Row House","Single Detached"] },
  "rows":    [[0, 1, "..."]] }
```

Columns named in `dict` store a position in that list instead of the text. Written by
`Python/fsa_json_codec.py`, read by `reconstructRows()` in `assets/retrofits.js`. Flags can be `true`/`false` or `1`/`0`.

**`province_json/<PROV>.json`** holds medians, counts and binned charts under `by_type` (house type),
each with a `by_era` copy for the three program eras: ecoENERGY (2007-2012), no program, and Greener
Homes (2021-2024). Era follows the year of the **D** audit. The dates are defined in
`precompute_province_stats.py`, `aggregate_canada.py`, `build_insights.py` and `assets/retrofits.js`; keep them the same.

## Page code

`retrofits.html` holds the markup. All rendering is in `assets/retrofits.js` and styles in
`assets/retrofits.css`. Chart.js is served from `assets/chart.umd.js`.

| | Province or Canada | Postal area |
|---|---|---|
| Data | `province_json/` | `fsa_json/` |
| Filters | house type, program era | house type, era, heating fuel, retrofit depth |
| Home table | hidden | shown |
| Functions | `renderProvince*()` | `render*()` |

To add a field, add it to `KEEP_COLS` in Step 2. If it needs a chart in province view, add bins in Step 3.

## Bin widths

Province view reads bins made in Python; postal-area view makes them in the browser. **Change
both together** (`BINS` in `assets/retrofits.js`, `step=` in `precompute_province_stats.py`).

| Chart | Width | JavaScript | Python |
|---|---|---|---|
| Year built | 10 years | `year` | `step=10` |
| Floor area | 50 m² | `area` | `step=50`, max 700 |
| EUI | 20 kWh/m² | `eui` | `step=20`, max 500 |
| GHG | 1 t/year | `ghg` | `step=1`, max 30 |
| Design heat loss | 2 kW | `heatloss` | `step=2`, 0-150 |
| Saving | 1% | `savingsPct` | per 1% |
| Heat pump sizing ratio | 0.1 | `hpSizing` | `step=0.1`, max 3.0, keys rounded to 2 decimals |
| EUI improvement | 10 kWh/m² | in the renderer | `step=10`, 0-500 |
| Roof, air tightness | 0.5 | in the renderer | `step=0.5` |
| Wall, foundation | 0.25 | in the renderer | `step=0.25` |

Two small differences remain. JavaScript leaves homes with zero energy out of EUI and Python keeps
them, and the two round an exact .5 differently.

## Limitations

- **What the data can't tell us:** metered use, what a retrofit cost, or how homes that never had a
  second audit did.
- **What we assumed:** oldest-to-newest pairs measure "the retrofit"; wood emits 0; today's grid
  factors apply to every year.
- **What would change the answer:** metered data, or matching by project instead of by address.
- **The sample is self-selected.** Most homes joined a rebate program and finished it, so savings
  are probably higher than for a typical renovation.
- **Averages, not medians, for energy by fuel.** A median would hide any fuel used by fewer than half of homes.
- **Extreme values are left out of charts:** EUI above 500 kWh/m², GHG above 30 t, heat loss above 150 kW.
- **Solar** may be overcounted slightly, because first audits rarely record panels that already exist.
- **Bill savings** use today's provincial rates on modelled energy. Homes that burn a fuel with no price are left
  out and counted. See [rates and their sources](RETROFIT_COSTS.md#payback-and-utility-rates).
