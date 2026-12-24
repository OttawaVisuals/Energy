# Roadmap

What is live, in progress and next. Updated 2026-12-24.

Past decisions and dated notes: [docs/archive/ROADMAP_LOG_2026.md](docs/archive/ROADMAP_LOG_2026.md).
Finished build items: [docs/archive/ROADMAP_COMPLETED.md](docs/archive/ROADMAP_COMPLETED.md).

## Live

| Tool | Doc | Data refresh |
|---|---|---|
| [Retrofit Explorer](https://ottawavisuals.github.io/Energy/retrofits) | [RETROFITS](docs/RETROFITS.md), [RETROFIT_COSTS](docs/RETROFIT_COSTS.md) | manual, when NRCan updates its files |
| [Retrofit Insights](https://ottawavisuals.github.io/Energy/retrofit-insights) | [RETROFIT_INSIGHTS](docs/RETROFIT_INSIGHTS.md) | manual, with the Retrofit Explorer |
| [New Homes Explorer](https://ottawavisuals.github.io/Energy/newhomes) | [NEWHOMES](docs/NEWHOMES.md) | manual |
| [Heat Pump Explorer](https://ottawavisuals.github.io/Energy/heatpump) | [HEATPUMP](docs/HEATPUMP.md), [METHODOLOGY](HeatPump/METHODOLOGY.md) | prices monthly, the rest manual |
| [New Heat Pumps](https://ottawavisuals.github.io/Energy/newheatpumps) | [NEWHEATPUMPS](docs/NEWHEATPUMPS.md) | manual |
| [Cost of Peak](https://ottawavisuals.github.io/Energy/costofpeak) | [COSTOFPEAK](docs/COSTOFPEAK.md) | manual |
| [Grid Dashboard](https://ottawavisuals.github.io/Energy/grid) | [GRID](docs/GRID.md) | weekly, Monday |
| [CEUD Explorer](https://ottawavisuals.github.io/Energy/ceud) | [CEUD](docs/CEUD.md) | manual, yearly |
| [District Energy Explorer](https://ottawavisuals.github.io/Energy/districtenergy) | [DISTRICT_ENERGY](docs/DISTRICT_ENERGY.md) | manual |
| [Ottawa Geothermal Map](https://ottawavisuals.github.io/Energy/Geothermal/output/) | [Geothermal/README](Geothermal/README.md) | manual, yearly |
| [Construction Tracker](https://ottawavisuals.github.io/Energy/construction) and [Construction Length](https://ottawavisuals.github.io/Energy/buildtime) | [CONSTRUCTION](docs/CONSTRUCTION.md) | monthly, 20th (Construction Length manual) |
| [Permits Explorer](https://ottawavisuals.github.io/Energy/permits) | [PERMITS](docs/PERMITS.md) | monthly, 20th |
| [The Cold Call](https://ottawavisuals.github.io/Energy/coldcall) | [COLDCALL](docs/COLDCALL.md) | none |
| [Energy Quiz](https://ottawavisuals.github.io/Energy/quiz) | [QUIZ](docs/QUIZ.md) | manual |
| [Sources](https://ottawavisuals.github.io/Energy/sources) and [Project Atlas](https://ottawavisuals.github.io/Energy/project-atlas) | none | by hand |

## In progress

### Site audit

[docs/AUDIT_2026-12-22.md](docs/AUDIT_2026-12-22.md) lists every finding. Still open:

| Finding | What | Needs |
|---|---|---|
| 44, 45 | Geothermal map: feeder capacity missing from the scores, and the conductivity panel cannot be edited | a rebuild |
| 37, then 17 | Gas and Alberta electricity prices are from 2024; one price table for all pages | rules for the current tariffs |
| 38 | Ontario new-home emissions look too low | a check of the source field |
| 41 | Alberta hourly emission factors are up to 30% above the current published series | a refit |
| 40, 42, 43 | Heat Pump comparison table, methane and N₂O weights, out-of-date script notes | small fixes |
| 39 | Year labels overlap on phones, Construction page | small fix |
| 18, 28 | NEEP and AHRI reuse rights; "Provisional" note on the Heat Pump page | Simon's decision |

Also to decide: retire Project Atlas; delete or publish `heatpumpAC.html`; artwork for three home page tiles; publish the Quiz update of 2026-12-10.

⚠️ Local `construction_json` and `permits_json` are older than the live copies. Refresh them before a full `./deploy.sh`.

### Ottawa Case Study

Where electrifying heat would strain the grid, and where geothermal could help. Plan: [HEATDEMAND_PLAN.md](HEATDEMAND_PLAN.md).

- **Done:** building stock, heat demand, electrified load, totals per map square ([method](Geothermal/README.md#310-building-stock-build_building_stockpy)).
- **Next:** totals per feeder, with a factor for buildings not peaking together. Current peaks are upper limits.
- **Then:** new map layers, and the case-study page.

### Other

- **District Energy deck:** draft, internal. Confirm the pipeline-line licence with the CER.
- **The Cold Call:** playtest with colleagues.
- **Retrofit Costs:** marked "Proof of concept" on the page. See the list below.

## Next, by tool

**Heat Pump Explorer**
- Decide whether the fixed upstream methane (1.5%) and line loss (5%) are enough, or bring back adjustable values.
- Credit for an air conditioner the home would have bought anyway, as an option.
- Forward-looking grid emissions from CER *Canada's Energy Future*.
- Simulate units of 42,000 BTU/h and above.
- Keep one copy of the engine. `HeatPump/app/engine.js` and `heatpump.html` hold the same code twice.

**Retrofit Costs**
- A Canadian price source, so US prices are not needed.
- Real data on house footprint shape.
- Gas prices for NL, PE, NT, NU and YT.
- Payback for the low and high price bands.

**CEUD Explorer**
- "Why energy changed" chart, a commercial total for Canada, and other provinces.
- Confirm the Canadian ENERGY STAR thresholds.
- Find why commercial electricity in Tables 35-54 is 0.7% below Table 1.

**District Energy Explorer**
- Read Income Tax Act s.127.45: does the Clean Technology credit cover heat-network pipes?
- Confirm funding dates (Québec 2027-03-31, SREPs, ICIP), and check ON, NS, NB, SK and MB ministries directly.
- Show the Ottawa federal district energy system before and after its conversion.
- Ask FCM and CIB about using their project descriptions.

**Others**
- New Heat Pumps: filters by capacity, ducting and brand family. `Python/nhpr_ahri_pilot.py` cannot run any more: keep or delete.
- Cost of Peak: test more solar and wind resource classes.
- Quiz: questions on retrofits and heat pumps.
- Send [ENERGUIDE_QUESTIONS](docs/ENERGUIDE_QUESTIONS.md) to NRCan. Question 1 matters most.

## Ideas, not planned

1. **Large buildings:** compare Ontario buildings on reported energy use (EWRB).
2. **Solar:** adoption against potential, by postal area.
3. **A second city** for the case study.
4. **Bill comparator:** what would switching cost me?
5. **EV charging** added to the feeder analysis.
6. **CMHC rents and rental stock** by year of construction ([HMIP_CATALOGUE](docs/HMIP_CATALOGUE.md)). Check the licence first. Rents cannot be converted to postal areas: most cells are hidden.

## Keeping this file short

- One line per open item. When it ships, delete it here and add it to `docs/archive/ROADMAP_COMPLETED.md`.
- Record a decision and its reason in the commit message, and in `docs/archive/` if it is a large one.
