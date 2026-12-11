# CEUD Explorer

2026-10-31: shared artwork/header and chart polish, including phone-sized SVG
coordinates and fewer axis labels; displayed KPI values match the prior page.
See [Visual polish](VISUAL_POLISH.md). Publication pending.

2026-10-30: matching tab icon and social preview added; see [branding](BRANDING.md).

2026-10-30: approved landing-page icon option 2 pairs a donut chart with sector
symbols (`assets/icons/ceud.png`). The chart is schematic; segment sizes do not
represent actual sector shares. Applied locally; Published 2026-10-30.

`ceud.html` — NRCan's **Comprehensive Energy Use Database** (the government's own
"how Canada uses energy" tables) turned into one browsable page: all 5 sectors
(residential, commercial/institutional, industrial, transportation, agriculture),
national + provincial, energy use / GHG / intensities / drivers, with
plain-language explainers.

**Live:** https://ottawavisuals.github.io/Energy/ceud

## Pipeline

```
Python/ceud_etl.py        # scrapes NRCan CEUD HTML tables (cached in
                          #   Python/ceud_cache/) -> ceud_json/ (one compact
                          #   JSON per sector x region)
```

- Original plan & build prompts: [archive/CEUD_PLAN.md](archive/CEUD_PLAN.md)
- Source quirks and table-numbering notes: `Python/ceud_source_notes.md`

CEUD is updated by NRCan roughly annually — refresh is manual (rerun the ETL
when a new data year appears; no scheduled workflow).

## Provincial residential deep-dive (Ontario published 2026-12-08; all provinces built 2026-12-08)

Added to `ceud.html` for **Residential + any province or the Territories** (not Canada, whose tables use a different 50-table layout and stay on the older sections): a section of 38 charts in
five parts (stock & size, heating, cooling & hot water, appliances, emissions &
end-use), each with a plain note and an advanced "How this is calculated", plus a page
methodology (simple and advanced). Chart engine: `assets/ceud-charts.js`
(`CeudCharts.mount(container, spec)`, no dependencies).

**Pipeline:** `Python/ceud_residential.py --region <code>` or `--all` (imports the downloader and parser from
`ceud_etl.py`) reads all 41 residential tables of one region of the CEUD 2023 release (identical layout and row labels in all 10 provinces and the Territories, checked 2026-12-08) and
writes `ceud_json/res_<code>_detail.json` (about 240-260 KB each): `tables` (every table, parsed;
dash cells `null`), `derived` (grid intensity, GHG including electricity, energy per
appliance, weather-adjusted heating, the 44-cell archetype table) and `checks` (10 of
10 reconciliations pass, largest difference 0.001). Run `python Python/ceud_residential.py --all`
(`--refresh` re-downloads). All 11 regions: 10 of 10 reconciliations pass. `ceud_json/` is gitignored on `main`: the file must be added
to `gh-pages` explicitly (`git add -f`).

**Aggregation map (Ontario residential).** Table 1 = Table 2 = 34+36+38+40 (by source)
= 35+37+39+41 (by end-use). Tables 3, 4, 5, 10, 12 totals = Table 2 end-use rows;
Table 7 = heating by vintage, Table 8 = by system type, Table 13 = by appliance.
Table 21 = 22+23+24+25. Table 9 (GHG) is only a check. Canada has 50 tables with
different numbering, so other regions must be mapped by title, not number.

**Decisions and why**
- Ontario first, other provinces and sectors after: one proven pipeline and chart set
  first (decided with Simon 2026-12-08).
- **GHG including electricity is our calculation**, because NRCan's tables exclude it.
  Fuel factors from ECCC "Emission factors and reference values" (gas 1,921 g/m3 ÷
  38.39 MJ/m3 = 50.04 kg/GJ; heating oil 71.01 incl. CH4 and N2O at AR5; other 61.16 from
  the CEUD-implied factor, matches propane; wood 0 as biomass, Simon's call). Electricity:
  National Inventory Report 1990-2024, Annex 7 (Tables A7-2 to A7-14, province by province), **consumption**
  basis, extracted by `Python/ceud_grid_annex7.py` into the committed `Python/ceud_grid_annex7.json`; published for 1990, 2005, 2010, 2015, 2019-2023, other years linearly interpolated
  and hatched on the page. Natural gas factor is per province (ECCC offset-system Table 1.3, 2026, marketable: 1,915 to 1,966 g/m3). **Territories** = generation-weighted mean of Yukon, NWT and Nunavut (Nunavut has no 1990 value); Annex 7 gives generation, not consumption, so this is approximate. Our non-electric total is within 2.3% of NRCan's
  "excluding electricity" total every year (largest gap 2017). See memory note
  `ceud-ghg-emission-factor-decisions`.
- **Basis rule:** housing stock (6,207k) for stock/system/vintage/thermal tables,
  households (5,900k) for per-household tables; never mixed in one ratio.
- Weather-adjusted heating (PJ ÷ Heating Degree-Day Index, Table 8) kept, labelled as
  our calculation; the index base year and stations are undocumented.
- The 16.0 SEER line is the US ENERGY STAR v6.0 level (Table 1, "allowable prior to
  2022"), labelled US; the Canadian threshold is unconfirmed.

**Limitations**
- *Can't tell us:* real metered use; the content of "Other appliances"; why thermal
  need (Tables 32/33) is about 37% above NRCan's own space-heating energy.
- *Assumed:* wood = 0; grid average rather than marginal factor; one central AC per home;
  gas CH4/N2O (about 0.5%) not added; mixed-appliance unit totals weight a fridge like a
  dishwasher.
- *Would change the answer:* generation-basis grid factors (roughly 8-12% lower);
  published grid values for interpolated years; NRCan documentation of the 2016+
  vintages (identical average sizes in every type, so they look assumed) and of the
  heat pump jump after 2019.
- Findings flagged on the page: water heater fuel shares are identical across building
  types; mobile homes' household count (15k) is far below their dwellings (28k); the fall
  in older homes' heating energy comes from modelled furnace upgrades and milder winters,
  not insulation (Table 33 is flat); gas dryers fell while gas ranges doubled.

**Other provinces (2026-12-08):** the written findings (18 sentences such as "heat pumps supply 1.6% of space-heating energy") are now generated from each region's own tables by `drawOnFindings()` in `ceud.html`, facts only. Interpretive sentences (why the thermal need is 37% above NRCan's heating energy, the 2006 SEER step, furnace-upgrade explanations, "2016+ vintages look assumed") stay Ontario-only (`data-on-only`) because they were not verified for other provinces. The 2016-20 / 2021+ hatching on the size chart is now data-driven: sizes are identical in some building types only (all four in none of the provinces; e.g. Quebec 3 of 4, Saskatchewan 0). NRCan's central-AC SEER series is identical in all 11 regions (one national series), stated on the page. Emissions sentences are generated per region too. Cross-check run for all 11 regions 2026-12-08 (and shown on the page, computed live): our gas + oil + other emissions are within 0.3% (NL, PE, NS, NB, Territories) to 3.8% (BC 2014) of the same rows in NRCan's "excluding electricity" table in every year; gas runs about +1.9% high from Quebec west (ECCC marketable factor 50.0 kg/GJ vs NRCan's implied ~49.1); Alberta oil +5.2%, BC oil -2.1% (small volumes). **Wood is the material gap:** NRCan counts it at about 23.5 kg/GJ, we count 0 (Simon's biomass call), which leaves out 0.92 Mt in Quebec (32% of NRCan's total) and 0.4-12% elsewhere. Quebec, Manitoba and BC emissions are almost all fuel because their grids are near-zero carbon.

**Canada deep-dive (2026-12-08):** `Python/ceud_residential_canada.py` builds `ceud_json/res_ca_detail.json` (263 KB) by aggregating the 11 regional detail files, not from NRCan's separate 50-table Canada release (used only as a cross-check). Row rules (classified by label/section): sum PJ, Mt, thousands and million m2 (including the "Shares (%)" rows in T16/19/29, which are really totals); recompute energy per m2 / per household as a weighted mean using the same table's floor-space or household row (equals sum/sum); GHG intensity weighted by total energy; degree-day indices weighted by space-heating (heating) or space-cooling (cooling) energy; appliances per household weighted by households; thermal need weighted by each building type x vintage's stock (per household) or floor space (per m2); efficiency, EER/SEER, capacity ratio and dual-system rows are one national series (spread asserted 0). Emissions including electricity are the sum of each region's own `ghg_by_type`, so each province keeps its own grid and gas factor; the Canada grid line is the electricity-weighted average and counts as interpolated whenever any region's factor is. Checks: 12 of 12 internal; total energy and each fuel total within 0.39% of the NRCan Canada release for every year (our gas/oil/other GHG within 2.1% of NRCan's excluding-electricity rows). Limits: Canada degree-day indices and thermal need are our approximations, not NRCan figures; regional indices' base years are unstated. Two source quirks handled: Manitoba labels its last vintage "2022_after" (others "2021_after"; 20 such labels, same position); the `--all` flag in `ceud_residential.py` excludes Canada, so run the Canada script after it.

**Fuel and end-use icons (2026-12-08):** ten icons in the same inline-sprite style as the building types (`fi-gas/oil/elec/wood/other`, `fi-heat/water/app/light/cool`), 48x48, 3 px stroke, 18% tint. Used by `legendDot()` for the main page's `energy_source` and `end_use` legends and by the chart engine's legend through `CeudCharts.iconFor(label, colour)`, which matches exact series labels (so "Electric" heating systems get the bolt; grouped rows like "Wood, other, dual" and "Heat pump" keep a plain dot). Colour changes made with them: appliances `#378ADD` to `#533AB7`, lighting `#533AB7` to `#2E8B57`, space cooling `#1A7A55` to `#1A9FC4`, wood `#6B8E23` to `#7A5C3A` (wood and "other" are both browns; the log-with-leaf icon is what separates them). Cooled-floor-space bar is cyan and the cooling energy-per-m2 line `#0E6F8A`. Not done: heating-system, appliance and cooling-type icons.

**Heating-system icons (2026-12-08):** five more symbols in the same sprite (`fi-hp` heat pump with fan blades, `fi-base` electric baseboard, `fi-furnace`, `fi-boiler`, `fi-stove`). The heating-stock legend uses `fi-hp` and `fi-base` plus the existing gas, oil, wood and other icons; furnace, boiler and wood stove are defined and mapped by label but unused until a chart splits by system type. Baseboard blue matches electricity.

**Appliance icons (2026-12-08):** six more (`fi-fridge/freezer/range/washer/dryer/dish`) in the appliance-stock legend, each in its own `APPLIANCE_COLORS` colour. Washer = water wave, dryer = heat waves, freezer = chest with snowflake. Not drawn: other appliances (not charted).

**Cooling-type icons (2026-12-08):** `fi-ccool` (ceiling vent, Central) and `fi-rcool` (wall unit with louver and cold air, Room) on the two cooling charts (energy by type; stock by type), matched by label. Heat-pump cooling is not separate in the data.

**Sector tab icons (2026-12-08):** `fi-res/com/ind/tran/agr` (house, office tower, sawtooth factory, truck, wheat) in the header sector tabs. Monochrome (`currentColor`, follow the tab text colour) because the tabs sit on the navy bar. Commercial = general office tower (the sector also covers retail, schools, hospitals).

**Section navigation (2026-12-09):** sticky bar below the header with four groups (Big picture; Equipment & intensity; Homes in detail; Emissions & method) and a pill row for the active group, scroll-spy highlighting, and a Top link. A "What are you looking for?" card row opens the page body (10 questions, each a link to one section). Every `.section-head` has an id `s-*` (`s-headline`, `s-trends`, `s-where`, `s-compare`, `s-equipment`, `s-intensity`, `s-on-stock`, `s-on-heating`, `s-on-cooling`, `s-on-appliances`, `s-on-emissions`, `s-on-method`); ids avoid the `on-` prefix because `clearOnCharts()` empties every `#on-deepdive [id^="on-"]`. Items under `data-sector-only="residential"` are left out on other sectors; sections hidden only by Simple mode are listed with an "adv" tag and click switches to Advanced. Links update the URL hash (`#on-heating`) and open at that section after load. Code: `NAV_GROUPS`/`NAV_CARDS` and `nav*` functions in `ceud.html`. Plain JS, MutationObserver plus a 1 s idle check for async content. Limitation: phone-width layout not yet checked (the bars scroll sideways).

**Commercial deep-dive (2026-12-11):** `Python/ceud_commercial.py --all` writes `ceud_json/com_<region>_detail.json` for the 7 commercial regions (`atl`, `qc`, `on`, `mb`, `sk`, `ab`, `bct`; Canada's 78-table layout differs, tables 35+ are not per-activity blocks, so a Canada view must be summed from the regions). Layout, identical in all 7 regions (titles diffed 2026-12-10): Tables 1-3 totals by fuel, end use and activity type; 4-23 per activity by fuel and end use; 24-34 per end use (34 = street lighting); 35-54 per activity type, odd = lighting, auxiliary motors, auxiliary equipment, water heating, even = space cooling, space heating plus HDD/CDD. Tables 4-34 aggregate 35-54 (verified: end-use and activity sums match Tables 2 and 3 in every region), so the page is built from 35-54 with 1-3 and 34 kept as checks. Ten activity types are NAICS-style business categories (Offices include finance, insurance and real estate), not building shapes. Each block has its own floor space; cooling uses the cooled area, smaller than total area before 2023 (Option A: per-m2 figures divide each end use by its own block's floor space, matching NRCan). GHG: NRCan's tables exclude electricity. Fuel factors are NRCan's implied factors (Table 1 published GHG / PJ per fuel and year), so excluding-electricity totals reproduce the published figures; electricity = PJ / 3.6 x Annex 7 grid factor (`ceud_grid_annex7.json`); Atlantic = NL+PE+NS+NB and BC+Territories = BC+Territories, each weighted per year by residential electricity (`res_<p>_detail.json` Table 1), flagged `weighted`. Ontario's grid factor is interpolated in 16 of 24 years. **Modelled, not measured:** space-cooling fuel split is identical across all types; water-heating electric share is about 4% for every type; space-heating fuel shares are identical across types from 2001 (2023 Ontario: 13.5% electric, 83.1% gas, 0.2% oil, 3.2% other). The page therefore shows fuel for the region only. Table 39 (Transportation and Warehousing auxiliary equipment) has no fuel split in any region (blank, not zero). **Checks (23 per region):** all pass in Manitoba and Alberta. Known gaps: electricity in Tables 35-54 + street lighting is below Table 1 by 1.29 PJ (ON), 1.28 (QC), 0.17 (ATL), 0.14 (BCT), about 0.7% in Ontario, cause unknown; Saskatchewan's own space-heating fuel rows fall short of the block total by up to 1.02 PJ in 2005-2008 (NRCan's tables). Weather: heating intensity correlates only 0.07 to 0.45 with the HDD index, so no weather-adjusted number is shown; the index is drawn beside the intensity. Page: sections `s-cd-mix`, `s-cd-fuels`, `s-cd-end`, `s-cd-int`, `s-cd-ghg`, `s-cd-method` in `#com-deepdive` (`data-sector-only="com"`, filled by `renderComDeepDive()`; ids use the `cd-` prefix). The query system was explored and not used (commercial has 5 dimensions, years only to 2019). **Open (commercial):** Canada total; cause of the electricity gap; why 2000 heating fuel shares differ by type; phone-width layout.

**Open:** "why energy changed" bridge chart not built; other sectors (industrial, transport, agriculture);
confirm Canadian ENERGY STAR thresholds; investigate the 1.37 thermal-need ratio.

**Review fixes (2026-12-08):** charts draw at real pixel width (no stretched text; hover maps to the right year); thermal-need, system-share, emissions and end-use panels are 2×2; every chart has CSV and PNG export; colours: fossil = orange/red/brown, electricity/heat pump = blue/green, wood = dark green. Older sections: "Where the energy goes" is two separate donuts; region small multiples show energy (or GHG) per household; ranked bars show total and per household side by side (Canada as a grey reference on per-household only). Older trend/equipment charts now also draw at real pixel width and redraw on resize (2026-12-08). Building types carry small home icons (own shapes, inline sprite) in legends and Ontario panel titles.
