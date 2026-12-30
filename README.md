# Energy Suite — Canadian energy data tools

A collection of interactive, open-data tools about how Canada uses energy:
home retrofits, new construction, heat pumps, geothermal potential, grid
emissions, energy prices and construction activity. Every tool follows the same
pattern: an offline Python pipeline turns public data into compact
JSON, and a single self-contained HTML page renders it — no backend, hosted on
GitHub Pages.

> **📋 [ROADMAP.md](ROADMAP.md)** — what is live, in progress and next.
>
> **🔎 [Sources](https://ottawavisuals.github.io/Energy/sources)** — the main data sources, with links and reuse terms.

**🏠 [Landing page →](https://ottawavisuals.github.io/Energy/)** — one card per
tool, the public front door.

## 🔗 Live tools

| Tool | What it is | Live page |
|---|---|---|
| 🏠 **Retrofit Explorer** | 1.54M real Canadian home-energy retrofits (NRCan EnerGuide audits, 2004–2026) — savings, measures, per-FSA drill-down | [/retrofits](https://ottawavisuals.github.io/Energy/retrofits) |
| 📈 **Retrofit Insights** | National big-picture view of the same 1.54M retrofits — leaderboards, choropleth, what makes a retrofit work, climate/equity linkage, missed-opportunity ranking, program-era timeline | [/retrofit-insights](https://ottawavisuals.github.io/Energy/retrofit-insights) |
| 🏡 **New Homes Explorer** | How efficient new construction actually is — as-designed vs as-built EnerGuide evaluations | [/newhomes](https://ottawavisuals.github.io/Energy/newhomes) |
| 🔥 **Heat Pump Explorer** | Hourly simulation of switching to a cold-climate heat pump in 14 cities: energy, GHG, costs, backup needs | [/heatpump](https://ottawavisuals.github.io/Energy/heatpump) |
| 🌍 **Ottawa Geothermal Map** | Ground-source heat pump screening for Ottawa: conductivity from 55k water wells, drilling difficulty, grid capacity | [/Geothermal/output/](https://ottawavisuals.github.io/Energy/Geothermal/output/) |
| 📊 **CEUD Explorer** | NRCan's Comprehensive Energy Use Database, browsable — all 5 sectors, national + provincial | [/ceud](https://ottawavisuals.github.io/Energy/ceud) |
| 🏗️ **Construction Tracker** | Permits, housing starts and construction investment — national / provincial / metro | [/construction](https://ottawavisuals.github.io/Energy/construction) |
| 🧱 **Permits Explorer** | Nine municipal permit desks at permit level — full history, density maps of where building happens, who files the permits, approval and build times | [/permits](https://ottawavisuals.github.io/Energy/permits) |
| ⚡ **Grid Dashboard** | Ontario/Alberta generation mix & emissions intensity, plus the average-vs-marginal emissions explainer | [/grid](https://ottawavisuals.github.io/Energy/grid) |
| 🏙️ **District Energy Explorer** | What district energy is, the 254 Canadian systems in the national inventory, who funds them, and why growth is slow | [/districtenergy](https://ottawavisuals.github.io/Energy/districtenergy) |
| 🏠 **New Heat Pumps** | Models eligible for the federal National Heat Pump Rebate, by size and cold-weather performance, and homes that could qualify by postal area | [/newheatpumps](https://ottawavisuals.github.io/Energy/newheatpumps) |
| 📉 **Cost of Peak** | What it costs to serve new peak electricity demand | [/costofpeak](https://ottawavisuals.github.io/Energy/costofpeak) |
| 🔌 **Homes per Power Plant** | How many all-electric homes one unit of wind, solar, hydro or nuclear supplies over a year | [/generation](https://ottawavisuals.github.io/Energy/generation) |
| ⏱️ **Construction Length** | How long homes and larger buildings take to build, from city permits and CMHC | [/buildtime](https://ottawavisuals.github.io/Energy/buildtime) |
| 🎮 **The Cold Call** | Browser escape room for training: a heat pump service call on a cold night | [/coldcall](https://ottawavisuals.github.io/Energy/coldcall) |
| 🎯 **Energy Quiz** | Ten questions on how Canada uses energy and builds homes | [/quiz](https://ottawavisuals.github.io/Energy/quiz) |
| 🗺️ **Project Atlas** | Internal status & assumptions page for the suite | [/project-atlas](https://ottawavisuals.github.io/Energy/project-atlas) |

**In progress:** the Ottawa Case Study (heat demand, electrification and the grid), and fixes from
the [December 2026 audit](docs/AUDIT_2026-12-22.md). See the [roadmap](ROADMAP.md).

## 📖 Documentation per project

| Project | Docs |
|---|---|
| Retrofit Explorer | [docs/RETROFITS.md](docs/RETROFITS.md) — data pipeline, unit conversions, matching rules, emissions, limits |
| Retrofit Insights | [docs/RETROFIT_INSIGHTS.md](docs/RETROFIT_INSIGHTS.md) |
| Retrofit Costs (inside Retrofit Explorer) | [docs/RETROFIT_COSTS.md](docs/RETROFIT_COSTS.md) — REMDB pairing, per-measure formulas, utility-rate sourcing, every assumption |
| New Homes Explorer | [docs/NEWHOMES.md](docs/NEWHOMES.md) |
| Heat Pump Explorer | [docs/HEATPUMP.md](docs/HEATPUMP.md) (project doc) · [HeatPump/METHODOLOGY.md](HeatPump/METHODOLOGY.md) (methodology) |
| Ottawa Geothermal Map | [Geothermal/README.md](Geothermal/README.md) (also covers heat demand and electrified load) |
| Ottawa Case Study | [HEATDEMAND_PLAN.md](HEATDEMAND_PLAN.md) (active plan) |
| CEUD Explorer | [docs/CEUD.md](docs/CEUD.md) |
| Construction Tracker, Construction Length | [docs/CONSTRUCTION.md](docs/CONSTRUCTION.md) |
| Permits Explorer | [docs/PERMITS.md](docs/PERMITS.md) |
| *(cross-cutting)* Open questions for NRCan | [docs/ENERGUIDE_QUESTIONS.md](docs/ENERGUIDE_QUESTIONS.md) — consolidated EnerGuide/HOT2000 questions across all ERS-based tools |
| New Heat Pumps | [docs/NEWHEATPUMPS.md](docs/NEWHEATPUMPS.md) |
| Cost of Peak | [docs/COSTOFPEAK.md](docs/COSTOFPEAK.md) |
| Homes per Power Plant | [docs/GENERATION.md](docs/GENERATION.md) |
| The Cold Call | [docs/COLDCALL.md](docs/COLDCALL.md) |
| Energy Quiz | [docs/QUIZ.md](docs/QUIZ.md) |
| *(cross-cutting)* Colours, icons, layout | [docs/STYLE_GUIDE.md](docs/STYLE_GUIDE.md) |
| *(cross-cutting)* EnerGuide field list | [docs/ERS_DATA_DICTIONARY.md](docs/ERS_DATA_DICTIONARY.md) |
| *(cross-cutting)* CMHC housing tables | [docs/HMIP_CATALOGUE.md](docs/HMIP_CATALOGUE.md) |
| Grid Dashboard | [docs/GRID.md](docs/GRID.md) |
| District Energy Explorer | [docs/DISTRICT_ENERGY.md](docs/DISTRICT_ENERGY.md) — sources, rules, limits · [docs/DISTRICT_ENERGY_FUNDING.md](docs/DISTRICT_ENERGY_FUNDING.md) — funding programs |
| District Energy deck (draft) | [docs/DISTRICT_ENERGY_DECK.md](docs/DISTRICT_ENERGY_DECK.md) — slide order, border-crossings map sources and limits, open licence question |
| Completed plans (archive) | [docs/archive/](docs/archive/README.md) |

## 🗂️ Repository layout

```
Energy/
├─ *.html                    # one page per tool
├─ assets/                   # shared site theme, retrofits.css/.js, og/ preview cards
├─ ROADMAP.md                # ← the project tracker
├─ README.md                 # this file
├─ HEATDEMAND_PLAN.md        # active plan: Ottawa Case Study
├─ docs/                     # per-project docs + docs/archive/ (completed plans)
├─ Python/                   # all ETL/pipeline scripts (each has a docstring)
├─ HeatPump/                 # heat pump tool: pipeline, data, methodology
├─ Geothermal/               # geothermal map: scripts, data, output site
├─ GridCapacity/             # Hydro Ottawa feeder capacity fetch
├─ FSA_Maps/                 # simplified FSA boundary GeoJSONs per province
├─ Census/                   # StatCan 2021 census profile source (gitignored)
├─ retrofits/                # Retrofit Costs inputs: REMDB workbooks (USCosts/),
│                            #   per-province intermediates, review pages
│
│  # generated data — published on the gh-pages branch, gitignored on main
│  # (present on your disk after running the pipelines; fetched same-origin):
├─ province_json/  fsa_json/         # Retrofit Explorer
├─ retrofit_costs_json/              # Retrofit Costs POC (joined client-side by HOUSEID)
├─ insights_json/                    # Retrofit Insights (national)
├─ climate_json/                     # per-FSA HDD/CDD (ECCC normals, static)
├─ newhomes_json/  newhomes_fsa/     # New Homes Explorer
├─ ceud_json/                        # CEUD Explorer
├─ construction_json/                # Construction Tracker (auto-refresh monthly)
├─ permits_json/                     # Permits Explorer (nine municipal permit desks)
├─ districtenergy_json/              # District Energy Explorer (CEEDC inventory)
├─ grid_json/                        # grid dashboard data (auto-refresh weekly)
├─ prices_json/                      # energy prices by province (gas and oil auto-refresh monthly)
├─ census_json/  geo_json/  lookup/  # shared lookups (census, geometry, AHRI, windows)
└─ utility_rates_reference.json      # bill-card rates (fetched by retrofits.html)
```

## 🌿 Branches — code on `main`, data on `gh-pages`

| Branch | Holds | History |
|---|---|---|
| `main` | pages, `assets/`, `Python/`, per-tool pipelines, docs, trackers | full — the decision record |
| `gh-pages` | the published site: pages + every generated data tree | **one commit, force-pushed each deploy** |

GitHub Pages publishes `gh-pages`, so the data sits next to the pages and every
`BASE_URL` is simply `'./'`. Generated trees are gitignored on `main`: they live
on local disk and are rebuilt by re-running the pipelines. Data versions are
deliberately not kept — the *process* is what has to be defensible, and the
process is versioned on `main`.

Publish with `./deploy.sh` (rebuilds `gh-pages` from the working tree as a
single commit). `.nojekyll` is required — the data trees contain `_index.json`
files and Jekyll drops underscore-prefixed paths.

## ⚙️ Automated refreshes (GitHub Actions)

| Workflow | Cadence | Data |
|---|---|---|
| `grid-refresh.yml` | weekly (Mon 13:00 UTC) | `grid_json/` |
| `construction-refresh.yml` | monthly (20th 14:00 UTC) | `construction_json/` |
| `rates-refresh.yml` | monthly (3rd) | `prices_json/` (gas and oil) |

Electricity, Alberta gas, propane and wood prices are entered by hand in `Python/energy_price_inputs.json`.
The monthly run warns when one is due for review. Ontario electricity changes every November 1.

`lookup/ahri_numbers.json` is a fixed snapshot from 2026. AHRI does not allow automated access.

Everything else (ERS retrofit/new-homes data, CEUD, census, geothermal) refreshes
manually — run orders are documented in each project's doc above.

## About the data

All sources are public/open data: NRCan (EnerGuide/ERS audits, CEUD), Statistics
Canada (census, permits, starts, investment), CMHC, IESO/AESO, ECCC, OEB/Hydro
Ottawa, Ontario GSC water-well records, NEEP, and provincial utility tariffs.
Figures derived from EnerGuide audits are **modelled** estimates, not metered
bills — each page carries its own methodology section and caveats.
