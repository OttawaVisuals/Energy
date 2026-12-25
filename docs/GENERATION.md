# Homes per unit of generation (`generation.html`)

How many all-electric homes one unit of generation produces enough electricity for, over a
year, by province.

```text
homes = units × MW × 8,760 × capacity factor × (1 − grid loss) ÷ MWh per home
```

## Refresh

```text
python Python/generation_etl.py --refresh
```

Needs `openpyxl` and a local `fsa_json/`. Writes `generation_json/generation.json`.
Downloads are cached in `Python/generation_cache/`.

## Unit sizes

| Unit | Size | Source |
|---|---|---|
| Wind turbine | Median of turbines commissioned in the latest 5 years | NRCan Canadian Wind Turbine Database |
| Solar | Fixed 1 MW DC | Chosen block; solar has no natural unit |
| Hydro | 25th, 50th, 75th percentile of Canadian stations | NACEI renewable power plants, 1 MW or more (August 2017) |
| SMR | 300 MW | CNSC, Darlington new nuclear project |
| Large reactor | 878 MW net | OPG, Darlington 3,512 MW ÷ 4 |

## Capacity factors

- Wind, hydro, nuclear: StatCan generation (25-10-0015) ÷ capacity (25-10-0022) × hours,
  2023–2025 pooled, all classes of producer.
- Solar: NRCan municipal photovoltaic potential (kWh/kWp, south-facing, tilt = latitude),
  median per province. StatCan solar generation is implausibly low in several provinces and
  is not used.
- A province without nuclear uses Ontario's factor. A province without hydro data uses
  Canada's. The page marks borrowed values.

## Home electricity use

Median `EGHFCONELEC` of post-retrofit EnerGuide records with a heat pump, no natural gas,
oil, propane or wood, and no solar PV. The kept and dropped counts are in the JSON
(`home_qa`) and in the page's advanced methodology.

## Grid losses

Slider, 0–15%, default 5%: World Bank transmission and distribution losses for Canada
(5.1% in 2023), read through [CEIC](https://www.ceicdata.com/en/canada/environmental-energy-production-and-consumption).
National only. The original World Bank series has not been opened. The slider range is a
choice.

## Limits

- Yearly totals only. They do not show whether supply meets demand in a given hour, and
  solar is lowest in winter when electric homes use the most.
- Home use is modelled, mostly houses, from audited homes. Alberta's sample is very small.
  Territories are not covered.
- Year-end capacity understates factors where plants were added during a year.
- Hydro and nuclear factors reflect how plants were run, including outages and refurbishment.
- Hydro sizes are whole stations, and the source dates from 2017.
- No land area, cost, emissions or natural gas.
