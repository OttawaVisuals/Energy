# Grid Dashboard

**Page:** [grid.html](../grid.html) · **Live:** https://ottawavisuals.github.io/Energy/grid

Generation mix, capacity use, demand, price and intertie history for Ontario and Alberta,
the last 24 hours and 12 months, and the **average vs marginal emissions** explainer used by
the Heat Pump Explorer.

## Pipeline

```
Python/grid_etl.py                  # -> grid_json/{grid_on,grid_ab,grid_qc,meta}.json
                                    #   last 14 days hourly + ~12 months daily min/mean/max
HeatPump/pipeline/grid_common.py    # shared fetch, parse and emission factors
.github/workflows/grid-refresh.yml  # runs grid_etl.py weekly, Mondays 13:00 UTC

Python/grid_history_etl.py          # -> grid_json/grid_{on,ab}_history.json (monthly).
                                    #   Manual. Caches ~120 MB of IESO files on first run.
Python/build_grid_seasonal.py       # -> grid_json/typical_day_{on,ab}.json. Manual; rerun
                                    #   when HeatPump/data/processed/grid_ef_{on,ab}.json change.
Python/bioheat_etl.py               # -> grid_json/bioheat.json. Manual; one-time source file.
```

Emission-factor method: [HeatPump/METHODOLOGY.md](../HeatPump/METHODOLOGY.md).

## Coverage

- **Ontario (IESO):** fully live; the yearly XML report is fetched again on each run.
- **Alberta (AESO):** parsed from CSD zip files placed by hand in `HeatPump/data/raw/aeso/`;
  AESO's API needs a registered key. The page shows a banner when Alberta data is old.
- **Quebec:** one flat emission factor on a context card.

## History section

| Chart | IESO report | Ontario from | Alberta from |
|---|---|---|---|
| Generation mix | `GenOutputbyFuelMonthly` | 2015-01 | 2015-01 (AESO CSD files) |
| Capacity factor by fuel | `GenOutputCapabilityMonth` | 2019-05 | 2015-01 (AESO `Maximum Capability`) |
| Demand | `Demand` | 2002-05 | none |
| HOEP price | `PriceHOEPAverage` | 2002-05 | none |
| Intertie flows (Advanced) | `IntertieScheduleFlowYear` | 2018-01 | none |
| Global Adjustment | `GlobalAdjustment` | 2025-08 (IESO keeps about 14 months) | none |

Reports come from the open listing at `reports-public.ieso.ca/public/`. A period with no
data shows as a gap.

**Capacity factor means different things by fuel.** For gas, hydro, nuclear and biofuel,
Ontario publishes registered `Capability`. For wind and solar it publishes only `Available
Capacity`, a weather-adjusted forecast. So Ontario's wind and solar figure is the share of
*available* wind or sun used, not the share of nameplate. Alberta uses nameplate-like
`Maximum Capability` for every fuel, so the two provinces' wind and solar figures are not
comparable. The page says so.

## Biomass heat section

National, not tied to the province selector: installed heat capacity of commercial and
institutional biomass boilers.

- **Source:** NRCan/CanmetENERGY *Commercial and Institutional Bioheat Database 2023, Public
  Version*. 643 systems, 475 MWth: Quebec 190, BC 68, Ontario 49.
- **Parsing:** fixed word lists for sector, fuel type and fuel source. The script stops on a
  missing, repeated or unreadable row. Two source typos are fixed; 23 blank fuel sources
  show as "Not stated".
- **Rights:** the file states no licence. We treat it as public NRCan data because NRCan
  links to it. Cite NRCan/CanmetENERGY.

## Limitations

- **What the data can't tell us:** Alberta demand, price or intertie history; real metered
  output of biomass boilers; wood volumes, wood trade or residential wood heat.
- **What we assumed:** the shared emission factors, and that Alberta's latest hand-placed
  file is recent enough.
- **What would change the answer:** a scriptable AESO source, or nameplate capacity for
  Ontario wind and solar.

Charts are hand-written SVG with no chart library.
