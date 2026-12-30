# Heat Pump Explorer: methodology

How [heatpump.html](../heatpump.html) calculates its results, in the order the page shows them.
What the tool is and who it is for: [docs/HEATPUMP.md](../docs/HEATPUMP.md).

## Contents

1. [Scope](#1-scope) · 2. [Weather](#2-weather) · 3. [Heat load](#3-heat-load) ·
4. [Heat pump performance](#4-heat-pump-performance) · 5. [Backup and switch-over](#5-backup-and-switch-over) ·
6. [Emissions](#6-emissions) · 7. [Operating cost](#7-operating-cost) · 8. [Simulation engine](#8-simulation-engine) ·
9. [Validation](#9-validation) · 10. [Limitations](#10-limitations) · 11. [Reproducing](#11-reproducing) ·
12. [Sources](#12-sources)

---

## 1. Scope

The tool runs 8,760 hours of one year in the browser, for a home in one of **14 cities** that switches
from its current heating to an air-source heat pump. **It is a screening tool**, not a heat-loss
assessment or a quote.

| Part | Location |
|---|---|
| Data scripts | `pipeline/*.py` |
| Data the page reads | `data/processed/*.json` |
| Calculation | `app/engine.js`, copied into the page; tested by `pipeline/validate_engine.py` |

Results compare a **base case** (current system) with a **project case** (heat pump plus backup).

---

## 2. Weather

**Typical year.** [ECCC CWEC2020](https://collaboration.cmc.ec.gc.ca/cmc/climate/Engineer_Climate/CWEC_FMCCE/CWEC_FMCCE_v_2020/),
one station per city: twelve typical months joined into 8,760 hours.

**Past years.** CWEEDS 2020 for 1998-2017 and ECCC hourly observations from 2019, same stations.
Each city keeps its newest 24 years. **2018 is missing from both and is left as a gap.** Among years with at
least 8,000 hours, the page marks:

- **coldest:** most heating degree days (base 18 °C)
- **mildest:** fewest
- **typical-like:** closest to the typical year

**Design temperature.** The calculation uses `city_design_temps.json`: the average National Building
Code (NBC) January 2.5% temperature of the station each audited home was modelled with. It covers
1,020,246 homes. The source file does not state the percentile; we matched it to published NBC values.
About half of the homes match a station by exact name, and the rest by alias or nearest station.

The weather chart shows two more values for comparison only: our own 2.5th-percentile January
temperature, and the NBC figure for the city. They are within 2 °C of each other, except Calgary (−27.1 against
−30), Vancouver (−4.5 against −7) and London (−18.2 against −16).

---

## 3. Heat load

| User input | Meaning |
|---|---|
| **Design heat load** (kW) | heat the home needs on its coldest design day |
| **Zero-heat temperature** (°C) | outdoor temperature above which it needs no heat |

```
UA (W/K)   = design load × 1000 ÷ (zero-heat temp − design temp)
Load (kW)  = UA ÷ 1000 × max(0, zero-heat temp − outdoor temp)
```

- Hot water is excluded.
- **There is no separate term for sun, people or appliances.** The zero-heat temperature stands in for them.
- The design load is a user input because it drives the result more than anything else.
  `archetypes.json` gives four typical homes per city as an on-screen reference only.
- Design heat loss is not reduced for gains: `EGHDESHTLOSS` follows CSA F280, which takes no credit for them in sizing.

### Real-homes explorer

Shows every audited home in the city, before its retrofit (up to about 290,000).

| Quantity | ERS field |
|---|---|
| Peak load | `EGHDESHTLOSS` |
| Heating energy used | `EGHFURNACEAEC` |
| Seasonal efficiency | `EGHFURSEASEFF` |
| Heat delivered | energy used × efficiency ÷ 100 |

- Homes with an efficiency outside 30-400% are left out and counted for each city.
- **The balance point is solved, not measured.** UA is `EGHDESHTLOSS ÷ (21 °C − design temp)`; the balance
  point is the one that makes a typical year match the home's delivered heat. It absorbs gains,
  behaviour and weather differences.
- "Worst" and "best" are the 99th and 1st percentile. "Average" is the mean of the filtered homes.

---

## 4. Heat pump performance

The user picks a performance tier and a size. That selects one of **nine real AHRI-certified units**, and
the tool runs that unit's own published curve. Units are never scaled or averaged.

### Sampling frame

Every AHRI number in Canada's EnerGuide audits: **439,975 records, 15,148 models**. These are records,
not installed units. A home audited twice counts twice, and retrofits and new homes are pooled.

| Source | Used for |
|---|---|
| EnerGuide/ERS | how often each model appears |
| AHRI Directory | certified ratings; it overrides the others |
| NRCan Searchable Product List | fills ratings AHRI lacks (+448 models) |
| ENERGY STAR | compressor type and market, not performance |
| Manufacturer datasheets | performance curves |

AHRI changes certificates after issue, so a unit's class depends on the date checked (`_checked`).

### Implausible ratings

Flagged and kept out of the selection: COP at 5 °F above 3.0 (6 models, 1,975 records) and capacity
maintenance above 1.30 (21 models, 3,040 records).

### Tiers

**Capacity maintenance = capacity at 5 °F ÷ capacity at 47 °F.** ENERGY STAR v6.2, CEE and NRCan's Greener
Homes use the same ratio.

| Axis | Cut points (thirds of installed records) |
|---|---|
| Capacity maintenance | 0.727 / 0.883 |
| COP at 5 °F | 1.80 / 1.91 |

Sizes are under 18k, 18-30k and 30-42k Btu/h.

- **The cut points only label the units.** They do not enter the calculation.
- COP at 5 °F is not used to rank: 41.9% of records report exactly 1.80, close to the 1.75 certification floor.
- 67.8% of records (298,209) have the ratings needed. The rest are mostly older, discontinued models.
- The 5 °F rating is at maximum output and the 47 °F rating is not. So capacity at 5 °F can be higher than at 17 °F. This
  is not an error.

### The nine units

In each cell we take the most-recorded model whose manufacturer publishes a usable performance table.
The `rank` field in `hp_cell_curves.json` lists the units passed over and why.

| Cell | Unit | AHRI | Records | Lockout °C | Rated 47 °F Btu/h |
|---|---|---|---:|---:|---:|
| low `<18k` | GE Appliances ASH112PRDWA | 202588311 | 846 | −26.1 | 12,000 |
| low `18-30k` | Tosot TUD24W2/D-D(U) | 211078853 | 122 | −15.0 | 23,000 |
| low `30-42k` | Tosot TUD36W2/D-D(U) | 211078855 | 156 | −15.0 | 34,000 |
| mid `<18k` | GE Appliances ASH115PRDWA | 202588312 | 868 | −26.1 | 13,600 |
| mid `18-30k` | GREE GUD36W/A-D(U), 24k pairing | 206249116 | 2,253 | −30.0 | 24,000 |
| mid `30-42k` | GREE GUD36W/A-D(U) | 211644151 | 11,555 | −30.0 | 36,000 |
| high `<18k` | Fujitsu AOUG15LZAH1 | 206597213 | 1,918 | −26.1 | 14,500 |
| high `18-30k` | Moovair DMA24HOS20230E7 | 212361759 | 4,206 | −30.0 | 25,000 |
| high `30-42k` | Fujitsu AOUG36LMAS1 | 205123809 | 1,795 | −20.6 | 36,000 |

> **Provisional — under review.** In the 18-30k size the tiers are out of order: the **Premium** Moovair
> keeps 0.800 of its capacity and the **Mid-Range** GREE keeps 0.917. The other seven cells are in order.

### Curve construction

Curves run from −30 to +20 °C in 0.5 °C steps, at maximum output.

- **Between published points:** straight line.
- **Colder than the last point, down to lockout:** capacity continues the line, not below zero. COP stops at the coldest
  published COP minus 0.3.
- **Warmer than the last point:** held flat. This is a placeholder.
- **Scale:** capacity is a fraction of the **AHRI-certified** 47 °F capacity, not the datasheet's.
- **Lockout:** from the datasheet, except `mid_18-30k`, where we assume −20 °C, held to its coldest tested point (−20.6 °C).
- **Defrost:** COP reduced by 7% between −7 and +4 °C. One default for all units.

All nine curves come from manufacturer datasheets, cited in the `source` field. A table on the page
compares each curve with the AHRI certificate and with NEEP's listing, to expose reading errors.

### Screen against the US DOE Cold Climate Challenge

`pipeline/screen_cchp.py` compares all records with the DOE Challenge specification (Table II-3).
Results are on [retrofit-insights.html](../retrofit-insights.html). About four of eight criteria can be
checked from published ratings, so say "screened against", never "meets".

| Result | Models | Records | % |
|---|---:|---:|---:|
| `screen_pass` | 4 | 8 | 0.00 |
| `near` (one criterion failed) | 671 | 8,975 | 2.04 |
| `fail` | 4,644 | 194,294 | 44.16 |
| `out_of_scope` (under 24,000 Btu/h) | 3,866 | 151,496 | 34.43 |
| `unknown` (rating missing) | 5,963 | 85,202 | 19.37 |

Three of the four that pass sit exactly at the limit (COP 2.10 against 2.1).

### Cooling

Uses the same nine units where the datasheet gives cooling data, against a standard air conditioner
(`ac_curves.json`). If demand is above capacity, the page flags the shortfall. SEER ratings are not used as an input.

### Sizing sweep

Rescales the selected unit from 40% to 160% to show sensitivity. These are not sizes you can buy.

---

## 5. Backup and switch-over

The current system is assumed to cover the whole load, with no part-load loss. Default efficiencies, adjustable:

| Fuel | Default | Range |
|---|---:|---:|
| Natural gas | 80% | 70-98% |
| Oil | 83% | 60-90% |
| Propane | 90% | 75-96% |
| Electric baseboard | 100% | 95-100% |

Backup systems in the project case use 95% for gas, 85% for oil, 90% for propane and 100% for electric.

- **Electric backup:** the heat pump runs whenever it can, and resistance heat covers the shortfall.
- **Gas, oil or propane backup:** below the **switch-over temperature** the heat pump stops and the furnace takes the whole load.

**Below the unit's minimum temperature** the default (`hard`) stops the heat pump. The `derate` option
keeps it running on an extended curve. It is labelled as an assumption, because no manufacturer publishes this.

**Cycling is not modelled.** Units run at their maximum-output COP. Part-load COP is usually higher, so results are conservative.

---

## 6. Emissions

Four parts, in kg CO₂e a year: combustion, electricity, refrigerant and upstream methane.

### 6.1 Combustion factors

| Fuel | g CO₂e/kWh of fuel | Calculation |
|---|---:|---|
| Natural gas | 185.41 | (1921 + 0.072) g/m³ ÷ 10.3611 kWh/m³ |
| Heating oil | 255.44 | (2753 + 0.026 + 0.006) g/L ÷ 10.7778 kWh/L |
| Propane | 213.65 | (1515 + 0.027 + 0.108) g/L ÷ 7.0917 kWh/L |

Factors: ECCC National Inventory Report, residential. **Known error:** CH₄ and N₂O are added
without their warming weight (28 and 265), so gas is about 0.5% too low, propane 1.9% and oil 0.1%.

### 6.2 Grid emissions: three bases

| Basis | What it answers |
|---|---|
| **Hourly average** (default in ON and AB) | the whole generation mix in that hour |
| **Marginal** | the power plant that serves *new* demand |
| **ECCC yearly** (every province; default elsewhere) | the province's published yearly average |

- Quebec uses the yearly basis only: thermal plants make under 0.01% of its power, so an hourly signal means nothing.
- BC, MB, SK, NS, NB, NL and PE have no hourly data. Their marginal value is a flat estimate.

### 6.3 Ontario

**Source:** [IESO hourly generation by fuel](https://reports-public.ieso.ca/public/GenOutputbyFuelHourly/), from 2020.
It leaves out generators outside the IESO market, imports and exports.

```
Average(hour)  = share of gas × gas factor(year)
Marginal(hour) = gas factor(year) when gas is running, else Average(hour)
```

All direct emissions are assigned to gas, as The Atmospheric Fund (TAF) does.

**Gas factor:** TAF, *Ontario Electricity Emissions Factors and Guidelines* (2025), sheet 10. TAF includes line losses and the
engine adds them later, so we divide by 1.074:

| Year | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|
| TAF, with losses | 514 | 482 | 459 | 442 | 451 | 451 |
| Used here | 478.6 | 448.8 | 427.4 | 411.5 | 419.9 | 419.9 |

TAF does not publish its loss rate; 7.4% is our assumption. TAF estimates 2024 and 2025 as the mean of 2022 and
2023. Later years use the last value.

### 6.4 Alberta

**Source:** AESO, CSD Generation (Hourly), downloaded by hand.

```
Average(hour)  = share of coal × 894 + share of gas × 478
Marginal(hour) = 478 when gas is running, else Average(hour)
```

Dual-fuel plants count as gas. Each factor is Alberta's emissions ÷ generation for that fuel, added up over 2019-2024
([National Inventory Report 1990-2024, Table A7-10](https://data-donnees.az.ec.gc.ca/data/substances/monitor/canada-s-official-greenhouse-gas-inventory/C-Tables-Electricity-Canada-Provinces-Territories/?lang=en)). Line losses are not included.

**Check** against the overall intensity in the same table:

| g CO₂e/kWh | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|
| This tool | 566 | 520 | 493 | 454 | 418 | 384 |
| Published | 629 | 578 | 506 | 459 | 420 | 335 |
| Difference | −10% | −10% | −2% | −1% | 0% | +15% |

**Known limitation:** the two series do not count the same plants. The published one covers electric power companies only. AESO also
counts industrial plants that sell power to the grid, mostly gas cogeneration. In 2024, gas is 77% of AESO's mix and 68% of the
published one. Cogeneration uses the same gas factor here, which may be too high for it. Coal may also have been the marginal
plant before 2022.

### 6.5 Quebec

The page uses the ECCC yearly basis. `fetch_hq.py` and `build_grid_ef_qc.py` still process Hydro-Québec's hourly
data (2021 missing; 7,307 rows without a date dropped), but the page does not use it.

**Not modelled:** Quebec's marginal emissions. New winter demand may be met by imported, higher-carbon power, and we have
no hourly import data.

### 6.6 The hourly surface: temperature × hour × season

Grid intensity depends on the weather, the hour and the season. `build_ef_surface.py` averages it by
temperature (2 °C steps) × hour × season, then separates the pattern from the yearly level:

```
intensity(hour) = level(year) × pattern(temperature, hour, season)
```

- The level is the latest complete year, **2025**: 81.4 g/kWh in Ontario and 366.9 in Alberta. Other years draw the historical band.
- Each province uses one city's temperature: London for Ontario, Calgary for Alberta.
- A cell needs 20 hours of data. If it has fewer, the tool uses temperature × season, then temperature, then the overall average.
- Below the coldest usable step, it extends a line fitted to the six coldest, not below zero.

### 6.7 The ECCC yearly basis

```
g/kWh = electric utility emissions (kt CO₂e) × 1,000,000 ÷ electric utility generation (MWh)
```

- **Emissions:** Statistics Canada [38-10-0097](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=3810009701), sector BS22110.
- **Generation:** [25-10-0015](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2510001501), electric utilities only.
  Industrial plants are left out of both.

### 6.8 Lifecycle terms

**Upstream methane.** Set so gas emissions rise by about 65%, the increase in TAF's *Fugitive Methane* guideline (May 2022,
20-year basis): 2.14% leakage at a warming weight of 85. **The 2.14% is not a leak rate.** It also covers process emissions
that TAF cannot separate. Propane has no upstream term, because we found no sound figure.

**Refrigerants.** Warming potentials from IPCC AR6, Table 7.SM.7:

| Refrigerant | 100-year (default) | 20-year | Charge at 3 tons |
|---|---:|---:|---|
| R-410A | 2,256 | 4,715 | 4.63 kg, from 6 spec sheets |
| R-32 | 771 | 2,690 | 2.96 kg, not verified |
| R-454B | 531 | 1,854 | 6.72 kg, from 4 spec sheets |
| R-290 | 0.02 | 0.07 | 0.64 kg, not verified |

Unverified charges scale the R-410A figure with a ratio from another tool. Defaults: 2% leak a year, 15% lost at end of life, 15 years.

**Line loss**, added to all electricity:

| Province | Loss | Source |
|---|---:|---|
| Ontario | 7.4% | IESO (about 2%) and OEB (5.31%) combined |
| Alberta | 7.68% | CEA, 2002 |
| Quebec | 7.5% | Régie de l'énergie |
| Others | 5% | Canada-wide estimate |

The provincial figures date from 2002 to 2008.

---

## 7. Operating cost

One price per fuel and province, in `prices_json/<prov>.json`, built by `Python/rates_etl.py`. Prices read by hand are in
`Python/energy_price_inputs.json`, each with its link, the date it was checked and the date to look again.

| Price | Source | Updated |
|---|---|---|
| Electricity, except Ontario | [Canada Energy Regulator](https://www.cer-rec.gc.ca/en/data-analysis/energy-markets/market-snapshots/2026/market-snapshot-how-much-do-your-neighbours-across-canada-pay-for-electricity.html) average at 1,000 kWh a month, 2025 rates | by hand |
| Ontario electricity | Time-of-use prices plus [Hydro Ottawa](https://hydroottawa.com/en/accounts-services/accounts/rates-conditions) delivery charges per kWh | by hand, every November |
| Gas, except Alberta and New Brunswick | Statistics Canada [25-10-0086](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2510008601), latest 12 months, less the monthly charge | monthly |
| Monthly gas charge | Approved rates: [Ontario](https://www.enbridgegas.com/-/media/Extranet-Pages/ontario/residential/myaccount/rates/EGD---Rate-1---System-Notice.pdf) $27.69, [Quebec](https://energir.com/files/energir_common/import/Fichiers/Affaires/Tarif/CST-EN-1dec2026.pdf) $19.02, [BC](https://www.fortisbc.com/accounts/billing-rates/natural-gas-rates/residential-rates) $12.82, [Manitoba](https://www.pubmanitoba.ca/v1/proceedings-decisions/orders/pubs/26-orders/150-26.pdf) $14.75, [Saskatchewan](https://saskratereview.ca/storage/154/01JHRAF0F5JW7T27XHERHQ9BRX.pdf) $26.50, [Nova Scotia](https://nserbt.ca/sites/default/files/Eastward%20Energy%20Order%202023.pdf) $29.00 | by hand |
| Alberta gas | ATCO delivery ([north](https://gas.atco.com/content/dam/atco-gas-website/en-ca/assets/understanding-rates/documents/north-rate-schedule.pdf), [south](https://gas.atco.com/content/dam/atco-gas-website/en-ca/assets/understanding-rates/documents/south-rate-schedule.pdf)) plus the [default supply rate](https://ucahelps.alberta.ca/regulated-rates.aspx); $28.49 a month | by hand |
| New Brunswick gas | Liberty Utilities [delivery](https://nbeub.ca/uploads/2025%2001%2006%20-%20Order%20-%20Matter%20551.pdf) plus [supply](https://naturalgasnb.com/en/for-home/accounts-billing/our-product-offering/); $22.50 a month | by hand |
| Heating oil | Statistics Canada [18-10-0001](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000101), average of the province's cities | monthly |
| Propane | [NRCan](https://www2.nrcan.gc.ca/eneene/sources/pripri/prices_bycity_e.cfm), one Canada average for vehicle propane; home delivery prices vary a lot | by hand |

- **Ontario** offers time-of-use (default) and ultra-low overnight. Both cases use the same plan. Weekday prices count 5/7 and
  weekend prices 2/7. Holidays are ignored. Line losses (3.32%) are added at the average price.
- **Gas price:** `average $/m³ − 12 × monthly charge ÷ yearly use`. The average is sales ÷ volume and the use is volume ÷ customers,
  both from Statistics Canada. Today's monthly charge is applied to all 12 months. Example, Ontario: `0.4418 − 12 × 27.69 ÷ 2,285 = $0.296/m³`.
- **The monthly gas charge** is counted in each case that burns gas. A home that keeps gas backup pays it both before and after. A home
  that stops heating with gas is assumed to drop the connection.
- **Ontario's charge** is for the former Enbridge Gas Distribution area, which includes Ottawa and Toronto. It is $28.91 in the former
  Union Gas areas.
- **Electricity averages outside Ontario include fixed charges**, and they do not follow Quebec's higher price for heavy use. A heat
  pump's real running cost can be higher or lower. Ontario's fixed charge is left out because it is the same in both cases.
- **The regulator's figure** assumes the cheapest plan available. It is modelled, not what people paid.
- **Alberta and New Brunswick gas:** `(delivery + supply, $/GJ) × 0.03798`. Supply is the mean of 12 months. Alberta delivery is the mean
  of ATCO's two zones, without city franchise fees. Statistics Canada's averages for these two provinces are far below the published
  rates, and the reason is not known.
- Alberta has no heating oil price of its own, so it uses the average of all cities.
- Electricity and gas are before sales tax. The 15.7% Ontario Electricity Rebate is not applied, so Ontario electricity is a little high.
- **Check:** Ontario's bill at 1,000 kWh, with the fixed charge and rebate, must be within 10% of the regulator's figure (16.1 against
  16.45 ¢/kWh). Every price must also fall in a plausible range. A failure stops the refresh.

**Read the difference between the two cases, not the bills themselves.**

---

## 8. Simulation engine

`simulate(opts)` in `app/engine.js`, for each hour:

- **Base case:** `fuel = load ÷ efficiency`. Baseboards use grid electricity.
- **Project case:** heat pump electricity = `heat ÷ COP(temperature)`, plus backup (§5).
- **Electricity** is increased by line losses, then multiplied by that hour's grid intensity.
- **Lockout** follows the unit's `min_op_temp_C`.

---

## 9. Validation

**Engine.** Six test cases run in JavaScript and in a Python copy, and agree to four decimals.

**Ontario grid, against TAF's published average (g/kWh, with losses):**

| Year | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|
| This tool | 35.2 | 42.7 | 49.4 | 58.9 | 73.3 |
| TAF | 35 | 43 | 49 | 59 | 73 |

The ECCC yearly basis, which shares no inputs with it, gives 56.4 for 2023 against 54.9 before losses.

**National grid.** The yearly basis gives 101.3 g/kWh for 2022; ECCC publishes 100.

**Alberta grid.** Within 3% of the published series for 2021-2023, 10% low for 2019-2020 and 15% high for 2024; see §6.4.

**Hourly surface.** Rebuilding each year from its own temperatures is within 4.5% in Ontario and 0.4% in Alberta.

**Against published studies.** Direction matches [NRCan/CanmetENERGY (2022)](https://natural-resources.canada.ca/maps-tools-publications/publications/cold-climate-air-source-heat-pumps-assessing-cost-effectiveness-energy-savings-greenhouse-gas-emissions-reductions-canadian-homes)
and [Efficiency Canada (2023)](https://www.efficiencycanada.org/heat-pump-report/). Engine results on 2026-12-24 for a home with an
8 to 14 kW design load and a 14 °C zero-heat temperature, the Premium 18-30k unit, electric backup and the default grid basis.
Combustion and electricity only:

| Switch | This tool | Published |
|---|---|---|
| Gas to heat pump, Ottawa and Toronto | −75 to −83% | NRCan: large reduction |
| Gas to heat pump, Montreal | about −100% | NRCan: large reduction |
| Gas (80% furnace) to heat pump, Calgary and Edmonton, high and mid tiers | −20 to −24% with gas backup, −1 to −8% with electric backup | NRCan: little change |
| Baseboard to heat pump, same Ontario and Alberta cities | −45 to −56% | Efficiency Canada: 49 to 77% |

---

## 10. Limitations

**What the data can't tell us**

- How one specific home behaves. There is no envelope, air leakage or occupant model.
- How a unit performs once installed, at part load, or below its minimum temperature.
- Quebec's marginal emissions.

**What we assumed**

- Defrost: 7% lower COP between −7 and +4 °C.
- A −20 °C lockout for `mid_18-30k`.
- Line losses inside TAF's factor: 7.4%.
- Upstream methane tuned to TAF's 65%.
- Refrigerant charge for R-32 and R-290.
- Alberta industrial cogeneration emits as much per kWh as other gas plants.

**What would change the answer**

- **The grid basis.** In Ontario it matters more than the choice of unit.
- **The design heat load.** It scales everything.
- **The switch-over temperature**, with a fuel backup.
- **The future grid.** We use 2025, and Ontario's intensity is rising.

---

## 11. Reproducing

Run from `HeatPump/`, in this order:

```bash
# Grid
python pipeline/fetch_ieso.py
python pipeline/fetch_aeso.py            # reads files placed by hand in data/raw/aeso/
python pipeline/fetch_hq.py              # reads a file placed by hand in data/raw/hq/
python pipeline/build_grid_ef.py         # Ontario
python pipeline/build_grid_ef_ab.py
python pipeline/build_grid_ef_qc.py
python pipeline/build_grid_ef_annual.py  # every province, yearly

# Weather
python pipeline/fetch_tmy.py
python pipeline/fetch_weather.py
python pipeline/build_tmy_temps.py
python pipeline/build_weather_years.py
python pipeline/build_city_design_temps.py

# Hourly surface (needs grid and weather)
python pipeline/build_ef_surface.py

# Equipment
python pipeline/build_hp_units_joined.py
python pipeline/build_cell_curves.py
python pipeline/build_hp_tier_selection.py
python pipeline/build_ac_curves.py

# Homes
python pipeline/build_archetypes.py
python pipeline/build_city_house_profiles.py

# Checks
python pipeline/validate_engine.py
python pipeline/test_hp_curves.py
```

- `grid_common.py` is shared with the [grid dashboard](../docs/GRID.md). **Changing a factor there changes both tools**, so rebuild `grid_json/` too.
- `data/raw/` and `data/interim/` stay on the local disk.

---

## 12. Sources

| Dataset | Publisher | Use |
|---|---|---|
| Generator Output by Fuel Type Hourly | IESO | Ontario grid |
| CSD Generation (Hourly) | AESO | Alberta grid |
| Ontario Electricity Emissions Factors and Guidelines, 2025 | The Atmospheric Fund | Ontario gas factor, check |
| Fugitive Methane guideline, 2022 | The Atmospheric Fund | upstream methane |
| Tables 38-10-0097, 25-10-0015, 18-10-0001 | Statistics Canada | yearly grid basis, oil price |
| National Inventory Report 1990-2024, Table A7-10 | ECCC | Alberta coal and gas factors, check |
| CWEC2020, CWEEDS 2020, hourly observations | ECCC | weather |
| National Building Code 2020, Table C-2 | NRC | design temperatures |
| EnerGuide / ERS | NRCan | records, heat loss, real homes |
| AHRI Directory certificates | AHRI | ratings |
| Performance datasheets | manufacturers | curves |
| ccASHP product list | NEEP | comparison table only |
| AR6 WGI, Table 7.SM.7 | IPCC | refrigerants |
| National Inventory Report | ECCC | combustion factors |
| Residential tariffs | provincial utilities | cost |

**Reuse rights.** NEEP's terms allow personal, non-commercial use and need written permission for anything else.
Its values appear in the page's comparison table (8 of 9 units) and in notes inside `hp_cell_curves.json` and
`hp_tier_selection.json`. Permission has not been requested. Datasheet PDFs and NEEP page captures are not committed.
