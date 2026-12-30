# Heat Pump Explorer

**Page:** [heatpump.html](../heatpump.html) · **Live:** https://ottawavisuals.github.io/Energy/heatpump ·
**Method:** [HeatPump/METHODOLOGY.md](../HeatPump/METHODOLOGY.md)

## What it is

An hour-by-hour simulation of moving a Canadian home from its current heating system to an
air-source heat pump. Pick a city, a design heat load, a performance tier, a capacity and a
backup. The page runs 8,760 hours of a typical year in the browser and reports energy,
emissions, operating cost and how much of the winter the heat pump can carry.

It covers **14 cities** in seven provinces. It is a **screening tool**: good for direction
and rough size, not a heat-loss assessment or a contractor's quote.

The page has a plain "How it works" section for homeowners and a technical one with
formulas, field names, sources and limits.

## What it is built from

| Input | Source |
|---|---|
| Hourly weather, typical and historical | ECCC CWEC2020, CWEEDS 2020, MSC Datamart |
| Design temperatures | ~24-year station record; NBC 2020 Table C-2 shown as reference |
| Home heat load | User-set design load; EnerGuide/ERS audits for the on-screen reference and the real-homes explorer |
| Heat pump performance | Nine AHRI-certified units, curves digitized from manufacturer datasheets |
| Grid emissions | IESO and AESO hourly generation; TAF's NIR-derived gas intensity; StatCan/ECCC inventory averages |
| Lifecycle terms | TAF *Fugitive Methane*; IPCC AR6 refrigerant GWPs; manufacturer charge data |
| Operating cost | One price per fuel and province: Canada Energy Regulator, Statistics Canada, Hydro Ottawa, ATCO |

## How it is put together

```
HeatPump/pipeline/*.py   →   HeatPump/data/processed/*.json   →   heatpump.html
```

- `HeatPump/app/engine.js` holds the simulation as one dependency-free function, mirrored in
  Python for testing. Run order and commands are in METHODOLOGY.md §11.
- `HeatPump/pipeline/grid_common.py` holds the fetch, parse and emission-factor code shared
  with [grid.html](../grid.html). Changing a factor there changes both tools, so regenerate
  both data trees.
- `grid_ef_{ab,on,qc}.json` stay on local disk and are not published; the page reads
  `grid_ef_annual.json`.
- `house_profiles_<city>.json` values are rounded by size: 100 and over to a whole number,
  10-100 to one decimal, under 10 to two.
