# Retrofit Costs

**Where it shows:** the "Estimated retrofit cost" card, table columns and payback on
[retrofits.html](../retrofits.html), marked **Proof of concept**.

EnerGuide audits record what changed in a home, not what it cost. This model prices each
home's recorded upgrades with a US cost database. **Read the results as rough estimates, not quotes.**

## Contents

- [Main assumptions](#main-assumptions)
- [Data sources](#data-sources)
- [Incremental cost](#incremental-cost)
- [Pricing formula](#pricing-formula)
- [Areas](#areas)
- [Measures priced](#measures-priced)
- [Measures not priced](#measures-not-priced)
- [Payback and utility rates](#payback-and-utility-rates)
- [Coverage](#coverage)
- [Limitations](#limitations)
- [Pipeline and refresh](#pipeline-and-refresh)

## Main assumptions

1. Prices are **2023 US dollars**, with no conversion to Canadian dollars and no adjustment for Canadian labour.
2. Costs are **incremental**: the extra over what the owner would have spent anyway.
3. Wall, roof and foundation areas are estimated from the building footprint. ERS has no areas by component.
4. Insulation is priced as batt in a stud wall. ERS records neither material nor wall type.

## Data sources

- **Homes:** NRCan EnerGuide/ERS matched audit pairs, as in [RETROFITS.md](RETROFITS.md).
- **Costs:** PNNL/DOE *National Residential Efficiency Measures Database* (REMDB), version
  2024.12.23, in `retrofits/USCosts/`:

| File | Used for |
|---|---|
| `REMDB_2024.12.23.xlsx`, `Machine Read` sheet | price formulas: 10th, 50th and 90th percentile (Low, Mid, High) |
| `Envelope Measures_Active_7-12-24.xlsx` | raw window prices; which area each price refers to |
| `Non-Envelope Measures 7-18-24.xlsx` | raw prices for oil furnaces and electric boilers |
| `Machine Readable Guidance Document 12-23.docx` | REMDB's own method |

## Incremental cost

| Measure | Business as usual (BAU) | Incremental cost |
|---|---|---|
| Insulation, air sealing | none: nobody does these as upkeep | full REMDB cost |
| Solar PV, HRV/ERV | none | full REMDB cost |
| Windows | standard double-pane windows | `(efficient price − standard price) × NUMWINDOWS`, not below $0 |
| Air-source heat pump (ASHP) | replace the old heating system **and** a central A/C | `ASHP − BAU heating − BAU cooling`, can be negative |

Insulation prices cover cavity fill only. They leave out scaffolding, cladding, framing and
finishing, so they are a floor, not the cost of a full wall job.

### Windows

`WINDOWCODE` digit 1 is the pane count and digit 6 the frame. Prices come from REMDB's
`Windows Data` sheet: the median $/ft² after dropping the highest and lowest, at one window
size of 1.4 m² (15.1 ft²).

| Vinyl, per window | Price |
|---|---|
| Standard, double-pane | $352 (n = 8) |
| Efficient (Low-E), double-pane | $801 (n = 134) |
| Triple-pane, all types pooled | $1,678 (n = 15) |

- Double to double costs about $449 a window; double to triple about $1,326.
- A home that had single-pane windows is also compared with standard **double-pane** ones.
- Aluminum frames use REMDB's Metal class. Wood and unreadable frames use Vinyl and are
  tagged `assumed_default`.
- Windows have one price, so Low, Mid and High are the same.

### Heat pump: heating baseline

The home's own audited system (`Pre_HeatType`, `Pre_HeatFuel`), sized from design heat loss (`Pre_HeatLoss`):

| Before the retrofit | REMDB price | Basis |
|---|---|---|
| Gas furnace | `Furnaces / Gas Furnace` | REMDB |
| Gas boiler | `Boiler / Gas`, condensing if AFUE is 0.90 or more | REMDB |
| Oil boiler | `Boiler / Oil` | REMDB |
| Electric baseboard | `Electric Baseboard` | REMDB |
| Oil furnace | 10th/50th/90th percentile of 6 raw prices: $0.031 / $0.040 / $0.064 per BTU/h | ours |
| Electric boiler | same, from 10 raw prices: $0.053 / $0.066 / $0.125 per BTU/h, plus REMDB's oil-boiler install cost ($4,040) | ours |
| Propane, wood, electric furnace, unknown | `Furnaces / Gas Furnace` | assumed |

Missing efficiency uses 0.80 for furnaces and 0.83 for boilers. `BAUHeatingSource` marks each
home as `like_for_like` or `assumed_default`.

### Heat pump: cooling baseline

Priced at the heat pump's own cooling size and efficiency:

- Central A/C before (`ACCENTESTAR`), or no cooling before: credit a central A/C. A heat pump
  delivers cooling, so its price includes it.
- Window units or other cooling before: credit a room A/C.

## Pricing formula

```
material  = coef1 × metric1 + coef2 × metric2 + intercept
installed = material × multiplier      (or)   material + adder
```

Each REMDB row uses either a multiplier or an adder. Inputs are held within REMDB's stated
range. Low, Mid and High are calculated separately.

## Areas

Footprints are treated as a rectangle with sides 2:3. **This ratio is our judgement**; we found
no Canadian source. A square would understate wall area.

| Area | Formula |
|---|---|
| Roof | `FOOTPRINT` |
| Wall | perimeter of `FOOTPRINT` × storeys × 2.44 m |
| Foundation wall | perimeter of `BASEMENTFLOORAR` × 2.0 m, homes with a basement only |
| Air sealing | `FloorArea` (REMDB prices it per ft² of floor) |

## Measures priced

| Measure | Applies when | REMDB row | Input |
|---|---|---|---|
| Roof insulation | `Roof_Insulation_Upgrade` | Unfinished Attic (Ceiling) / Batt | R-value added (RSI × 5.678) |
| Wall insulation | `Wall_Insulation_Upgrade` | Wood/Steel Stud / Batt | R-value added |
| Foundation insulation | `Foundation_Insulation_Upgrade` and a basement | Unfinished Basement (Wall) / Batt | R-value added |
| Windows | `Windows_Change` | `Windows Data` sheet | pane count, frame |
| Air sealing | leakage falls more than 3% | Air Sealing, below or above 40% | measured % reduction |
| Solar PV | 0.1 to 20 kW added | Solar PV, $/W | kW added. Larger values are treated as data errors |
| HRV/ERV | added between audits | Mechanical Ventilation | one flat price (SRE 0.70, 150 CFM); ERS has no size |
| ASHP | `HeatPump_Addition` and an AHRI match | Air Source Heat Pump, by class | cooling tons, SEER1 |

- **ASHP class:** from `HPEquipType` and `NUMBEROFHEADS`: centrally ducted, ductless single-zone
  or ductless multi-zone. These fields are mostly blank before 2025. Blank records take the
  province's most common reported class and are tagged `assumed_default`.
- **SEER1 = SEER2 ÷ 0.95.** REMDB uses the older rating. This is a common rule of thumb.

## Measures not priced

| Measure | Why |
|---|---|
| Exposed floor insulation | no area, and rare |
| Doors | ERS does not record a replacement |
| Furnace or boiler | new equipment size is not in our extract |
| Ground-source heat pump | too few homes |
| Apartments, duplexes, triplexes | the audit describes the whole building, and REMDB prices single homes |

## Payback and utility rates

`payback = Mid incremental cost ÷ annual $ saved`, using energy charges only. Homes that save
$1 a year or less get no payback. It is always at the Mid cost.

Rates are in `utility_rates_reference.json`, one price per fuel and province:

| Fuel | Source |
|---|---|
| Electricity | [Canada Energy Regulator](https://www.cer-rec.gc.ca/en/data-analysis/energy-markets/market-snapshots/2026/market-snapshot-how-much-do-your-neighbours-across-canada-pay-for-electricity.html) average at 1,000 kWh a month, 2025 rates |
| Ontario electricity | time-of-use prices at 63/18/19% off/mid/on-peak plus [Hydro Ottawa](https://hydroottawa.com/en/accounts-services/accounts/rates-conditions) delivery charges per kWh |
| Natural gas | Statistics Canada [25-10-0086](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2510008601): sales ÷ volume over 12 months, less the utility's monthly charge |
| Alberta and New Brunswick gas | published delivery plus 12 months of supply prices: [ATCO](https://gas.atco.com/en-ca/understanding-rates/how-rates-are-set.html) and [default rate](https://ucahelps.alberta.ca/regulated-rates.aspx); [Liberty](https://naturalgasnb.com/en/for-home/accounts-billing/our-product-offering/) |
| Heating oil | Statistics Canada [18-10-0001](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000101), average of the province's cities; all cities where it has none |
| Propane | [NRCan](https://www2.nrcan.gc.ca/eneene/sources/pripri/prices_bycity_e.cfm), one Canada figure for vehicle propane: 129.1 ¢/L, week ending 2026-11-17 |
| Wood | $0.0600/kWh, from [one pellet market report](https://www.canadianbiomassmagazine.ca/north-america-heating-wood-pellet-market-update-2q-2025/); low confidence |

- Gas prices leave out the monthly charge, because most homes keep paying it. Electricity prices include fixed charges, except in Ontario.
- Full method and limits: [HeatPump/METHODOLOGY.md, section 7](../HeatPump/METHODOLOGY.md#7-operating-cost).
- Newfoundland and Labrador, PEI, the NWT and Nunavut have no gas price. In payback, gas there counts as $0.
- The "Energy bill" card uses the same table but leaves out homes that burn a fuel with no price.

## Coverage

2026-09-25 build: 1,541,128 matched pairs, minus 31,865 multi-unit buildings (2.1%) = 1,509,263
homes. **1,313,102 (87%) have at least one priced measure.** Yukon has no ERS records.

| Province | Homes | Priced | Heat pumps | Class used when blank |
|---|---|---|---|---|
| ON | 767,299 | 676,811 | 89,917 | ducted |
| QC | 271,430 | 222,403 | 45,040 | ducted |
| BC | 131,076 | 108,187 | 21,170 | ducted |
| AB | 87,726 | 79,240 | 2,314 | ducted |
| NS | 81,122 | 75,566 | 21,373 | ductless, multi-zone |
| NB | 68,706 | 60,741 | 19,769 | ductless, single-zone |
| SK | 48,574 | 41,614 | 246 | ducted |
| MB | 27,421 | 23,830 | 1,159 | ducted |
| NF | 13,453 | 12,914 | 5,525 | ductless, multi-zone |
| PE | 12,144 | 11,521 | 1,608 | ductless, multi-zone |
| NT | 308 | 271 | 2 | ducted |
| NU | 4 | 4 | 0 | ductless, single-zone |

National median cost, Mid: **$3,738** (90th percentile $17,445). Median payback: **6.0 years**
(1,093,374 homes).

## Limitations

- **What the data can't tell us:** what anyone paid; Canadian prices; insulation material, wall
  type or real wall area; whether attic work was on the floor or the roof deck.
- **What we assumed:** the 2:3 footprint, the 1.4 m² window, batt insulation, gas furnace for
  unmatched systems, and the heat pump class before 2025.
- **What would change the answer:** a Canadian cost dataset, real invoices, a sourced footprint
  ratio, or what each home really pays for energy.

## Pipeline and refresh

```bash
python Python/retrofit_cost_extract_fields.py   # raw ERS CSVs -> retrofits/data/<PROV>_extra_fields.parquet
python Python/retrofit_cost_estimate.py         # -> retrofits/data/<PROV>_priced.json
python Python/build_retrofit_costs_json.py      # -> retrofit_costs_json/<PROV>/<FSA>.json + summaries
```

Run after the ERS parquets change (Steps 1 to 1c in [RETROFITS.md](RETROFITS.md)). It does not
depend on `fsa_json`; the page joins the two by `HOUSEID`.

- The extract step picks the same audits as the main pipeline: oldest D and newest E.
- Per-home costs are whole dollars; summaries are computed before rounding.
- Rows are stored without blanks: `[id, mask0, mask1, <values>]`. `retroExpand()` in
  `assets/retrofits.js` rebuilds them. Add a column in `COLUMNS` and `home_row()`.
- `retrofits/data/` and `retrofit_costs_json/` are gitignored; the second is published on `gh-pages`.

**Rates:** `python Python/rates_etl.py --refresh --retrofits`, then rebuild `province_json/` (steps 3 to 5 in
[RETROFITS.md](RETROFITS.md)) and the payback files above. They must change together, because the stored results use
the same prices.

