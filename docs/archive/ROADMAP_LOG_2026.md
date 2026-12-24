# Roadmap log, to 2026-12-24

> Archived 2026-12-24. This is the full tracker as it stood, with the dated decisions. It is no longer updated.
> The live tracker is [ROADMAP.md](../../ROADMAP.md). Status words such as "not yet published" were true when written.

The single source of truth for what's shipped, what's in flight, and what's next.
Updated **2026-12-23** (night): **Audit batch 5: page text (findings 26, 27, 29, 30 and 31 published).** Change-history notes removed from the pages, long methodology text and captions shortened (Retrofit Explorer about 12,300 to 7,600 words), Heat Pump has a plain "How it works" section beside the technical one, and Construction links to Construction Length for the build-time method. Project Atlas facts corrected. **Decision:** pages describe only the current process, because the history is in git and in this file. **Open:** 28 ("Provisional" note on Heat Pump), 39 (year labels overlap on phones on Construction), whether to retire Project Atlas, and batch 6 (repo docs).
Updated **2026-12-23** (evening): **Audit batch 4: visuals (findings 20 to 25 published).** Phone layouts no longer scroll sideways, chart labels fit, wind is green on the Grid page, Heat Pump uses "switch-over" for the furnace and "cut-off" for the pump's limit, and five pages have their own tab icon and share image. Construction data refreshed the same day. **Open:** artwork for three home page tiles; local `construction_json` and `permits_json` are older than the live copies, so refresh them before a full `deploy.sh`.
Updated **2026-12-23** (later): **Audit batch 3: sources (findings 15, 16 and 19 published).** New `sources.html` lists 56 main sources with link, period, reuse terms and pages; every tool page's footer links to it. Dead links replaced and named sources linked. ENERGY STAR data confirmed U.S. public domain. **Open:** 17 (shared price table, needs finding 37), 18 (NEEP and AHRI reuse rights), and whether to delete `heatpumpAC.html`.
Updated **2026-12-23**: **Site and repo audit, batches 1 and 2 of 6 fixed and published.** 38 findings in [docs/AUDIT_2026-12-22.md](../AUDIT_2026-12-22.md). Batch 1: price and construction refreshes, deploy list, missing case-study data. Batch 2: 45,894 Ontario new-home template files (exactly 338 m², `ESTARcchtPres`) left out of size, energy, emissions and insulation figures; Retrofit Insights text now filled from the JSON; 1.54M total everywhere; heat pump default basis, grid wording and home page cards corrected. **Decision:** only the 338 m² files are excluded, because the other 2,550 on that path have real floor areas. **Open:** finding 37 (gas and Alberta electricity prices held at 2024), finding 38 (Ontario new-home emissions look too low), batches 3 to 6.
Updated **2026-12-17** (latest): **District Energy: "What does a whole system cost?" section (built locally, not yet published).** Four Canadian feasibility studies, all modelled, none a price anyone paid: Port Alberni 2012 (capital $10.0M, $805,800 a year, heat priced 20% below current cost), Mississauga 2023 (capital $381.8M, $24.1M a year, rates set against a low-carbon standalone, not gas), Whitehorse 2010 (10% premium over oil, IRR 7.3% vs 6.25%), Squamish 2010 (all options above BAU before grants). Capital and yearly splits are our sums of published line items. **Finding:** no study shows district energy cheaper than a gas or oil boiler without an assumption or subsidy doing the work. Not read: Courtenay 2013 (404; a news report quotes a $140/MWh break-even, unverified). Whitehorse came from a copy the user downloaded (site returned 403). Details in `docs/DISTRICT_ENERGY.md`.

Updated **2026-12-17** (earlier): **District Energy funding table: "Who can apply" column (built locally, not yet published).** Added to all three tables (open, paused, ended) from each funder's own page, read 2026-12-17, plus a developer-reading note. **Findings:** GMF is municipal governments, with private firms only as municipal partners; CIB takes public and private-sector sponsors; the CT ITC is for taxable Canadian corporations and REITs; Québec ÉcoPerformance is open to businesses, organizations, institutions and municipalities; BC's fund (closed) included for-profits. No page names real estate developers as a category. **Not read:** SREPs (NRCan returns an empty response to scripted requests, not bypassed), ICIP (TLS error), LCEF Challenge guide (404): shown as blank, not guessed. Also not read: the GMF application guide, the BC program guide and the Québec normative framework. **Decision (Simon):** add the column. See `docs/DISTRICT_ENERGY_FUNDING.md`.

Updated **2026-12-17** (earlier): **District Energy page: "Planning and tools: what the sector is asking for" (built locally, not yet published).** In the Policy section, before "What the evidence says". Paraphrased positions with page references from the BDA/Dunsky white paper (2025), FCM GMF guidebook (2025), Boltzmann Institute study tour (2024) and Two Pathways summary (2025), IEA DHC thermal networks report (2026-01), Quest TENs Project Accelerator (2026-06) and the BDA TENs Support Toolkit (released 2026-04-14: policy toolkit, bylaw language, market development toolkit, Opportunity Scorecard). **Decision (Simon):** add the card; one short direct quote only (BDA p. 23), the rest paraphrased. **Finding:** no Canadian jurisdiction mandates heat planning and no national heat-demand or waste-heat map was found. **Limits:** these are the organizations' own positions; the toolkit documents, full Two Pathways report and Quest's 2018 US guide were not read; Boltzmann (bi-ib.ca) is the Boltzmann Institute, a not-for-profit research body, not a building-industry association. Correction: the BDA toolkit was already released, not "coming soon" as the white paper says. See `docs/DISTRICT_ENERGY.md`.

Updated **2026-12-16** (later): **District Energy page: "How newer systems differ from older ones" (built locally, not yet published).** Three line charts by build era (before 1970, 1970-89, 1990s, 2000s, 2010-22): customer types, energy sources, services (cooling, steam, hot water, cogeneration). `by_era` added to `aggregates.json`. Also: the year chart now stops at 2022 and says the inventory has nothing later (CEEDC file last updated 2024-01-24). **Decision (Simon):** build it. **Findings:** biomass 3 of 35 systems before 1970 to 32 of 68 in 2010-22; geoexchange 0 to 12; cooling shows no trend (27% to 50%); customers shift from military/institutional toward community, commercial and multi-residential. **Limits:** a snapshot of today's records grouped by build year, not a history (fuels and customers as reported now; closed systems absent); **15 of the 19 systems in 1970-89 are dated exactly 1970**, so that era is drawn hollow and flagged; shares use the systems that report that field type, eras with fewer than 5 reporters are blank. See `docs/DISTRICT_ENERGY.md`.

Updated **2026-12-16** (earlier): **District Energy page: "What the inventory can tell us" (5 new CEEDC charts, built locally, not yet published).** After "Renewables arrive": systems commissioned per year (1990-2023, earlier lumped), customer types (11 types, n=168), energy delivered by service (GWh; n = 31 steam, 57 hot water, 30 cooling), fuel and energy consumed (TJ; only 58 of 238 systems report any, gas 83%), and a network-size table (pipe km, buildings, floor area, totals and medians with n per cell). `Python/district_energy_etl.py` adds `built_by_year`, `fuel_quantity`, `network` to `aggregates.json`. **Decision (Simon):** all five. **Limits:** 15 systems are dated exactly 1970 (likely placeholder, flagged on the page); totals sum reporters only, so they are floors; the workbook has **no end-use split** (space heat vs hot water vs process), so "service" is the finest cut; fuel quantities are fuel input in GJ with no stated heating-value basis. See `docs/DISTRICT_ENERGY.md`.

Updated **2026-12-15** (earlier): **District Energy page: "Funding available in Canada" (section 05, built locally, not yet published).** A hand-compiled table of funding *programs* (not projects) in three groups: **open** (GMF Community Energy Systems, CIB Clean Energy, CT ITC, Québec ÉcoPerformance heat recovery), **paused** (SREPs, Low Carbon Economy Fund) and **ended** (BC CleanBC Communities Fund, federal ICIP green stream, ERA Reshaping Energy Systems, Québec's stand-alone heat-recovery program). Source file `docs/DISTRICT_ENERGY_FUNDING.md`; the page's methodology is now section 06. **Read on the program page (2026-12-15):** GMF (grant + loan up to 80%, max $10M, year-round), SREPs (no new applications, ends 2037-03-31, Budget 2026 proposes $2.4B), LCEF (closed), CT ITC (30% to 2033-12-31, 15% in 2034), CIB (no published minimum, no window), BC CCF (final intake 2022-05), Québec (75%, $150k study / $40M infrastructure caps). **Search only, flagged on the page:** award amounts, LCEF intake dates (2022-03-25, 2024-02-08), ERA dates (2023-06-15, 2024-03-28), the SREPs utility-stream open date (2024-10-10), the ICIP close year. **Decisions (Simon):** show ended and paused programs; place the section before the methodology. **Open:** (1) whether CT ITC covers heat-network pipes and plant: the CRA list does not name them and the statute (s.127.45) was behind a bot check, which we did not bypass; (2) Québec 2027-03-31 study-aid date conflicts with the program page (no deadline shown); (3) no district-energy program found in ON, NS, NB, SK, MB or at city level, from web searches only; (4) the SREPs utility-stream closing date and the ICIP close year; (5) the page's older "section 08" mention is stale; (6) not committed or published. See `docs/DISTRICT_ENERGY_FUNDING.md`.
Updated **2026-12-11** (earlier): **District Energy deck: draft, 15 slides, internal only.** `slides/build_deck_editable.py` -> `district_energy_deck_editable.pptx` (native text and charts; one map picture). Order: why now (gas = two-thirds of building heat, border-crossings map, federal priorities, a priorities-to-district-energy argument slide), what is possible, barriers, program and ask. New slide 3 from `Python/border_gas_crossings.py` (CER throughput by border key point, 2025: Maritimes crossing Baileyville ME / St. Stephen NB is a net import of 61 PJ, up from 0.7 PJ in 2006 while exports fell from 106 PJ to 0.1 PJ). Pipeline lines come from a third-party ArcGIS copy of CER's generalized system with an **unconfirmed licence**: confirm with CER before the deck leaves the team. Placeholders for TochLight, FCM GMF, program and closing (Simon writes those). Design stages and design time were not merged (one is a 62-shape Gantt). See `docs/DISTRICT_ENERGY_DECK.md`. Not checked: slide layout in PowerPoint (no renderer here).
Updated **2026-12-10** (earlier): **Construction Tracker: chart downloads.** Chart cards that have a data table now carry **CSV** and **PNG** buttons (same pattern as CEUD, loads `assets/ceud-charts.js`). CSV holds every point of every series, not just the 24 table months. PNG only where the card has one chart (the pipeline card has two panels, so CSV only). 8 charts covered; HMI, EWRB, CaGBC, programs and municipal charts do not call `dataTable()` yet and have no buttons.
Updated **2026-12-11** (CEUD commercial): **CEUD Explorer: commercial deep-dive for 7 regions.** `Python/ceud_commercial.py` reads the 54 commercial tables per region (Atlantic, Quebec, Ontario, Manitoba, Saskatchewan, Alberta, BC + Territories) into `ceud_json/com_<region>_detail.json`; Canada uses a different 78-table layout and is not built. The Commercial tab of `ceud.html` has six sections: mix and growth, fuels, end uses (with a compare-building-types chart), intensity and weather, emissions (one including/excluding-electricity switch), and a methodology with a live check table. **Decisions (Simon):** (1) published tables only, not the NRCan query system (it holds no extra depth and its commercial data stops at 2019); (2) each end use uses its own floor space, matching NRCan's published intensities; (3) GHG including electricity uses the NIR Annex 7 grid factor, with NRCan's implied factor drawn beside it; (4) Atlantic and BC + Territories grid factor = member provinces weighted by residential electricity use, because commercial electricity is published only region-wide; (5) fuel is shown for the region only, since NRCan's heating, cooling and water-heating fuel split is modelled and identical for every building type; (6) no weather-adjusted figure (heating intensity tracks the degree-day index only loosely, correlation 0.07 to 0.45). **Open:** electricity in Tables 35-54 plus street lighting is 0.7% below Table 1 (1.3 PJ in Ontario 2023; also Quebec, Atlantic, BC + Territories), cause unknown, shown as a known-gap check; Saskatchewan's published space-heating fuel rows fall short of the total by up to 1.0 PJ in 2005-2008 (NRCan's own tables); why 2000 heating fuel shares differ by type is unchecked; Canada total not built; phone-width layout not checked. See `docs/CEUD.md`.
Updated **2026-12-09**: **CEUD Explorer: section navigation.** Sticky two-row bar under the header (4 groups: Big picture, Equipment & intensity, Homes in detail, Emissions & method; section pills for the active group; scroll-spy; Top link), a "What are you looking for?" card row at the top (10 plain-language questions, e.g. "What heats homes?"), and shareable section links (`ceud.html#on-heating`). Sections hidden only by Simple mode stay listed tagged "adv" and switch to Advanced on click; residential-only sections drop out on other sectors. No new data, no external assets. See `docs/CEUD.md`. Not yet checked: phone-width layout.
Updated **2026-12-08**: **Sector tab icons**, **cooling-type icons**, **appliance icons** (fridge, freezer, range, washer, dryer, dishwasher) and **heating-system icons** (heat pump fan, baseboard, furnace, boiler, wood stove) added to the heating-stock legend. **CEUD Explorer: fuel and end-use icons.** Ten new icons (gas flame, oil drop, electricity bolt, wood log with leaf, propane cylinder; radiator = space heating, tap = water heating, plug = appliances, bulb = lighting, snowflake = cooling) drawn in the building-type icon style (inline sprite `fi-*` in `ceud.html`, 18% tint, no external assets) and used in every fuel and end-use legend, including the deep-dive charts (`CeudCharts.iconFor` hook matches series labels). **Colour decisions (Simon):** appliances purple `#533AB7`, lighting green `#2E8B57`, space cooling cyan `#1A9FC4` (so cooling no longer clashes with the electricity/appliances blue), wood brown `#7A5C3A` (was olive `#6B8E23`). Heating-system icons next (see CEUD.md). **CEUD Explorer: "All of Canada" now has the same 38-chart deep-dive, built by adding up the 11 regional files** (`Python/ceud_residential_canada.py` -> `ceud_json/res_ca_detail.json`, 263 KB). Sum rows are added; intensities and per-household rows are recomputed or weighted; efficiencies are the same series in all regions; emissions including electricity are the sum of each region's own result (own grid and gas factor). Checks: 12 of 12 internal reconciliations pass; total and every fuel are within 0.39% of NRCan's separate Canada release in every year. Limits: Canada degree-day indices (weighted by heating/cooling energy) and thermal need are our weighted approximations; the grid line is the implied average, hatched wherever regional factors are interpolated. **CEUD Explorer: residential deep-dive now covers every province and the Territories (built 2026-12-08; Ontario published earlier the same day).** `Python/ceud_residential_on.py` became `Python/ceud_residential.py --region/--all` with per-province grid factors from NIR Annex 7 (`Python/ceud_grid_annex7.py`) and per-province gas factors; all 11 regions reconcile 10 of 10. Earlier note on the Ontario build: Shown for Residential + Ontario: 38 charts in five parts (stock & size, heating, cooling & hot water, appliances, emissions & end-use) with plain and advanced notes plus a page methodology. New `Python/ceud_residential_on.py` reads all 41 Ontario tables into `ceud_json/res_on_detail.json` (253 KB; 10 of 10 reconciliations pass), and `assets/ceud-charts.js` is a small dependency-free SVG chart engine. **Decisions (Simon):** (1) Ontario first, other provinces and sectors after, to prove the pipeline and charts once; (2) **GHG including electricity** recomputed because NRCan's tables exclude it: ECCC fuel factors (gas 1,921 g/m3), wood = 0 as biomass, Ontario grid from NIR Annex 7 Table A7-7 with missing years interpolated and hatched on the page; (3) 16.0 SEER line labelled US ENERGY STAR (Canadian threshold unconfirmed); (4) weather-adjusted heating kept as our own calculation. **Findings flagged on the page:** 2016+ vintages look assumed (identical average sizes); heat pumps are 1.6% of heating energy in 2023 despite a jump in stock after 2019; gas dryers fell while gas ranges doubled; "Other appliances" cancels most of the major appliances' efficiency gains (total appliance energy -4%); 68% of the 2005-2023 emissions fall came from cleaner electricity. **Limits:** all values are NRCan model output, not meter data; thermal need runs about 37% above NRCan's own space-heating energy (unexplained); degree-day index base year undocumented; consumption-basis grid factor (generation basis is roughly 8-12% lower); gas CH4/N2O not added. **Open:** publish (add `ceud_json/res_on_detail.json` with `git add -f`, plus `ceud.html` and `assets/ceud-charts.js`, to `gh-pages`); build the "why energy changed" bridge chart; extend to other provinces (map tables by title, per-province grid factors); confirm Canadian ENERGY STAR thresholds. See `docs/CEUD.md`.
Updated **2026-11-27** (earlier): **District Energy page: "What does the pipe cost?" card (built locally, not yet published).** Section 01, after "One pipe, two pipes, or more". Two modelled feasibility-study benchmarks side by side, plus one named Canadian pipe supplier. **Mississauga** (FVB Energy, 2023-03-22, Tables 17 and 19): 10,840 trench metres, $57.6M, **$5,300/trench-m** (phases $1,688 to $7,182), 2022$, Class D (-25%/+50%), 4-pipe heating and cooling trench, includes 15% contingency. **Port Alberni** (Farallon, 2012-07-16, Appendix 3): trenching $250 to $300/m, piping about **$481/m** (derived), 2012$, 3-line system, "comparable projects" basis. **Supplier:** GF Urecon (Calmar, AB) distributing Kingspan LOGSTOR; no other Canadian maker found (not proof of none). **Decisions (Simon):** facts and links only, no table copies; name GF Urecon with its source link. **Limits:** nothing measured, no manufacturer prices (quote-only), no cost by pipe diameter; the two columns are not comparable and the page says so. Mississauga's Appendix C is not in the published PDF; Courtenay (2013) PDF link now 404. Open: ask Mississauga/FVB for the pipe-size breakdown; check Perma-Pipe, Thermacor, Isoplus, Rehau for Canadian plants; publish. See `docs/DISTRICT_ENERGY.md`.
Updated **2026-11-27** (earlier): **District Energy pipelines map: methane floor from incident volumes (built locally, not yet published).** Under the map, a line converts gas-release volumes to CO2e: **1.21 Mt (1.07-1.30) for 2008-2026** from 384 natural-gas incidents with a volume (70.5 million m3); responds to the incident year, type and significant filters. **Decision (Simon): estimate anyway, labelled a floor,** rather than ask the CER first or skip it. **Why it is weak:** the CER dictionary defines the volume only as "approximate volume released in cubic meters" (no standard-conditions statement, so the basis is unknown and the range covers composition only); 231 of 615 gas incidents (38%) have no volume; the largest incident is 23% of the total; incidents exclude routine venting and small leaks. Assumptions (all ours): methane 80/90/97%, 0.68 kg/m3, GWP 28 (IPCC AR5). Propane/NGL/HVP excluded. Also found: the CER dictionary describes ~100 fields but the CSV has 16, and its "Significant" definition is cut off mid-sentence in the source file. Open: not cross-checked against ECCC's inventory; asking the CER for the volume basis would still sharpen this. See `docs/DISTRICT_ENERGY.md`.
Updated **2026-11-26** (later): **District Energy page: pipelines points map (built locally, not yet published).** `Python/pipeline_etl.py` -> `districtenergy_json/pipelines.json` (542 KB) from two CER open datasets: 2,039 incidents 2008-2026 (362 flagged significant; release volume numeric for 594, 252 "Not Provided", 1,193 "Not Applicable", kept null) and throughput/capacity key points for 19 pipelines (gas daily, oil monthly, per-year means with n). Map: diamonds = flow points (size = chosen year's average flow), circles = incidents; filters for incident year, type and significant-only, plus flow year; Advanced adds a key-point table and a list of 35 reporting points with no coordinates (listed, not placed). **Decisions:** (1) points only: the CER publishes no open route geometry, and the interactive map's line layer is a WMS on a third-party host with no stated licence, so it is not used; Simon chose to build points now and possibly ask the CER about lines. (2) Placed on the District Energy page after the fuel section. (3) Directions at one key point are never summed (opposite flows); same-direction sub-flows are. **Limits:** federally regulated systems only; key points are measurement locations, not the line; gas and oil m3 are not energy-comparable; a few points average slightly above 100% of reported capacity (unexplained, shown as reported). One source fix: Suffield longitudes were positive, sign flipped and logged in `meta.coordinate_fixes`. Not used: apportionment, archived Trans Mountain. Open: ask the CER for route lines or permission; verify the live page after publish. See `docs/DISTRICT_ENERGY.md`.
Updated **2026-11-26** (final): **District Energy fuel section made Canada-wide (built locally, not yet republished).** One row per fuel (gas, electricity, light and heavy fuel oil, propane): top bar made in Canada + imported, bottom bar exported + left in Canada (derived), total (PJ, shared scale) or share (%) toggle, year selector. **Decision:** drop the province split for now. Simon spotted that Nova Scotia showed no gas imports although its only pipeline runs via New Brunswick; the data confirms it: net transfers sum to zero across provinces and NS shows a transfer from NB (25.3 PJ in 2025) instead of imports, so StatCan appears to count trade at the border crossing (inference, not a stated rule). `fuel_trade.json` keeps the provinces for a future caveated view. See `docs/DISTRICT_ENERGY.md`.
Updated **2026-11-26** (latest): **District Energy fuel table redrawn as stacked bars (built locally, not yet republished).** Per province: top bar = where the fuel comes from (made here, brought in from abroad, from other provinces), bottom bar = where it goes (sent abroad, to other provinces, left in the province, derived); toggle for total (PJ, one shared scale) or share (%). Replaces the per-column bar table, whose bars read as percentages and could not be compared across provinces. "Left in the province" is supply minus what leaves, not consumption. Blank cells draw as "Not published" tags, never zero. No bar exceeds 100% across 182 fuel x year x view combinations; mobile layout checked at 375 px. See `docs/DISTRICT_ENERGY.md`.
Updated **2026-11-26** (later): **District Energy page: "Where Canada's fuels come from" (published 2026-11-26 as a table, since replaced by stacked bars).** `Python/fuel_trade_etl.py` -> `districtenergy_json/fuel_trade.json`: production, imports, exports and interprovincial transfers in PJ for natural gas, electricity, light and heavy fuel oil and propane, all 13 provinces and territories, from StatCan 25-10-0029, 0021 and 0081 (full-table CSVs). **Decisions:** (1) placed on the District Energy page, not the Grid page, because fuel availability bears on district system fuel choice; (2) all provinces in one table with fuel and year selectors; (3) no biomass row, since StatCan has no wood series ("Renewable fuels" is biofuels); (4) propane converted at an assumed 25.60 MJ/L, labelled. **Limits:** suppressed cells stay blank, so provincial rows for fuel oil and propane sum to well under Canada; not checked against CER or ECCC. **Lesson:** a WDS coordinate pull gave values on the wrong fuel rows; the CSV zip was right. See `docs/DISTRICT_ENERGY.md`.
Updated **2026-11-26**: **Grid page: biomass-heat capacity section (built locally, not published).** `Python/bioheat_etl.py` parses NRCan/CanmetENERGY's Commercial and Institutional Bioheat Database 2023 (643 rows, 0 dropped) into `grid_json/bioheat.json`; `grid.html` shows capacity by province, fuel, fuel source and install period (475 MWth; QC 190, BC 68, ON 49). It is installed capacity only: no wood volumes, production or trade, and no residential wood heat. **Decisions:** (1) treated as public NRCan data on Simon's call (NRCan links it; Torchlight states no licence; NRCan's report PDF returned HTTP 202/empty so its terms were never read); (2) no biomass import/export shown, since Simon says StatCan has no biomass series (not independently confirmed). Fuel production/import/export was moved to the District Energy page (entry above). See `docs/GRID.md`.
Updated **2026-11-25** (later): **District Energy funding table: stage, fuel and size splits (built locally, not yet published).** GMF district energy split into 48 studies/plans ($8.2M total project value) and 15 built or piloted ($155.6M); fuel = GMF's own sub-sector label; size = project-value bands; capacity (MW) hand-entered for the only 3 projects that state one (`districtenergy/curated/gmf_capacity.json`). **Decision:** no fuel or size mined from description text (keyword fuel matches were noisy; physical size appears in 26 of 63 in mixed units). See `docs/DISTRICT_ENERGY.md`.
Updated **2026-11-25**: **District Energy page: GMF + CIB funding table (built locally, not published).** `Python/district_funders_etl.py` -> `districtenergy_json/funded_projects.json` (GMF 1,165 projects via search-page walk + detail pages, 0 failed; CIB 131 projects via public GraphQL, 9 commitments not parsed to a number). Page shows 63 GMF district-energy projects (48 are studies or plans; $15.6M grants + $53.2M loans as reported) and 3 CIB (Markham, Enwave, Lulu Island; $910M commitments). **Decisions:** (1) pull everything and let the page filter (scope toggle: district energy only / all); (2) **facts + links only**, because CIB terms bar republishing without written consent and GMF terms returned 403 (unconfirmed). Judgment call, not legal clearance. CIB "district energy" tag is by project name only. Open: publish via deploy.sh (copy data to gh-pages), consider asking CIB/FCM for written consent. See `docs/DISTRICT_ENERGY.md`.
Updated **2026-11-24**: **Cost of Peak page built (local, not published).** `costofpeak.html` + `Python/costofpeak_etl.py` price one new kW of winter peak in Ontario: IESO 2026 APO and NREL ATB 2024 plant costs, FortisBC Kelowna Table 4-4 for wires and land (per-kW is our arithmetic), IESO's own capacity and system costs, lifecycle GHG, and a load-factor view (Ontario 0.67 measured; heating-only 35% is an assumption). IESO terms: limited licence with copyright notice, no open licence found. See `docs/COSTOFPEAK.md`. Open: publish via deploy.sh, own icon/OG card.
Updated **2026-11-19** (later): **Province bill numbers regenerated; map basemap swapped from CARTO to Esri.** `precompute_province_stats.py` + `aggregate_canada.py` re-run, so province mode now matches FSA mode (ON $2,504 → $2,323, median saving $213; only `cost_*` fields changed, checked against the old files). CARTO `light_all` tiles began stamping "API KEY REQUIRED" on every tile, so `retrofits.js`, `newhomes.html` and `permits.html` now use Esri World Light Gray (no key, max zoom 16, Esri attribution). Esri's terms for a public non-commercial site were not independently reviewed. Province-mode savings moved a lot for oil-heavy provinces (NS $22 → $1,674, NU $54 → $1,984; oil priced at the national 230.4 c/L).
Updated **2026-11-19**: **Retrofits "Energy bill" card fixed: oil, propane and wood were priced at $0.** `utility_rates_reference.json/.csv` had empty oil/propane/wood columns for every province, so `homeCost()` silently priced those fuels at $0 (K1S showed $2,839 → $2,839 with a −$196 saving; oil homes looked cheap). Refilled with NRCan's national "Canada" figures (oil 230.4 c/L, propane 129.1 c/L, week ending 2026-11-17) plus the flat wood estimate via new `Python/apply_canada_fuel_rates.py`; `homeCost()` now drops a home that burns an unpriced fuel and the card says how many (mirrored in `precompute_province_stats.py`). K1S now $3,067 → $2,834, median per-home saving $317. **Open:** `province_json` must be regenerated for province mode; NL/NT/NU/PE/YT have no gas price. See `docs/RETROFIT_COSTS.md` changelog.
Updated **2026-11-13**: **HVAC span by building size on `buildtime.html`.** New section charts the median HVAC permit span by year and by homes per building (3-5 to 100+), Calgary 2019-2024 (139 d for 3-5 homes up to 358 d for 100+; flat over time at about 135-158 d) with Winnipeg's thin mechanical data shown for reference. Computed in the page, no pipeline change; small buildings file about one HVAC permit per home, large ones one permit, so the table shows permits per building. See `docs/CONSTRUCTION.md`.
Updated **2026-11-12**: **Winnipeg added to the construction length page.** `Python/winnipeg_project_timelines.py` joins Winnipeg trade permits (`urbd-qygv`) to new-construction building permits by address; `buildtime.html` has a Calgary/Winnipeg selector. **Findings (2011-2018):** single-detached 484-day permit, electrical span 254 days (68%); multi-residential 531 days, mechanical 332 days (68%). **Decisions:** default 2011-2018 because the open data has final dates for only 82% (2019), 40% (2020) and ~1% (2021+) of trade permits; row housing shown as coverage only (several building permits share one address); new-build work types only (later work at an address inflated spans); no inspections, gas or house HVAC permits exist in Winnipeg's data. Edmonton, Vancouver, Ottawa, Halifax, Mississauga still unchecked. See `docs/CONSTRUCTION.md`.
Updated **2026-11-12**: **Calgary project timelines extended to every year (2018 to 2026).** `Python/calgary_project_timelines.py` now runs for all years the data allows (71,332 new completed buildings; trade datasets start 2017-10 to 2018-08) and writes per-year and 2019-2024 (default, complete years) summaries; the file ships only the 3,936 buildings with all four trades closed (2.4 MB; the full output was 20 MB). `buildtime.html` gained a year selector and a by-year table. **Findings:** MURBs 2019-2024: median build 372 days, HVAC span 148 days = 45% (41.9% excluding 395 re-issued-permit buildings); the HVAC share ranges 36% to 54% by year with no steady trend. **Decisions:** 2018 and 2025-2026 flagged, not hidden (trade coverage incomplete in 2018; 2025-2026 right-censored, only finished buildings counted). **Other cities:** Winnipeg publishes a Trade Permits dataset (`urbd-qygv`, 378,656 rows) but it is untested against its building permits; Toronto's trade permits close with the building permit; Edmonton, Vancouver, Ottawa, Halifax and Mississauga were not checked. See `docs/CONSTRUCTION.md`.
Updated **2026-11-12**: **Construction length page + Calgary project timelines (built locally, not published).** New `buildtime.html` shows only build length: CMHC's monthly series since 1990 and the six-city permit clocks (reused from the Construction Tracker; no size chart), plus a new section that puts the Calgary building permit, its inspections and the separate HVAC / plumbing / electrical / gas permits on one clock (2022 new construction). `Python/calgary_project_timelines.py` → `construction_json/calgary_project_timelines.json` (2.7 MB). **Findings:** 3+ unit buildings (MURBs): median 428 days permit to close, HVAC span 145 days = 36% of that (34.6% excluding 56 re-issued-permit buildings); 401 of 495 MURBs have all four trades, but only 75 of 8,133 single houses, whose trade permits are mostly absent from the open data (cause unknown, untested). **Decisions:** Calgary only (Toronto's trade permits close with the building permit, so no independent length); trades joined to buildings by address incl. `locationaddresses` (new-construction HVAC match 16% to 67%); a missing trade is a gap, never zero days; cells under 10 buildings suppressed. Next: other years, hand-check the address join, a landing-page tile, publish. See `docs/CONSTRUCTION.md`.
Updated **2026-11-10**: **New Heat Pumps: rebate pool by FSA (built 2026-11-10, not yet published).** New section on `newheatpumps.html`: owner households per FSA (all owners can get the $2,000 base rebate; no income test, any fuel, primary residence not required, per ECCC page read 2026-11-10) and an **upper-bound** estimate for the higher tier (up to $10,000; after-tax household income at or below a province x household-size threshold). 9,955,555 owner households in 1,626 FSAs; higher-tier upper bound 4,772,496 (47.9% of owners). **Decisions:** (1) Census 2021 not CRA data, because only the Census has tenure; (2) option 1 + FSA brackets: no table has owner x after-tax income x size, so the owner/renter gap is not corrected and the figure is labelled a ceiling. **Finding:** the program thresholds equal the census 2020 median after-tax household income x 1.1985 in all 65 cells, so they are deflated by that factor before comparing with 2020 incomes (without it the share reads ~64%, not ~50%). Because the thresholds are medians, the flat province share is ~50% everywhere, so per-FSA variation comes from each FSA's own income brackets against one province cut. 20 FSAs dropped (suppressed tenure or income), listed on the page. Pipeline `HeatPump/pipeline/build_rebate_pool.py` -> `newheatpumps_json/rebate_pool.json`. Next: CRA/T1FF check of income shape; restrict to homes with a replaceable heating system (layer 2); scenario take-up (layer 3).
Updated **2026-11-10**: **New Heat Pumps page built and published (2026-11-10).** `newheatpumps.html` shows the federal National Heat Pump Rebate eligible list (NRCan SPL CSV, 178,954 AHRI numbers) joined to ENERGY STAR ratings by AHRI number: 95.5% of Active air-source entries match (92,815 of 97,151), 18.2% of Archived. Charts: capacity at 47 °F, COP at 5 °F, HSPF2, compressor type vs all ENERGY STAR sold in Canada; system types; brands by distinct outdoor models. **Decision:** ratings come from ENERGY STAR (open data), not AHRI (terms + Cloudflare block). Counts are per AHRI number, not units sold. Pipeline `HeatPump/pipeline/build_nhpr_eligible.py` writes gitignored `newheatpumps_json/` (added to `deploy.sh`). Checked in the browser pane: no console errors, all six charts painted (canvas pixels), scope toggle, dark theme, no horizontal overflow at 375 px. Not done: ENERGY STAR terms read, landing tile/art, atlas section. Doc: `docs/NEWHEATPUMPS.md`.
Updated **2026-11-10**: **New Heat Pumps: finer buckets + cold-weather scatter (published 2026-11-10).** Histograms now use 3,000 BTU/h capacity buckets, 0.1 COP buckets and 0.5 HSPF2 buckets (0.25 left alternating empty bars: ratings are reported at whole/half numbers) and run full width. New scatter of COP at 5 °F vs capacity maintenance (5 °F ÷ 47 °F capacity), coloured by compressor type, sized by number of AHRI numbers sharing the ratings (3,405 distinct dots for Active units). Same screen as the heat pump tool: capacity maintenance above 1.30 excluded and counted (83 Active), 623 missing a capacity; none above COP 3.0. No tiers drawn: COP piles up at the 1.80 floor (8,050 of 92,815 Active units report exactly 1.80). New `newheatpumps_json/scatter.json` (96 KB). Checked in the browser pane: no console errors, all seven charts painted. 
Updated **2026-11-10**: **`ahri-refresh.yml` retired.** AHRI's Directory now serves its API at `www.ahridirectory.org/api/SearchConfiguration/*` behind a Cloudflare bot check (direct calls return 403) and the old `beta-ahrisearch` host no longer resolves, so no script here can fetch AHRI data. The weekly run had also been failing silently since 2026-08-17: an empty `AHRI_REFRESH_MAX_REQUESTS` on scheduled runs raised `ValueError`, and `| tee` hid it, so runs showed green with "No AHRI data changes". **Decision:** retire it (moved to `Python/ahri_archive/`) rather than patch a job that cannot run; `lookup/ahri_numbers.json` (15,149 certs) is now frozen as of the last good run. Also: AHRI's terms bar using public-site data in software/databases and bulk data is a paid licence, so no bulk pull was attempted. Open: licence enquiry or list-only analysis of the NRCan NHPR eligible list (`HeatPump/data/raw/nrcan/nhpr_eligible_products_2026-11-10.csv`, gitignored; 178,954 AHRI numbers, 4,769 match our certs). Not yet committed or pushed, so the scheduled run keeps firing until the removal is pushed.
Updated **2026-11-09**: **Ottawa Geothermal Map: well data quality + page redesign (built locally, not published).** New per-well band `well_quality` (good/medium/bad = how complete the driller's own log is for estimating conductivity; GSC fallback not credited): 34,351 / 7,652 / 8,899 of 50,902 mapped wells; rule in `Geothermal/README.md` §3.1b. **Decision:** the band is informational for now, the conductivity surface still uses fallback wells; colour = data quality, open-loop screen moves to the popup. Page: header ribbon with link back to the index and two KPIs (67% of wells good; 41% of Hydro Ottawa feeder-served area has 0-1 MVA, 15% of the whole city), legend sections only for active layers, pan/zoom limited to the Ottawa bounding box, Leaflet vendored to `assets/vendor/leaflet/` (no CDN). Checked by script in a browser (no console errors, layout bounds), not by screenshot. `GridCapacity/ottawa_capacity.geojson` regenerated with `Hydro.py` (3,881 polygons; includes 458 Ottawa River Power polygons, filter not yet tightened). Log: `GEOTHERMAL_STATUS.md`.
Updated **2026-11-09**: **Published-site size, step 3.** `newhomes_fsa` 139 to 39 MiB (ships the 26 of 102 columns the page reads; rest kept in `FSA_COLS_ALL`; magnitude rounding). `HeatPump`: three provincial `grid_ef_*` files (24.9 MiB, fetched by no page) no longer published (`deploy.sh` excludes them); `house_profiles_*` 56.8 to 48.9 MiB (magnitude rounding, integral floats as ints). Total about 133 MiB saved; projected site about 886 MiB, clear of the 1 GB limit. Not done: null mask on `house_profiles` (about 3 MiB, needs reader changes). Pages not opened in a browser after publish.
Updated **2026-11-09**: **Published-site size, step 2.** `gh-pages` was 1,355 MiB (limit 1 GB). `fsa_json` 812 to 627 MiB: 19 columns no page reads dropped (`Post_HPCertCOP5/ColdClimate/Brand/Model` and 15 `Plan_*`; still produced upstream) and floats rounded by magnitude (>=100 whole, 10-100 one decimal, <10 two; `EnergySavingPct` untouched; max change 0.5 unit). `retrofit_costs_json` 236 to 93 MiB: six unread columns dropped (`acs`, `bsd`, `wc`, `wcs`, `sav`, `pbFuel`) and rows stored sparsely (65% of its bytes were `null,`). Projected site about 1,019 MiB, roughly at the limit (5 MiB under 1 GiB, about 65 MiB over 1,000 MB; GitHub's unit not confirmed). All checks lossless apart from the rounding; page not run in a browser. Not yet analysed: `newhomes_fsa` (143 MiB), `HeatPump` (97 MiB). Why not merge the cost tree into `fsa_json`: saves only the `id` column (~12 MiB) and makes every cost fix a full rebuild.
Updated **2026-11-09**: **Git history rewrite: repo size.** `.git` was ~3.05 GiB (2.51 GiB loose + 537 MiB pack); `git gc --aggressive` took it to 1.09 GiB, then `git filter-repo` stripped `fsa_json/`, `retrofit_costs_json/` and `newhomes_fsa/` from all history on `main` and `ahri-export-share`, leaving 92 MB for those two branches (tip tree of `main` unchanged; commit counts 303 and 263 unchanged, and all 100 `Python/` commits kept). Local `.git` is 590 MB because `origin/gh-pages` holds the published data. **Decision (2026-11-09):** generated data history is not kept on `main`; the pipeline scripts are the record and the latest data lives only on `gh-pages` (single commit). Why: the trees were gitignored on `main` already, and each refresh added ~198 MB of near-duplicate history. Kept: `ahri_export/` on `ahri-export-share`; `HeatPump/data/processed/` and `lookup/` (about 25 MB, left alone). Author email on all commits changed from the Gmail address to `hello@madeclear.ca` (GitHub's email-privacy rule rejected the push otherwise). Every `main` and `ahri-export-share` commit hash changed (no doc cited one); other clones must re-clone. Backup: mirror at `C:\Energy_backup\energy-mirror.git`, delete when comfortable. GitHub may hold the old objects server-side for a while, so the remote size may not drop right away (not yet checked).
Updated **2026-11-09**: **Energy Quiz listed on the landing page**: 12th tile ("Ten quick questions on how Canada uses energy and builds homes…", NRCan CEUD · CMHC, Play →) with new art `assets/icons/quiz.png` + `web/quiz.webp` (question card with a ticked answer and a 2-1-3 podium, drawn with Pillow in the Cold Call tile style; approved by Simon). This clears the "landing tile + icon" item in docs/QUIZ.md. Cold Call line 6 cost list now starts in two columns. Published 2026-11-09.
Updated **2026-11-09**: Cold Call calculator handles brackets (`126*(21+25)`), with ( ) keys; Line 5 placed parts can be dragged to another socket or back to the parts list. Published 2026-11-09 (Energy Suite and escapepack.ca).
Updated **2026-11-09**: Cold Call line 3 gets a handwritten note, **Peak heat loss — UA × ΔT**, under the heat-loss report. Published 2026-11-09 (Energy Suite and escapepack.ca).
Updated **2026-11-07**: **Energy Quiz** built locally (`quiz.html`, `Python/build_quiz.py` →
`quiz_json/`), not yet published. Ten-question rounds, six question styles adapted from the
SimpleViz Atlas Play geography quiz, two topics (CEUD and Construction) on one shared
question schema. Difficulty is a gap heuristic, not player data. **Decisions:** vanilla JS
(no React/npm, per repo rules); Construction as the second topic, not Retrofits. See
[docs/QUIZ.md](../QUIZ.md).
Updated **2026-11-06**: **Published-site size, step 1 of 3.** `gh-pages` was 1.76 GB, over
GitHub Pages' 1 GB limit, and each deploy repackages all of it (one timed out on 2026-11-06).
`fsa_json` is now dictionary-encoded (1,112 → 811 MB, lossless, `Python/fsa_json_codec.py`)
and per-home retrofit costs are whole dollars (379 → 240 MB). Site ≈ 1.32 GB, still over.
Saved 441 MB (1,795 → 1,354 MB published; Pages upload 410 → 338 MB).
**Decision (2026-11-06): stay as-is. Step 3 not pursued** (moving `fsa_json` +
`retrofit_costs_json` to a separate host, Cloudflare Pages or two extra GitHub repos). Why:
it would break the same-origin, no-external-dependency rule and add a second host and deploy
for every data refresh. Accepted: the site stays above GitHub's documented 1 GB limit, so
deploys can still time out. Step 2 (drop unread columns, needs a runtime audit; ≤ ~250 MB,
would not reach 1 GB alone) is not started. See docs/RETROFITS.md and
docs/RETROFIT_COSTS.md changelogs 2026-11-06.
Updated **2026-11-06**: Cold Call opens new service calls with an emergency dispatch briefing. The timer starts when the player begins the call. Published 2026-11-06.
Updated **2026-11-06**: Construction Tracker's "How long it takes to build" gets **CMHC vs
city permit records**: when a CMA with permit completion dates is picked (Calgary, Edmonton,
Winnipeg, Halifax, Toronto + Mississauga), new-home build time from the city's own permits is
shown beside CMHC's, plus a house-floor-area / apartment-building-size chart (CMHC has no size
data). `Python/city_build_time_etl.py` → `construction_json/city_build.json`, monthly in the
workflow as a non-blocking step. **Decisions:** new residential only, by completion year,
unit-weighted (CMHC's basis), with the existing all-permit, by-issue-year panels left as they
are and linked. Median by default, average on a toggle. Status filter, because 3 cities date
cancelled/dormant files. "Clean-up years" hidden: more than a third of closures 5+ years
after issue, because Toronto has been bulk-closing old files since 2024. First year shown
waits for the 95th-percentile build time. **Finding:** Calgary and Edmonton permit clocks
track CMHC within a month for single-detached homes. Winnipeg, Halifax and Mississauga run
3–11 months longer (final inspection long after move-in). See `docs/CONSTRUCTION.md`.
Updated **2026-11-05**: construction-time ETL added to `construction-refresh.yml` as a
non-blocking, 150-min-capped monthly step, with staged writes so a CMHC outage can't publish
half-updated data. **Found while doing it:** the monthly construction refresh **failed on
2026-09-20 and 2026-10-20** at the municipal permits step (Calgary open-data portal read
timeout, 180 s), so `construction_json/` and `permits_json/` have not auto-refreshed since
2026-08-20. Not yet fixed.
Updated **2026-11-05**: Construction Tracker gets **"How long it takes to build"**, its first
CMHC-HMIP series (not on StatCan). Average construction time in months, monthly since
1990-01, by dwelling type or intended market, for Canada, 10 provinces and 42 CMAs, with a
geography dropdown, a breakdown dropdown and a Monthly / 12-mo (completion-weighted) toggle.
`Python/construction_time_etl.py` → `construction_json/ctime/`. **Decisions:** CMA-only
coverage throughout (PEI has none, so it shows a gap); points with < 20 completions dropped;
not yet in the monthly workflow (a full pull is ~80 min against a slow server); CMHC's 0.0
months ("not recorded": all of 1992–93, plus scattered CMA months, 8,660 cells) treated as
gaps, with CMHC's province/"All" values shown as published even though they average those
zeros in. Toronto completions match StatCan 34-10-0154 in all 438 overlapping months. See
`docs/CONSTRUCTION.md`.
Updated **2026-11-05**: **CMHC HMIP table catalogue** (research, no tool). CMHC has no
public housing-statistics API. The `lt-ext-api` "CMHC Connect" portal is login-gated and
probably partner-only. `Python/hmip_catalogue.py` reads HMIP's own menus (HTML only) and lists
60 measures / 79 tables / 489 table × geography combos, against StatCan's 36 active CMHC tables.
HMIP-only data includes rental vacancy/rent/units by year of construction down to census tract,
starts/completions by tract, the condo/secondary rental market and seniors' housing. Output in
gitignored `cmhc_json/`. **Decision:** one sample place per geography level, not every place
(Bracebridge shows small centres get 37 of 59 measures). Nothing built on it yet; see
`docs/HMIP_CATALOGUE.md` and Project ideas #6.
Updated **2026-11-05**: **The Cold Call** gets a landing-page tile with new art
(`assets/icons/cold-call.png`, `assets/icons/web/cold-call.webp`); still a playtest. See `docs/COLDCALL.md`.
Updated **2026-11-05**: Retrofit Insights — the map moved to the top (section 01; old
01–03 renumbered 02–04) and gained a **"Major repairs needed"** pill (2021 Census
dwelling condition, every FSA with ≥ 1,000 households, retrofits or not). Section 09
gains a major-repair quintile chart: participation falls 14.6% → 10.9% from fewest
to most repairs needed, with a stated rurality confound (rural FSAs 1% of Q1 vs 33% of
Q5). Prompted by CMHC's "Build more. Lose less" (2026-10-22); our rollup reproduces its
6.1% national rate. **Decision:** the bivariate participation × repairs map was
considered and not built — the quintile chart answers "are they reached?" in two
sentences. Canadian Housing Survey not used (province-level only). Local only — not
yet committed or published. See `docs/RETROFITS.md` "Housing-condition lens".
Updated **2026-11-05**: The Cold Call now enforces line order (Next, service-call steps and
`#lineN` links could skip to line 6 unsolved). See `docs/COLDCALL.md`.
Updated **2026-11-05**: Cold Call workbench controls share the scene header. The service sheet records the purpose and instructions for each line. The service sheet and workbench now use tighter spacing and flat sections. Published 2026-11-05. See `docs/COLDCALL.md`.
Updated **2026-11-04**: Cold Call navigation/scheduling improvements published 2026-11-05: revisit any puzzle, prominent calculator, duration-sized appliance tiles, snapped drag previews and exact start-time controls. Validation and limitations in `docs/COLDCALL.md`.
Updated **2026-11-04**: Cold Call teaching cards published 2026-11-05: CEUD heating-system shares, measured Ontario audit airtightness/equivalent opening, useful-heat fuel costs and ECCC emissions; interactive inputs, original sources and companion-tool links. Reproducible aggregate pipeline and validation in `docs/COLDCALL.md`.
Updated **2026-11-04**: **The Cold Call** (HVAC escape room, training tool) added as an
unlisted playtest at `coldcall.html`, built from the Escape Backpack source; Google Fonts and
Formspree feedback allowed as a playtest exception. Review fixes published 2026-11-04: keyboard controls, activity gates, $1,885 corrected scenario savings, explicit assumptions, saved ending and responsive layouts; visual refinement adds section icons, clear model-key contrast, active-answer cards, solved-line progress and consistent workbench styling; service-call story and per-line notes moved left, model guide now uses blank groups with value arrows. See `docs/COLDCALL.md`.
Updated **2026-10-31**: tool-page author credit (`assets/author-footer.js`) reworded to match
the landing card: "energy efficiency professional (CEM, RETScreen Expert)", AI-assistant
disclosure, feedback invitation; MEng dropped. Published to both branches.
Updated **2026-10-31**: landing-page author card reworded as a portfolio statement
(credentials, three skill bullets, feedback invitation, "Start here" links) and the
visual-polish batch committed to `main` and published to `gh-pages`.
Updated **2026-10-31**: shared visual polish implemented locally across the hub
and ten tools: balanced compact artwork, dark-mode art panels, title images,
chart/control consistency and phone layouts. Fixed header overflow, clipped
inputs, compressed SVG labels and map-panel crowding. 58 layout/theme cases,
11 interactions and unchanged CEUD/Heat Pump result comparisons pass. Publication
done 2026-10-31 (see line above); see `docs/VISUAL_POLISH.md` and `docs/archive/ROADMAP_COMPLETED.md`.
Updated **2026-10-30**: approved artwork, tab icons and social previews published
to `gh-pages` (`0b29bfd`) and verified live: all 58 release files match (12 pages,
24 SVG/PNG tab-icon files, 12 social previews, ten tile images). Existing data and
Geothermal's embedded map content preserved. See `docs/BRANDING.md`.
Updated **2026-10-30**: tab icons and social previews refreshed locally for all
ten tools, landing page and Atlas. Added distinct Permits and Geothermal previews,
SVG/PNG favicon pairs and reproducible asset builder. Published 2026-10-30; see
`docs/BRANDING.md` and `docs/archive/ROADMAP_COMPLETED.md`.
Updated **2026-10-30**: Heat Pump Explorer landing-page icon option 3 approved
and applied locally: home, heat pump and clock. All ten landing-page tiles now
use the approved illustrated icons. Published 2026-10-30; see `docs/HEATPUMP.md`
and `docs/archive/ROADMAP_COMPLETED.md`.
Updated **2026-10-30**: Ottawa Geothermal Map landing-page icon option 2 approved
and applied locally: map and ground-loop cutaway. Published 2026-10-30; see
`Geothermal/README.md` and `docs/archive/ROADMAP_COMPLETED.md`.
Updated **2026-10-30**: District Energy Explorer landing-page icon option 1
approved and applied locally: energy centre with thermal pipes to multiple
buildings. Published 2026-10-30; see `docs/DISTRICT_ENERGY.md` and
`docs/archive/ROADMAP_COMPLETED.md`.
Updated **2026-10-30**: Grid Dashboard landing-page icon option 1 approved and
applied locally: transmission pylon with a schematic dashboard. Published 2026-10-30; see `docs/GRID.md` and `docs/archive/ROADMAP_COMPLETED.md`.
Updated **2026-10-30**: Permits Explorer landing-page icon option 2 approved and
applied locally: permit document, magnifying glass and buildings. Published 2026-10-30; see `docs/PERMITS.md` and `docs/archive/ROADMAP_COMPLETED.md`.
Updated **2026-10-30**: Construction Tracker landing-page icon option 1 approved
and applied locally: crane, buildings and schematic chart. Published 2026-10-30;
see `docs/CONSTRUCTION.md` and `docs/archive/ROADMAP_COMPLETED.md`.
Updated **2026-10-30**: CEUD Explorer landing-page icon option 2 approved and applied
locally: schematic donut chart with sector symbols. Segment sizes are illustrative,
not measured shares. Published 2026-10-30; see `docs/CEUD.md` and
`docs/archive/ROADMAP_COMPLETED.md`.
Updated **2026-10-30**: New Homes Explorer landing-page icon option 1 approved and
applied locally: architectural plan to finished home. It represents plan-to-built
comparison, not an assumed efficiency improvement. Published 2026-10-30; see
`docs/NEWHOMES.md` and `docs/archive/ROADMAP_COMPLETED.md`.
Updated **2026-10-30**: Retrofit Insights landing-page icon option 3 approved and
applied locally: Canada silhouette with schematic comparison charts. Decorative
illustration, not a data map. Published 2026-10-30; completed record in
`docs/archive/ROADMAP_COMPLETED.md`.
Updated **2026-10-30**: approved Retrofit Explorer landing-page icon applied locally;
three heat waves before, one after, thicker teal insulation. The icon is conceptual,
not a measured savings ratio. See `docs/RETROFITS.md` and
`docs/archive/ROADMAP_COMPLETED.md`. Published 2026-10-30.
Updated **2026-10-30** (**Landing page as portfolio: author block + contact form** —
`index.html` gains a first-name-only author card (credentials, personal-project and
AI-assistant disclosure) and a "Get in touch" form. The form posts to a new Cloudflare
Pages Function, `functions/api/contact.js`, which emails the author through Resend using
the existing `FEEDBACK_ALERT_TO` secret, so no address is on the page. Why: portfolio
use without publishing a mailbox or surname. Spam is bounded (honeypot, origin
allow-list, size limits, 3 s minimum fill time), not eliminated; no database. Verified
live 2026-10-30: `/api/contact` returns 405 and a test message arrived. **Deploy fact:**
the Cloudflare Pages project builds the `gh-pages` branch, not `main`, so `functions/`
changes go live only via a `gh-pages` push.) Same day: shared author footer —
`assets/author-footer.js` appends "Built by Simon · energy engineer (MEng, CEM) · All
tools · Get in touch" to the `<footer>` of the 10 tool pages (not `index.html`, which
has the full card; not yet `Geothermal/output/index.html`, whose asset path differs).
Self-styled because `ceud`, `construction` and `permits` don't load `site-theme.css`.
Checked locally on all 10 pages; Published 2026-10-30.
Previously updated **2026-10-30** (**NEEP licensing review, heat pump page** — NEEP's Terms of
Use (as of Aug 2014) allow only personal, non-commercial use; anything else needs
written permission. Audit: no published curve uses NEEP data (all 9 cells cite
manufacturer datasheets); NEEP appears only in the on-page cross-check table (8 of 9
units), note text in `hp_cell_curves.json` / `hp_tier_selection.json`, and a raw
page capture. Decision (kept the table, mitigated): added an attribution line under
the table, removed the unused "NEEP fallback" sentence from the page and
`HeatPump/METHODOLOGY.md`, untracked + gitignored `HeatPump/reference/neep/` (history
still holds the old copy; a full `./deploy.sh` clears gh-pages). **Open:** ask NEEP
for written permission, then record the reply; if declined, drop the NEEP columns and
the NEEP values in those notes. Why kept: ≈8 attributed values for verification,
free and non-commercial — Simon's call, accepting the residual risk until NEEP
replies.)
Previously updated **2026-10-29** (**Retrofit savings headline + heat pump engine copy** — an
audit (read-only cloud session) found two defects, both fixed. (1) Province and
Canada `eui_saving` / `ghg_saving` were `median(pre) − median(post)` while the FSA
view used the median of each home's own change; now all views use the per-home form
(Canada 41 → 37 kWh/m², 1.8 → 1.3 tCO2e/yr; only those two fields changed), live on
`gh-pages` as of 2026-10-29 — [docs/RETROFITS.md](../RETROFITS.md) changelog.
(2) `HeatPump/app/engine.js` had drifted ~169 lines from the engine inlined in
`heatpump.html` (old fuel factors, methane GWP 28 vs 85, missing `extrapolateShape`
and `h_hp_cop`, and the oil-upstream term removed on 2026-08-19), so
`node engine.test.js` was passing against code that doesn't ship. `engine.js` is now
a re-extract of the page's engine, with the test expectations and the
`validate_engine.py` mirror updated to match (gas combustion 185.4 g/kWh, gas
methane only). Still open from the audit: methodology gaps on `ceud`, `construction`,
`grid`, `heatpump`, `heatpumpAC`; `deploy.sh` doesn't publish `docs/`/`Python/` so
links to them 404; NaN opportunity score in `build_insights.py`; Edmonton permits
pull capped at 30,000 rows.)
Previously **2026-09-25** (**Retrofit pairing drop recount + dwelling-units and house-type rules** —
`diagnose_pairing_drops.py` brought in line with the ID normalization and weather
gate and re-run: 1,517,574 of 1,647,596 D&E homes survived (92.1%, was 89.1% on
2026-08-06), and `NUMDWELLINGUNITS` recorded in one audit but blank in the other
was the largest remaining loss (46,068). Decision: blank-in-one-audit now counts as
unchanged for that field only (+22,687), and so does a count of 0 (+361 only —
most 0-unit homes also changed weather file). Then house type: 92% of its
31,548 "changes" were capitalization only (`Single detached` → `Single Detached`),
and 99.4% of those also changed weather file — type/storeys now compared ignoring
case (+144; weather-file drops 9,057 → 35,940, structural 33,501 → 6,474, i.e.
correct attribution). Matched pairs **1,517,936 → 1,541,128** (93.6% of D&E
homes); median saving unchanged at 19.8%; GHG 2,973,632 tCO2e/yr net saved.
The four remaining same-home checks (storeys, house type, units, weather file) were
reviewed and kept as they are. **Retrofit costs regenerated** against the current
pairs: 1,313,102 priced homes (was 1,237,117 on the old pair set), median Mid-band
cost $3,984 → $3,738, median payback 6.7 → 6.5 years; the cost extractor now picks
the same oldest-D / newest-E records as the pipeline (it had kept the last of each
in file order) — [docs/RETROFIT_COSTS.md](../RETROFIT_COSTS.md) changelog. **Canada
view medians are now exact** (computed from all 1,541,128 rows instead of read off
bin lower edges): GHG headline 6.0 → 5.0 became 6.85 → 5.00 tCO2e/yr, EUI 180 → 140
became 197 → 156 kWh/m². Details in [docs/RETROFITS.md](../RETROFITS.md) changelog.)
Previously **2026-09-24** (**Retrofit Explorer + Retrofit Insights** — applied the
EnerGuide data team's answers from a 2026-09-23 meeting. Full record:
[docs/RETROFITS.md](../RETROFITS.md) changelog; answers table at the top of
[docs/ENERGUIDE_QUESTIONS.md](../ENERGUIDE_QUESTIONS.md).

**Pairing.** Matched pairs **1,451,433 → 1,517,936** (+4.6%, after the duplicate and
ID-format fixes below), median saving
unchanged at 20%. (1) Same-month D/E audits kept (`E >= D`): +84,754 — closes
Gate B. (2) Floor-area gate 10% → 5%: −18,719. (3) New weather-file gate — D and
E must use the same `WTHDATA`: −5,338 (0.35%). The team flagged HOT2000 v10 as a
big upgrade; only 97 matched pairs span v10 → v11 and all also change weather
file, so gate (3) covers them. Weather-changed pairs had saved 31% vs 20%, mostly
explained by a longer audit gap; excluded (not flagged) so no saving can come
from a model change — Simon's call.

**Windows.** The `WINDOWCODE` `.0` formatting bug (flagged 2026-07-31, fixed
POC-side only) is now fixed at the source: national "Windows changed" fell
444,304 → 304,471 despite more pairs. New `Windows_Partial` flag ("Some windows
replaced", 181,584 homes) from `NUMWINESTAR` rising while the code is unchanged
— median 5 windows, a third of the house. Kept separate from `Windows_Change` —
Simon's call — so window costs stay tied to the code.

**GHG.** One basis only: each home's own fuel use × current (2026) official
ECCC factors. `ERSGHG` and the two ERS-calibrated scenarios retired on the
team's advice (reported for ~50% of pairs; factor updates sporadic); the
dropdown is gone from both pages. National typical home 6.9 → 5.0 tCO2e/yr (exact medians);
Retrofit Insights: 2,933,816 tCO2e/yr net saved across all matched pairs.

**Wood:** no change — `wood_kwh()` already uses heating consumption before the
species-sensitive tonnes fallback (~0.3% of records).

**Duplicate rows fixed (2026-09-24).** 20,460 rows were duplicate `HOUSEID`s
(pre-existing: 20,736 in the July build). `process_pairs()` selected records by
address (`HOUSEID`) instead of by the chosen evaluation; it now selects the exact
oldest D and newest E by `EVALUATIONSID`. Pairing rule unchanged (oldest D + newest
E per address — Simon's call over NRCan's per-project `EVALUATIONSID` pairing).
0 duplicates now. **Also fixed: `HOUSEID` text format** — files up to 2025 write
`5063805.0`, `2026.csv` writes `5063805`, splitting 23,402 addresses; IDs are now
normalized (pipeline, audit-funnel totals, and the three scripts that join raw IDs
to the parquets). Homes with both audits 1,629,313 → 1,646,734; E-only addresses
22,681 → 2,605. **Source quirk noted, not fixed:** 1,187 `HOUSEID`s are reused
across provinces for different addresses — harmless to pairing (per-province).

**Found along the way (open):** the Canada view's medians are the lower edge of
1-tonne / 20-kWh bins (`aggregate_canada.py`), so its GHG headline reads 6.0 → 5.0
where the exact medians are 6.9 → 5.0 — *fixed 2026-09-25: exact medians from every
matched row*. 22,424 D/E evaluation pairs whose address
record changed between audits aren't linked by `HOUSEID` — *corrected 2026-09-26:
3,774 once IDs are normalized (the rest was the `.0` split); at most ~2,930
recoverable, left as is*. Retrofit cost figures
(`retrofit_cost_estimate.py`) not regenerated against the new pairs — *done
2026-09-25*. The chain
order in memory/docs was missing required Steps 1b/1c — docs corrected.)


Prior update **2026-09-23** (**Retrofit Explorer** — mobile-friendly filter bar: collapses to a
one-line summary on scroll at all widths; see the [docs/RETROFITS.md](../RETROFITS.md) changelog).
Prior update **2026-09-09** (**Heat Pump Explorer + Grid Dashboard** — corrected the
Ontario grid gas emission factor, then rewrote the methodology.

**The correction.** Simon checked GridWatch against the tool and found live gas
generation implying ~365 g CO2e/kWh where the pipeline used a flat 500. The 500
had been *backed out* of TAF's June-2024 published Annual AEF table divided by
our own IESO gas fractions. TAF's 2025 edition data workbook (Simon supplied it;
now at `HeatPump/data/raw/TAF-Ontario-Emissions-Factors-2025-data-tables.xlsx`)
settles it two ways. First, its **sheet 10 publishes the NIR-derived gas
intensity directly** — the number the old TODO said to go fetch instead of
inferring — and `gas share x sheet 10` reproduces TAF's own published AEF within
1% for 2020-2024 against our IESO fractions, confirming both the identity and
that our denominator matches TAF's basis. Second, TAF **revised the AEF table**
(2023: 67 to 59), which removed the high value the "~500, tight cluster"
argument rested on; redoing the same back-calculation on current figures gives
~470, not 500. `grid_common.py` now carries sheet 10 year by year.

**The T&D trap, found while wiring Quebec.** Sheet 10 is consumption-side (it
includes T&D losses) and the engine applies line losses itself, so the published
value is divided by (1 + loss) to get a generation-side factor. The first pass
divided by 5% — the `engine.js` fallback — but `heatpump.html`'s
`LINELOSS_PCT_BY_PROV` supplies **7.4%** for Ontario and always wins, so the
round trip over-counted by 2.3%. `ON_TD_LOSS_FRAC` is now 7.4%, matching what is
re-applied. Matching matters more than the value: emissions are
`gas_share x published / (1+strip) x (1+re-add)`, so equal rates cancel and the
tool reproduces TAF's published consumption-side intensity exactly. TAF does not
publish its own loss rate — stated as an assumption, with its sensitivity.

**Effect.** Generation-side factors 478.6 / 448.8 / 427.4 / 411.5 / 419.9 for
2020-2024. Ontario's 2025 reference level 96.9 to 81.4 g/kWh average and 500 to
419.9 marginal (-14.1%). Validation improved from -4.9%..+13.1% against a
superseded table to **within +/-0.9%** for all five years, scope-matched. Surface
shape cells moved by at most 2e-4 — the shape is a ratio, so a per-year scalar
cancels; levels moved, nothing was distorted. Ottawa defaults now read 86 g/kWh
(was 103). An independent check that had been explained away as a scope
difference now actually agrees: the hourly route gives 54.9 g/kWh for 2023
against the ECCC yearly route's 56.4, where before it was 66.7 vs 56.4.

**Both tools, not one.** `Python/grid_etl.py` shares `grid_common.py`, so
`grid_json/` was regenerated and `grid.html` now shows marginal 420 (was 500).
Its 2025-edition validation targets and a scope-matched `td_loss_frac` parameter
were added (Alberta passes 0 — its reference is already generation-side). The ON
monthly cross-check initially failed on 2026-07 because the HeatPump master was
built from IESO XML cached to 2026-07-05 while the ETL refetches live; refreshed
the master (now to 2026-09-08) and every month agrees to 0.0%.

**Quebec now uses the ECCC yearly basis only.** Its thermal generation is under
0.01% of the grid, so the hourly average (~0.02 g/kWh) and the placeholder
marginal carried no signal and both understated the province against the ~1.3
g/kWh inventory average. Both hourly options are disabled for QC cities with the
reason shown in the UI; the basis is remembered and restored on leaving, so
visiting Quebec no longer silently changes the next province's answer.
`ef_surface_qc.json` is still built and published as a record but no longer
fetched. **Bug found and fixed in the same pass:** skipping that fetch broke
Montreal silently — `recompute()` gated on `HAS_SURFACE[prov] && !EF_CACHE[prov]`
and returned early forever, leaving Montreal showing Ottawa's numbers with no
console error. Two guards asked "has a surface file?" meaning "uses one"; both
now go through one `usesSurface()` predicate.

**Methodology rewritten.** `HeatPump/METHODOLOGY.md` went from 4,535 lines /
259 KB to 926 / 45 KB — **80% fewer lines, 82% smaller** — restructured around
what the tool does rather than the order things were built. Removed: 18 dated
changelog sections, the superseded Phase 3a/3b NEEP tiering and curve
construction, five "Not yet done" sections (two of which were contradicted by
later sections in the same file — the temperature x hour x season binning and
the "blocked" ECCC fetch were both done), rejected alternatives, environment
quirks and first-person voice. NEEP now appears only where it is still used: the
per-model curve fallback and the on-page cross-check table. New
`docs/HEATPUMP.md` gives the tool the standard project-doc slot it was the only
tool missing. The removed history is archived verbatim in gitignored
`HeatPump/HISTORY.local.md` (all five HeatPump docs, byte-identical, behind an
index flagging each section CURRENT / SUPERSEDED / LOG); the pre-split file also
remains in main's history.

**Docs retired.** `PLAN.md`, `TIER_SPEC.md`, `DATASHEET_INVENTORY.md` and
`BDA_COMPARISON.md` are removed from the repo — their live content is folded
into METHODOLOGY.md (TIER_SPEC's source precedence, implausible-rating screen
and the DOE Cold Climate Challenge screen among it), the rest is in gitignored
`HeatPump/HISTORY.local.md`, and every citation in code, ROADMAP.md,
project-atlas.html and README.md was repointed. `project-atlas.html` also
carried published claims this correction falsified — a flat-500 gas EF with a
"verify it yourself" walkthrough for a calculation we no longer use, and the
superseded NEEP tiering narrative — both rewritten.

**Retired.** `hp_curves.json` was fetched on every page load, assigned to
`CURVES`, and never read — 165 KB of dead payload, now removed from the fetch.
The file, `build_hp_curves.py` and the engine's `kind:'gshp'` path are kept so
ground-source can be wired up without rebuilding it.

**Flagged, not fixed.** (1) **Alberta's COAL_EF/GAS_EF (1050/540) are stale** —
fitted against Alberta's published series as it stood then (630/630/580/510/470,
2019-2023), which Alberta has since revised and extended from the 2026 NIR to
629/578/506/459/420 plus 335 for 2024, every year down ~10%. Refitting gives
COAL_EF ~1200 and GAS_EF ~427 — and 427 lands within 1% of Ontario's corrected
429.5, two provinces and two independent sources converging on ~430 for gas.
Held pending a decision; METHODOLOGY.md section 6.4 carries a warning box saying
treat Alberta as 10-15% high, and `build_grid_ef_annual.py` still prints the
superseded 470 as its AB reference. (2) **Heat pump selection is provisional.**
Tier labels don't match unit specs in the 18-30k band: Moovair
DMA24HOS20230E7 sits in Premium at 0.800 capacity maintenance, below the
Mid-Range GREE GUD36W/A-D(U) at 0.917. The other seven cells are ordered
correctly. Noted on the page and in the methodology; a reselection pass would
fix it with a label swap, since both units already sit in the right band-local
terciles under the wrong names. Also established: **COP @ 5F cannot be a tiering
axis** — 41.9% of the installed base reports exactly 1.80 and only 4.6% falls
below it, so no bottom third exists; capacity maintenance splits cleanly at
32/34/34. (3) The **Phase 7 benchmark tables were withheld, not updated** — they
were computed against the old grid and flat 5% line loss, and no committed
script reproduces them (`validate_engine.py` runs the six unit vectors only).
The qualitative finding stands; the numbers need a committed benchmark script.
(4) The page's stated tier cut points (COP under 1.8 / 1.8-2.0, capacity
maintenance under 0.60 / 0.60-0.80) match neither the shipped terciles
(1.80/1.91 and 0.727/0.883) nor the retired TIER_SPEC.md (0.60/0.70/0.85) — a labelling
defect only, since no cut point enters the simulation. Corrected the page's
exclusion figure from 28% to 32%.

Engine unaffected: 6/6 vectors pass in both `app/engine.js` under node and the
`validate_engine.py` Python mirror, identical to 4 dp.)

Prior update **2026-09-07** (**Heat Pump Explorer** — closed the `hp_units_joined.csv`
reproducibility gap flagged in TIER_SPEC.md since 2026-07-27: no script in the
repo could regenerate this AHRI+NRCan+ERS join that `build_cell_candidates.py`,
`build_cell_curves.py`, `build_tier_curves.py`, `build_tier_scatter.py`,
`build_hp_tier_selection.py` and `screen_cchp.py` all depend on. New
`HeatPump/pipeline/build_hp_units_joined.py` reconstructs it from three
already-reproducible inputs — `lookup/ahri_numbers.json` (cop, c47, cold-climate
flag, HSPF2, and a computed AHRI capacity-maintenance ratio), `data/interim/
nrcan_spl.csv` deduped on AHRI number (product group, HSPF2 Region V, NRCan's
own capacity-maintenance), coalesced AHRI-over-NRCan per TIER_SPEC.md §1's
stated precedence — and `Python/ahri_numbers_all.json` for ERS appearance
counts. **Disclosed incident:** the first test run overwrote the pre-existing
file before a backup was confirmed (the backup command failed silently), and
the original could not be recovered afterward. Verification rests on partial
evidence rather than a full diff: the original's first two rows (captured via
`head` earlier in the session, before the overwrite) match the new script's
output exactly for those AHRI numbers; the new file's one extra row is a unit
already present in the AHRI scrape's cache but missing from the old file,
consistent with that cache being merge-only and continuously updated rather
than a discrepancy; and the script's own run reported "448 filled from NRCan"
without being tuned to do so, matching TIER_SPEC.md's independently-documented
"+448 models" NRCan gap-fill figure. Simon reviewed and chose to keep the
reconstruction rather than pursue further recovery — the file is gitignored,
local-disk-only by repo convention, and every consumer already treats it as a
rebuildable interim artifact. Full incident writeup and column-by-column
provenance in `TIER_SPEC.md` §7 and the script's own
docstring.)

Prior update **2026-09-05** (**Heat Pump Explorer** — the "potential AC" cooling
scenario is now integrated into every step of the main page, not a bolted-on
bonus card. A "Steps below show: Heating / Cooling" toggle near the top
switches Steps 2-7 between the heating dispatch (current system vs. heat
pump) and the cooling comparison (standard AC vs. the selected heat pump's
own cooling curve), reusing each step's existing chart/KPI layout and
view-seg controls (by-temperature/weighted/daily/hourly) rather than adding
a parallel set. Final numbers always shows both regardless of which is
toggled, via a new combined-totals card. Ported three generic multi-series
chart builders from `heatpumpAC.html` (`renderGroupedBinChart`,
`renderMeanBinChart`, `renderTimeSeriesChart`, plus `binByTempRange` and
`findCrossoverTemp`) since cooling's "compare two equipment alternatives,
no backup" shape doesn't fit heating's bespoke hp+backup-dispatch chart
functions. Also fixed a real drift caught along the way:
`heatpump.html`'s own inlined `simulateCooling()` was missing the
`ef_g_per_kWh` hourly field that both `heatpumpAC.html` and
`HeatPump/app/engine.js` already carry — added, matching the other two
copies. The old opt-in "Show potential AC" toggle and its standalone
`#section-cooling` card are retired, superseded by the integrated version.
See [METHODOLOGY.md](../../HeatPump/METHODOLOGY.md) "Cooling integrated into
every step of the Heat Pump Explorer" for the full detail.)

Prior update **2026-09-05** (**Heat Pump Explorer / Potential AC Explorer** —
two related honesty fixes to how undersized equipment is handled. (1)
Removed the "None (heat-pump only)" backup option from `heatpump.html`:
Simon's call that it wasn't a realistic configuration, and it let an
undersized heat pump's coldest-hour shortfall vanish from kWh/GHG/cost
entirely instead of being served by a real backup device, making it look
artificially cheap. (2) Checking why several `heatpumpAC.html` tier cells
appeared to beat the standard-AC baseline on cooling electricity surfaced
the same problem on the cooling side, worse: every "beats the AC" cell was
running maxed-out 10-54% of the season (vs. the AC's own ~4%), so the low
kWh reflected comfort silently going unmet, not real efficiency — every
cell sized comparably to the AC used *more* energy than it, with no
exception. Fixed per Simon's proposal: removed cooling's capacity ceiling
entirely, assuming the load is always fully met at that hour's
curve-interpolated COP even past the unit's own rated capacity, and
flagging every hour that happens (`over_capacity_hours`/`_kWh` in
diagnostics, a "Hours over rated capacity" KPI, and verdict-text callouts)
rather than silently absorbing it. Re-run of the 9-cell comparison after
the fix: only 2 of 9 heat pumps now beat the Goodman AC (both genuinely
high-SEER2 `<18k`-band units), down from 4 of 9 — the other two "wins" had
depended entirely on the removed clamp. See
[METHODOLOGY.md](../../HeatPump/METHODOLOGY.md) "No-backup heating option
removed" and "Cooling capacity ceiling removed, flagged instead of
silently clamped" for the full detail.)

Prior update **2026-09-05** (**Potential AC Explorer** — Simon's call: the RESNET
HERS Addendum 82 synthetic model added to `heatpumpAC.html` (badge SEER2/EER2
reconstruction, min/full/max variable-speed dispatch, part-load-fraction
cycling) went further than his confidence level in the underlying badge-data
supports. Reverted to the same convention the Heat Pump Explorer's heating
side has always used: real spec-sheet points, linearly interpolated, flat
outside the published range — no synthetic curve shape, one speed. The whole
HERS apparatus (`buildHersEquip`, `hersCoolingModel`, `hersBiquad`, the
SEER2/EER2 lookup tables) was deleted from `heatpumpAC.html`, and
`simulateCooling()` in both `HeatPump/app/engine.js` and `heatpumpAC.html`'s
own inline copy went back to a single-curve dispatch — the two copies are
back in sync (they'd drifted apart while the inline copy grew multi-speed
logic the standalone file never got). Equipment objects now read directly
from the curves already sitting in `ac_curves.json` / `hp_cell_curves.json`'s
per-cell `cooling.curve` — data that existed and was already correctly
digitized, just unused since the HERS rewrite. Net effect is a **bonus, not
just a simplification**: those pre-built curves cover all 9 tier cells, while
the badge-lookup table the HERS model needed only had 6 entries — 3 cells
(`low_<18k`, `low_18-30k`, `mid_<18k`) that showed "no data" for heat-pump
cooling mode now show real numbers. Kept in the methodology as an explicit
caveat, not silently smoothed over: 3 of the 9 cells' cooling curves are
digitized from an "Extended Ratings" table reporting MAX OUTPUT (compressor
flat-out, not necessarily the rated operating point) — the same limitation,
and the same source convention, the heating side has used for those units
all along.)

Prior update **2026-09-05** (**Heat Pump Explorer** — closed the two remaining
cooling-curve gaps in the live `hp_cell_curves.json`, and gave every one of
the 9 tier cells a real datasheet-measured cooling curve for the first time.
`mid_<18k` was **swapped, not supplemented**: LG LSU120HSV5 (w=4,182, a 4-pt
heating table with no cooling curve at all and a 2-anchor straight-line COP
interpolation) is out, replaced by **GE Appliances ASH115PRDWA/ASYW15PRDWB**
(w=868) — a ~4.8x drop in ERS install-count representativeness, traded for a
real 5-pt heating curve and a real 6-pt cooling curve, both with power draw
at every point, digitized from the same GE Altitude Series submittal already
vetted for `low_<18k`. The three higher-w candidates in that exact band
(GREE GWH12QC-D3DNA1D/O w=2,113, Tosot TW12HQ2C2DO w=906, ACD OCD12KCH22S-O
w=804) have no known datasheet; the representativeness-vs-completeness
trade-off was put to Simon explicitly rather than assumed, same convention
as every other cell swap this project has made. `high_18-30k` (Moovair
DMA24HOS20230E7) keeps its existing 15-pt heating curve and gains a real
19-pt cooling curve, digitized from page 1 of the same `MOOVAIR_M20_perf.pdf`
already on disk for its heating data — a table that had simply gone
unread before Simon pointed it out. Cross-checked against the AHRI cert
(212361759): 95°F capacity 1.125x rated (well inside the tolerance other
cells already pass at) and COP 3.243 vs. EER2-derived 3.135 (3.4% gap).
**All 9 of 9 live cells now have real cooling data** — up from 7 of 9 last
pass and 5 of 9 the pass before that. Both curves were rebuilt with
`build_cell_curves.py`/`build_hp_tier_selection.py` and verified live in
`heatpump.html`'s "Show potential AC" toggle for both swapped cells (cooling
chart, solved balance point, and cooling-peak KPI all render with no
fallback and no console errors) before publishing. Also added
[HeatPump/reference/spec_sheets/](../../HeatPump/reference/spec_sheets/) — the 8
manufacturer PDFs backing all 9 cells' curves, tracked on `main` (unlike the
gitignored `data/raw/spec_sheets/` working cache) with a README mapping each
file to the cell/table/AHRI cert it backs, so the primary source for every
digitized point stays visible and reproducible without depending on Simon's
local disk. See `pipeline/build_cell_curves.py`'s `mid_<18k` and
`high_18-30k` entries for the full point-by-point sourcing.)

Same-day follow-up **2026-09-05** (**Heat Pump Explorer** — a full indoor-
condition audit of all 9 cells' spec-sheet sources caught one real bug, and a
new NEEP-based cooling cross-check table shipped to make this kind of error
visible on the page itself, not just in chat.

**The bug**: `mid_<18k` (GE ASH115PRDWA)'s cooling curve, added earlier today,
had been read off the datasheet's 70°F indoor-set-temperature column — the
same convention used for heating — but AHRI's cooling standard is 80°F
indoor, and the sibling `low_<18k` cell (same spec sheet) already used the
correct 80°F column. Caught by cross-checking against fresh NEEP data Simon
pulled for this AHRI cert: the wrong column gave 18,200 Btu/h / COP 2.947 at
95°F against a 15,000 Btu/h AHRI-certified rating (1.213x, plausible-looking
enough not to have been obviously wrong on its own); the correct 80°F column
gives 16,500 Btu/h / COP 3.301 (1.10x vs. AHRI, 9.8% COP gap vs. NEEP's
directly-measured 3.66) — both a materially different number and a
tighter match. Fixed in `pipeline/build_cell_curves.py`, regenerated,
re-verified live.

**The audit**: rather than assume the bug was isolated, re-extracted every
single heating and cooling point for the other 8 cells directly from their
source PDFs (GE, Tosot ×2, GREE ×2, Fujitsu ×2, Moovair) and confirmed an
exact match against what's committed — not a tolerance check, the actual
digit. All 8 were already correct; the GE `mid_<18k` cooling column was the
only place a wrong table got read. `mid_18-30k`'s cooling ratio (1.42x
against its own 24k-rated AHRI cert) looked like an outlier on the summary
table but is the already-documented, deliberate GREE 24k/36k shared-hardware
reuse, not a second bug.

**The NEEP cooling table**: Simon asked to add NEEP as a permanent, visible
three-way cross-check (spec sheet vs. AHRI vs. NEEP) for cooling, mirroring
the heating "Spec-sheet table" already on the page — both so this class of
error surfaces on the page itself next time, and so the two remaining
cooling gaps closed today have the same paper trail as everything else.
Pulled all 9 units' NEEP "Performance Specs" pages by browsing
ashp.neep.org's rendered product pages (search by AHRI #, click VIEW DETAIL)
— never the site's API, per standing instruction. This also filled two
long-standing gaps in `data/interim/neep_extract.json`: `low_<18k` and
`mid_<18k` had no NEEP listing at all in the 2026-08-04 pull, and none of the
9 units' *cooling* tables had ever been extracted (the old
`build_neep_extract.py` discarded Cooling blocks entirely, heating-only by
design at the time). `build_neep_extract.py` rewritten against a fresh raw
pull (`data/raw/neep/neep_pages_2026-09-05.json`) to keep both blocks;
`build_tier_curves.py` gained `build_cooling_table_data()` (AHRI's cooling
anchor comes from `lookup/ahri_numbers.json` instead of
`hp_units_joined.csv`, which has no cooling columns); `heatpump.html` gained
a "Cooling spec-sheet table" details block next to the existing heating one.
Verified live: switching to `mid_<18k` on the new table shows the corrected
16,500 Btu/h next to AHRI's 15,000 and NEEP's 15,000, and the existing
heating table was re-checked for regressions (9 units, 51 rows, AHRI/NEEP
columns still populate) — none found. See `HeatPump/METHODOLOGY.md`
"Cooling gaps closed" and its NEEP-cross-check follow-on for full detail.)

Same-day follow-up **2026-09-05** (**Heat Pump Explorer** — one more finding
out of the NEEP cross-check work above: `high_<18k`'s (Fujitsu AOUG15LZAH1)
design & technical manual captions both its heating and cooling tables
"Model: ASUG15LZAS" — internally consistent with each other — but NEEP's own
listing for this exact AHRI certificate (206597213) gives the indoor model
as **ASUG15LZBS**, a different suffix. Recorded in the cell's `flags` in
`pipeline/build_cell_curves.py` rather than silently reconciled or ignored:
the outdoor unit (AOUG15LZAH1, which governs capacity/COP) matches exactly,
and NEEP's own capacity/COP figures sit in the same ballpark as this cell's
already-documented 9.4% COP gap, so this reads as a manufacturer
indoor-unit revision variant, not a wrong-unit mismatch — but it's flagged,
not assumed. Regenerated and published.)

Prior update **2026-09-04** (**District Energy Explorer** — restructured twice in one
day on user feedback, ending at a five-section page. Recorded as one entry
because it's one arc.

**Pass 1 — content and labels.** (1) *Layout* — pure-text descriptions lost
their card boxes; boxes reserved for the diagram, charts, tables and the
interactive generation ladder. (2) *Labels* — generation badges/legends/
tooltips read "1st Gen"–"4th Gen" instead of "1G"–"4G" everywhere a general
reader sees them; advanced-mode methodology keeps IEA's own shorthand
alongside. Diagram gained solar thermal, waste heat and geothermal source
icons feeding the plant. (3) *New sections* — cost/emissions, a Vancouver
policy subsection, and a World Leaders section.

**Pass 2 — layout, on the feedback that the page was "all over the place".**
Four measured problems, three of them self-inflicted in pass 1: body text
capped at 820px inside a 1,140px column (**72% of the width** — the pass-1
override was written `.plain .prose`, a descendant selector, against markup
that is `class="prose plain"` on one element, so it never matched); text in
two columns; the decarb chart rendering **869×623px** because a 460-wide
viewBox got stretched full-width when it left its two-up grid; and country
boxes not matching the project-box style. Fixes: `.prose` now 1000px / 15px,
all text single-column, decarb re-authored at a 900-wide viewBox (now
869×290), country profiles rebuilt on the `.proj` pattern.

**Restructured to five sections** (user chose this over a seven-section split):
01 What it is · 02 What Canada has built and what's coming · 03 Policy and why
it isn't scaling · 04 World leaders · 05 Method. Page runs ~17,900px, so a
**sticky pill nav** was added, reusing project-atlas's pattern —
**rect-based, not IntersectionObserver**, since IO callbacks never fire in this
repo's preview renderer (see [preview-renderer-no-raf] in memory).

**The BDA/Dunsky white paper finally extracted** (it returned binary through
WebFetch on 2026-09-03; `pymupdf` on the cached download worked), which is
what made §03 possible: only the **BCUC** has a provincial thermal-utility
framework vs **15 US states** with legislation passed or developing; the
national model code counts network heat as *purchased energy at an assumed
COP of 1.0*, penalising a plant-side heat pump against an identical
basement-side one; and a 2022 UK survey of 2,244 heat-network customers found
a **lower average bill (£600 vs £960) but 1 in 10 paying £2,000+**, more
outages, 39% satisfied with complaint handling — the honest counterweight the
page lacked. The paper's own hedging ("not inherently low carbon"; "may not
always reduce energy costs compared to the current fossil-fired status quo")
replaced pass 1's weaker framing. Two corrections: the 70%-of-Canadians figure
is **McMaster's**, cited by BDA, not BDA's own; Denmark's box now explains
*why* cost-based pricing regulation matters here rather than just reciting
coverage. See
[docs/DISTRICT_ENERGY.md → Non-CEEDC content](../DISTRICT_ENERGY.md)
for the full source list. Verified in-browser at 1200/1400/375px: no console
errors, no empty charts, prose at 88% of column, nav sticky and highlighting,
no mobile overflow, all three themes and both modes re-render.

Updated **2026-09-03** (**District Energy Explorer** — new tool shipped:
`districtenergy.html` + `Python/district_energy_etl.py` + `districtenergy_json/`
+ [docs/DISTRICT_ENERGY.md](../DISTRICT_ENERGY.md). Trigger: user asked for a
district energy page covering definitions (generations, single/double pipe,
fuels, equipment), the Simon Fraser dataset, project news and any other usable
stats.

The dataset turned out to be **CEEDC**'s (Canadian Energy and Emissions Data
Centre, SFU, funded by CanmetENERGY-Ottawa) Innovative Energy Facilities
database. `sfu.ca/ceedc/databases.html` only embeds a Tableau dashboard — the
actual **public download links are inside the rendered viz**
(`CEEDC_IEF_district energy.xlsx`, 254 systems; `CEEDC_IEF_public.xlsx`, 3,644
IEF facilities; plus the `.twbx`). Licensing: CEEDC states no terms anywhere
(their `contact/terms-conditions.html` 404s); user confirmed he works with
people at CEEDC, no problem using it, **reference the source** — done in the
header badge, footer, both methodologies and the sources panel.

**Three findings shaped the build.** (1) *The public file does not reproduce the
published report's totals* — respondent-confidential values were withheld, so
file totals come out lower on a smaller n (steam capacity 3,757 MW n=50 vs
3,990 MW n=57; steam production 4.05M vs 5.13M MWh). Both are correct; the
pipeline **computes** the delta into `meta.json` rather than asserting it, the
page shows it as a table in Advanced, and report figures vs file figures are
never mixed. (2) *Coverage is far thinner than "238 systems" implies* — 38 of
238 completed the 2023 survey (21%), and **90 operating systems report zero
quantitative fields**; `year_reported` runs 2014–2023 per row (82 rows are
2017), so "the 2023 inventory" is a decade of snapshots. Both are charted as
first-class content in §06 rather than buried in a caveat. (3) *IEA generation
classification is possible but only for n=26* — `de_hw_supply` is populated for
27 systems spanning 8 °C to 200 °C.

Generation methodology decided explicitly with the user: use the **IEA DHC
Feb-2024** ladder (1G steam by carrier · 2G >100 °C · 3G 70–100 °C · 4G ≤70 °C),
follow IEA's own recommendation **against the term "5G"** in favour of *thermal
source network* as a 4G subclass, and **do not** inflate n by inferring 1G from
the steam flag — that conflates "uses steam" with "is a 1G network" and
mislabels hybrids. So the ladder shows n=26 (2G 5, 3G 17, 4G 4, one TSN: UBC
Okanagan at 8 °C supply) with an explicit "illustrative, not representative"
callout, and the 94 steam systems are reported separately as 1G-by-definition.
Two hot-water supply temperatures ≥150 °C (Confederation Heights 175 °C, Cape
Breton University 200 °C) are almost certainly steam values in the wrong field —
kept, ringed on the chart, and flagged in `meta.json`, not dropped.

Map: all 254 systems have source coordinates, so the page plots them on a
**Lambert conformal conic** (49°N/77°N, −96°) against province outlines unioned
from the repo's own `geo_json/` — with Yukon reprojected from
`lfsa000b21a_e.json` via `canada_boundary.py`'s inverse-Lambert, imported rather
than copied, since `geo_json/` still has no YT file. User chose to include the
**full IEF superset as a context layer** — 3,390 non-district-energy facilities
drawn behind the district energy points, Advanced mode only.

Nice accident worth keeping: the inventory records **Confederation Heights** as
a 175 °C hot-water system, and Confederation Heights is one of the four energy
centres in the **NCR DES**, which launched 2026-06-23 as a $3.4B steam→
low-temperature-hot-water conversion. The data's staleness demonstrates itself.

Verified live at localhost:8123 — no console errors, all 11 charts paint, 254
map points, LCC projection sanity-checked by east/west and north/south ordering
of known cities, filters/search/sort/detail-panel all exercised, and all three
themes plus both detail modes re-render. Previous entry below.

Updated **2026-09-03** (**Grid Dashboard** — deep-history section added: six new
charts (generation mix by fuel, capacity factor by fuel, demand, HOEP wholesale
price, intertie imports/exports, Global Adjustment) covering years of real IESO/
AESO history rather than the page's existing recent/live layer (last 24h + ~12mo).
Trigger: user wanted "a lot more detail about generation type and potential usage
(% of capacity)" and, told the first capacity-data source found (`GenOutputCapability`,
~90 days retained) didn't look complete, asked to look deeper — that pushback led to
finding `GenOutputCapabilityMonth` (per-generator hourly Output+Capability back to
2019-05, no fuel-level pre-aggregation, so `Python/grid_history_etl.py` does the
fuel rollup) and, browsing the full IESO reports directory, five more usable sources
(`GenOutputbyFuelMonthly`, `Demand`, `PriceHOEPAverage`, `IntertieScheduleFlowYear`,
`GlobalAdjustment`) discovered simply by reading `reports-public.ieso.ca/public/`'s
own directory listing, not documented anywhere else.

Each chart's history starts wherever its own source's real archive starts, stated
plainly rather than padded to match the others: ON generation mix from 2015-01
(`GenOutputbyFuelMonthly`, a year earlier than the hourly report the live layer
uses), capacity from 2019-05, demand/HOEP from 2002-05, interties from 2018-01.
Global Adjustment is the one exception worth flagging on its own: its endpoint
retains only a rolling ~13-14 month window with no yearly archive at all — checked
live twice (the user pushed back once on "no deeper history exists," asking to look
harder at the parent directory; the second check confirmed the same limit, just via
the correct per-month files instead of one wrongly-assumed rolling document) — so
it ships as a short trailing-window chart, explicitly not part of the same historical
array as the other five, so the page can't accidentally imply years of GA history
that don't exist at the source.

One live bug caught before shipping: the first parse of `GlobalAdjustment` assumed
its un-suffixed `PUB_GlobalAdjustment.xml` was a multi-month rolling document (it
looked that way from one sample fetch) — it's actually just the *current* month,
and the ~13 "months" seen in the directory listing are 13 separate per-month files.
Produced 1 GA month instead of 14 until caught by checking the output row count
against the directory listing rather than assuming the parse matched the source.

Capacity-factor methodology required a real decision, not a rename: Ontario's
`GenOutputCapabilityMonth` gives dispatchable fuels (GAS/HYDRO/NUCLEAR/BIOFUEL) a
registered `Capability` figure, but WIND/SOLAR have no such row — only `Available
Capacity`, IESO's own weather-adjusted forecast of what those assets could produce
that hour. So ON's wind/solar capacity-factor answers "share of available wind/sun
actually used" (typically high), not "share of nameplate capacity ran" (typically
low) — a different question from every other fuel on the same chart, stated on the
page rather than blurred together. Checked live whether Alberta's AESO data has the
same split before assuming it did: it doesn't — `Maximum Capability` is a fixed,
nameplate-like figure per asset for every fuel including wind (confirmed constant
across ~4,300 hourly readings for a sample wind asset), so AB's wind/solar
capacity-factor and ON's aren't directly comparable without accounting for that.

Shipped as a new manual/occasional script (`Python/grid_history_etl.py`, not on the
weekly Action — ~120MB of IESO capacity CSVs cache to `HeatPump/data/raw/
ieso_history/` on first run) rather than growing `grid_etl.py`, since the two have
different fetch volumes and cadences. Outputs `grid_json/grid_{on,ab}_history.json`
(80.9 KB / 33.6 KB, well under the 300KB budget). `grid.html` gained six new chart
sections plus two new generic chart-engine functions (`monthStackedShare`,
`monthLineChart` — month-indexed, arbitrary row count, `monthLineChart` supports
negative values for intertie net-flow and the occasional negative GA rate) built
alongside the existing hour-indexed ones rather than replacing them, since the
recent/live layer still needs its fixed 1-24-hour axis. Verified live via a local
static server: all six charts render with real data, ON/AB toggle correctly hides
the four ON-only sections (demand/HOEP/intertie/GA) for Alberta, Simple/Advanced
toggle correctly gates the intertie section, zero console errors after fixing one
bug caught in testing (chart methods referenced `g.fuels`/`g.sources` when the
payload actually nests those under `g.meta`). See [docs/GRID.md](../GRID.md) for
the full source-to-chart mapping.)

Prior update **2026-09-02** (**Permits Explorer** — new page `permits.html`, splitting
the municipal permit data out of the Construction Tracker. The trigger was a
usability problem that turned out to be a data problem: "Inside one city" was
`data-mode="advanced"` *and* filtered to cities matching the selected geography,
so nine cities' permit desks rendered as nothing at all on a Canada or provincial
view, and what did render was a summary — one line, an all-time top-12 list, a
top-15 name table.

New `Python/permits_detail_etl.py` (imports its transport/paging helpers from
`municipal_permits_etl.py` rather than re-implementing nine portal integrations;
that script is unmodified and stays the single producer of the processing /
build-time / unit-economics / quality panels, which the new page reads from
`municipal.json`). Adds full per-city history, category×year matrices, a
0.004° density grid, a 120-deep filer list, and Toronto's two interval panels.

**Five data-quality finds, each of which would have shipped a wrong chart:**
(1) **CKAN silently truncates `datastore_search_sql` at 32,000 rows** — Montreal's
grid covered 60,394 of 540,855 geocoded permits, an 89% loss with no error and a
map that looked complete; now paged and *reconciled against the source count*,
raising on mismatch. (2) **Toronto's pre-2017 rows are a survivorship sample**,
not history — only permits still open when the dataset was cut, rising smoothly
94 (1990) → 33,017 (2016) → 45,431 (2017); floored at 2017-01 with the 173,236
excluded permits disclosed and still counted in totals, and a `check_leading_ramp()`
guard now screens every city on every run. (3) **The current month is always
partial** — Vancouver's showed 14 against a ~330 norm, reading as a collapse;
dropped, with the record labelled as ending at the last complete month.
(4) **Vancouver's `propertyuse` is multi-valued**, producing 153 combination
pseudo-categories; first-listed use taken as primary so column totals still
equal the permit count, with the limit stated on the card. (5) **The issue-date
gate was dropping 66,481 rows silently** — every series is keyed on that date,
and Toronto (45,652, 8.0%), Calgary (18,340, 3.7%), Halifax (2,478, 13.2%) and
Ottawa (11) publish permits without one. Now counted per city, printed by the
run, and named on each card and on the roster, per the repo's own
never-silently-drop rule.

Also corrected two claims in `docs/CONSTRUCTION.md` that live checks disproved:
Toronto *does* have a `BUILDER_NAME` field (2.2% populated, mostly individuals —
so still no concentration panel, but the field exists), and Montreal's record
starts **1990**, not 1997. `construction.html` keeps its summary cards, drops the
advanced-only gate on that section, and always shows a cross-reference card.
`permits_json/` (~4.9 MB, 9 cities) is gitignored on `main`, added to `deploy.sh` and to the monthly `construction-refresh.yml` workflow.)

Previously **2026-09-02** (**Heat Pump Explorer** — heating-curve refresh for three
of the 9 live `hp_cell_curves.json` cells, prompted by new manufacturer spec
sheets added to `data/raw/spec_sheets/NewSelection/`. `high_<18k` (Fujitsu
AOUG15LZAH1) and `mid_18-30k`/`mid_30-42k` (GREE GUD36W/A-D(U)) already had
real datasheet heating curves wired into `build_cell_curves.py` from earlier
work — the generated JSON had just drifted 28 minutes stale against its own
source script, fixed with a rebuild, no code change needed. `low_18-30k`
(Tosot TUD24W2/D-D(U)) was a genuine gap: its 3-point heating transcription is
now a full 17-point curve (5–75°F), and it gains a real 23-point cooling curve
it previously lacked entirely — both digitized from
`TOSOT_TUD24W2DDU_Specification_Sheet.pdf`'s extended-ratings tables (read via
rendered PNG pages, not `pdftotext`, which badly mangles this table's
multi-line cells). Also added the Fujitsu AOUG15LZAH1/ASUG15LZAS real cooling
extended-ratings table to `heatpumpAC.html` as a sourcing/verification
display — its 95°F rated point (COP 4.09) exactly matches NEEP's
independently republished figure for the same AHRI certificate. Published:
code + doc changes to `main` ([f3d29de](https://github.com/OttawaVisuals/Energy/commit/f3d29de)),
regenerated `hp_cell_curves.json` to `gh-pages` via the incremental-update
path (only that one file touched). See
[HeatPump/METHODOLOGY.md](../../HeatPump/METHODOLOGY.md) "`hp_cell_curves.json`
heating refresh, and Tosot 24k upgraded to a full curve".)

Same-day follow-up **2026-09-02** (**Heat Pump Explorer** — `low_<18k` swapped
from Cooper & Hunter CH-12SPH-230VO to **GE Appliances ASH112PRDWA**, the
first of three cells found to have no cooling curve at all (the other two,
`mid_<18k` LG and `high_18-30k` Moovair, remain open). Queried
`hp_units_joined.csv`/`hp_buckets.csv` — the real ERS install-count data —
for plausible alternates in each of the three gaps before asking Simon to
go spec-sheet hunting, rather than guessing candidates. Simon found and
added GE's Altitude Series submittal (`data/raw/AC/`), covering the exact
model already flagged as a lead. This is a **swap, not a supplement**: GE
and Cooper & Hunter are different physical hardware, so the decision (GE
is ~7x more ERS-representative, w=846 vs. 123, and has richer data on
both heating and cooling) was put to Simon explicitly rather than assumed,
since it changes which real-world unit the cell claims to represent. One
thing flagged, not hidden: the datasheet's own max heating capacity at
47°F is 1.67x the AHRI-certified rated capacity used for normalization —
recorded in the cell's own `flags` array, the same review-not-reject
convention `build_unit_curves.py` already uses for high ratios. Published
to `gh-pages` (regenerated `hp_cell_curves.json` only). See
[HeatPump/METHODOLOGY.md](../../HeatPump/METHODOLOGY.md) "`low_<18k` swapped to
GE Appliances ASH112PRDWA".)

Prior update **2026-09-01** (**Construction Tracker** — added Calgary to the "Inside
one city" municipal-permits card, after re-evaluating the earlier "two cities,
deliberately" call against Ottawa, Montreal and Edmonton. Calgary (Socrata SoQL)
cleared the bar the other three didn't: a real permit-status field, a clean cost
field (`estprojectcost` ~92-95% populated since 2016, no Toronto-style
placeholder corruption), dwelling units, full community-level geography, and
daily refresh with cheap server-side aggregation. Its city boundary is also
unusually close to its CMA — ≈88% of the Calgary CMA's population per the 2021
Census, versus ≈24-28% for Vancouver and Toronto — so its cross-check line
tracks the metro series far more closely, though the card still states the
live ratio rather than assuming it. Montreal (CKAN, `datastore_search_sql`
works) was ruled out for now: no cost or status field on individual permit
rows, cost only exists pre-aggregated by year/borough, and Lachine +
Saint-Léonard are currently missing from an in-progress system migration.
Edmonton (Socrata) was ruled out for having several overlapping/redundant
permit datasets to reconcile first and no status or postal/ward field. Ottawa
was ruled out outright: the earlier "reachable via ArcGIS" note in
`Python/municipal_permits_etl.py`'s docstring was **wrong** — there is no
ArcGIS feature layer, only ~10+ separate annual `.xlsx` bulk-download
workbooks with no API and no server-side aggregation. One live bug caught
before shipping: Socrata sorts `NULL` as the *largest* value under
`ORDER BY ... DESC`, so an unordered `$limit`-bounded pull silently dropped
Calgary's single largest community by permit value (Downtown Commercial Core,
$9.1B) before the fix — sort by parsed value client-side over the full
distinct-value count (317 communities), never trust the API's own order when
nulls are present. See [docs/CONSTRUCTION.md](../CONSTRUCTION.md) and
`Python/municipal_permits_etl.py`'s module docstring for the full writeup.

Same day, second pass: **two new Vancouver-only panels** in "Inside one city",
because Vancouver's schema (unlike Toronto's or Calgary's) carries a
per-permit elapsed-days field and a fully-populated applicant field. **Time to
get a permit** shows median days from permit-number assignment to issuance —
by work type (new buildings and demolitions take months; additions/temporary
structures move in weeks) and by year issued. Median, not mean: the
distribution is right-skewed by large projects, and the mean runs 40-70 days
higher. **Applicant/contractor concentration** shows who files and who builds
the most permits, thresholded to 20+ permits: 420 of 11,155 distinct
applicants (3.8%) clear that bar and account for 48.9% of every permit issued;
311 of 4,363 named contractors (7.1%) clear it and cover 56.9% of permits that
name one (`buildingcontractor` is populated on only ~62% of rows — often not
yet chosen at issuance). The 20-permit threshold is a deliberate editorial
choice, not a legal one: `applicant` is "often the design professional or
their firm" per the field's own description, and no private homeowner
personally files dozens of permits, so the threshold keeps the published list
to genuine repeat filers rather than naming an individual over a one-off
renovation. Calgary and Edmonton have equivalent applicant/contractor fields
and could support this later; Toronto and Montreal do not.

Same day, third pass: **Calgary gets four more panels**, since its schema
turned out to carry everything Vancouver's does plus a `completeddate` and a
`totalsqft` field Vancouver lacks. **Time to get a permit** and
**applicant/contractor concentration** reuse Vancouver's exact panels and
20-permit threshold, with lower field coverage stated on the card (applicant
~66%, contractor ~60%, versus Vancouver's ~100%/~62%). Two are new: **time to
build** (issuance to the permit's completed date — an administrative closure
date, not necessarily physical completion, but the best available proxy) and
**$/unit, $/sqft and average unit size** for residential new-construction
permits with dwelling units — `totalsqft` is recorded on 0% of non-residential
rows and only ~38% of residential rows dataset-wide, but checked live within
that exact scope (residential + new + units>0) it is ~91% populated, so it's
usable there even though it isn't usable dataset-wide. One bug caught before
shipping: Calgary's dataset runs back to 1999, not 2017 like Vancouver's —
its areas/work/concentration/processing queries were unfiltered, so a card
that says "since 2017" everywhere else was silently pulling in 27 years of
history for Calgary alone. Now explicitly floored to 2017, mirroring
Toronto's existing `d >= FLOOR` filter. See
[docs/CONSTRUCTION.md](../CONSTRUCTION.md) for the full writeup.)

Same day, fourth pass: **Edmonton added as a fourth city**, reversing this
same day's own "ruled out" call above after the user pointed at the specific
dataset (`24uj-dj8v`, "General Building Permits") and it was re-checked live
rather than trusted from memory. What actually changed the verdict: this
dataset is explicitly labelled the city's **"Primary Dataset or View"** —
deduplicated, verified for accuracy, daily updates, clean history back to
2009 — which resolves the "several overlapping/redundant datasets" reason it
was excluded earlier that same day. Two real limits confirmed live, not
assumed: **no concentration panel** — Edmonton's own dataset description
states applicant/contractor names were deliberately excluded as a privacy
measure (a private individual's name, and by extension address, would
otherwise become searchable), which is the city making the right call, not a
gap to route around — and **no processing-time panel** — the portal's UI
mislabels its own columns (the one displayed as "PERMIT_DATE" is actually the
API's `issue_date`; "REPORT_PERMIT_DATE" is actually `permit_date`), and
checked live the two are identical on every one of 143,693 rows since 2017,
so there is no application-to-issuance interval to measure at all, unlike
Vancouver and Calgary. It does get Calgary's other two panels — **time to
build** (permit date to `occupancy_granted_date`) and **$/unit, $/sqft,
average unit size** for residential new construction (99% floor-area
coverage in that exact scope) — but build time carries a real coverage
caveat the card states plainly: Edmonton only began systematically recording
occupancy dates for residential permits finalized 2022-01-01 forward
(non-residential: 2024-01-01), so only 22,543 of 45,374 residential-new
permits since 2017 have one. One implementation snag: `occupancy_granted_date`
is stored as TEXT rather than a proper `calendar_date`, so Socrata's
`date_diff_d` (which works fine for Calgary) 400s on it — those ~22.5k rows
are pulled raw and diffed client-side in Python instead. Also caught and
fixed a labelling bug before shipping: the shared "Time to build" panel
originally hardcoded "by work category" in its title and note text, correct
for Calgary but wrong for Edmonton, whose `by_type` breakdown is actually
grouped by **building type** (Calgary's own `work_type` is constant
"New" within the residential-new scope, so building type is the informative
dimension instead) — both cities' build-time payloads now carry an explicit
`group_label` the page reads rather than assuming Calgary's wording fits
everywhere. A second fix: the areas-card undercount note was hardcoded to
Toronto's specific "placeholder text" wording; now reads each city's own
`quality.note` instead, so Edmonton's genuinely-different reason (74.8% cost
coverage, blank rather than corrupted) displays correctly. Verified live via
a local static server across all four cities: zero console errors, Edmonton's
processing/concentration cards correctly hidden, build-time/unit-economics
cards correctly shown with accurate per-city labels. See
[docs/CONSTRUCTION.md](../CONSTRUCTION.md) for the full writeup.)

Same day, fifth pass: **Mississauga added as a fifth city**, on the exact
schema the user described a session earlier — that field list (STATUS,
FILE_TYPE, BLDG_TYPE, STOREYS, EST_CON_VALUE, RES_UNITS, coordinates,
application/issue/completion dates) had been paired with Edmonton by
mistake; it's Mississauga's actual ArcGIS FeatureServer schema, confirmed
live once the user supplied the real dataset link. It's the richest schema
of any city here — a real STATUS field, three genuinely distinct dates
(only 488 of 34,615 rows share an application and issue date, unlike
Edmonton's identical pair) — so it's the only city with both a
processing-time panel and a build-time panel; no concentration panel, since
this schema never had an applicant/contractor field at all. The bigger
change: **Mississauga is not its own StatCan CMA** — it's part of the
Toronto CMA — so it can't be a standalone selectable geo without every
StatCan-driven section of the page (KPIs, pipeline, dwelling types, ...)
having nothing to show for a "Mississauga" geo that doesn't exist in
StatCan's tables. Asked the user how to handle this rather than guessing;
they chose nesting it under the Toronto CMA view over a standalone section.
`renderMunicipal()` was refactored from one-city-per-geo to
possibly-multiple-cities-per-geo: it now matches every city whose own key
*or* `cma` field equals the selected geo, generates a full card block per
match (`muniCityBlockHTML()`, ids suffixed by city key), and runs the
existing per-city render logic (`renderOneMuniCity()`) against each —
selecting Toronto now shows both the City of Toronto's card and the City of
Mississauga's card together. Two data-quality problems caught live before
shipping, both in the unit-economics panel. **(1)** `APPL_AREA` is recorded
in **square metres**, per its own field description — every other city's
floor-area field on this page is sqft, and treating it the same way
produced a physically impossible ~100 sqft "average unit size" and
$2,000+/sqft. **(2)** Scoping to every RESIDENTIAL permit with units added
(no further filter) mixes new subdivisions with ALTERATION/ADDITION permits
that merely add a secondary suite; restricting to `SCOPE = 'NEW BUILDING'`
alongside the unit fix brought $/sqft down to a plausible $223-253 for
2018-2023. The resulting 2024-2026 jump to a $2.7M+ median $/unit was
checked row-by-row rather than assumed away: a real run of ~$7-10M custom
detached-home permits (990-1,143 sqm each, individually verified), not an
error — with only ~140-190 qualifying permits a year, a handful of genuine
luxury builds can swing the median, and the card's note says so. Unit
economics also switched from a sum(cost)/sum(units) aggregate to the
median of each permit's own ratio, after checking Calgary's equivalent
distribution was tame enough (median $285K vs p90 $439K) to keep its
existing simpler aggregate — this is a Mississauga-data problem, not a
reason to change the general method everywhere. Verified live across all
five cities: zero console errors, Toronto view renders both cities' full
card sets, Ontario (a province, no CMA match) correctly hides the section
entirely. See [docs/CONSTRUCTION.md](../CONSTRUCTION.md) for the full
writeup.)

Same day, sixth pass: **Ottawa added as a sixth city — the only one with no
API at all.** An earlier evaluation (this same session, earlier today) had
ruled Ottawa out entirely, on record in this file and in the module
docstring. Re-checked live anyway, on the reasoning that the Edmonton
rejection earlier in this same session had *also* turned out to be wrong
once actually re-verified rather than trusted from memory — and this one
was too, partially: there is genuinely no API (confirmed live: 15 annual
XLSX workbooks, `item.type == "Microsoft Excel"`, no queryable `url` on any
of them), but the underlying data itself is rich, not the "just bulk
downloads" dead end the old rejection implied. Discovered live from
open.ottawa.ca's DCAT feed (not a hardcoded item-id list) rather than
scraping the catalog page, so a newly published year is picked up on the
next run automatically. Real per-permit **contractor** names (55.7% of
rows; the rest are `CONTRACTOR UNKNOWN`/`***CONTRACTOR***` placeholders the
city itself substitutes when the contractor is the property owner) support
a genuine concentration panel — no applicant field exists in this schema at
all, so only half of that card's usual pair renders. The concentration
card's two halves (applicants/contractors) were previously assumed to
always come as a pair; fixed to show or hide each independently, and gave
the contractor note a per-city `coverage_reason` field instead of Vancouver/
Calgary's hardcoded "not yet chosen at issuance" wording, which would have
been wrong for Ottawa's real reason (privacy redaction, not timing). No
processing-time or build-time panel: only one date (issuance) exists in
this data.

Two schema eras exist, detected **per sheet**, not assumed by year: 2011-
2025 files carry `CONTRACTOR`/`APPL. TYPE` columns and area already in
square feet; the current in-progress 2026 file drops both and reports area
in square metres (converted, same SQM_TO_SQFT lesson as Mississauga). A
live-caught bug reshaped the whole parsing strategy: the first working
version picked "the" full-year detail sheet per file by name priority
(`Sheet1`/`Details`/`Detail`/`Permits`), and it broke silently on the
2024-2025 combined workbook — its named "Permits" rollup sheet turned out
to be **stale**, covering only Jan-Aug 2024, while Sep 2024 through Dec
2025 existed only in that file's monthly sheets, which the priority-pick
logic was skipping as presumed-redundant. Caught by cross-checking the
output's monthly series and finding 2025 almost entirely empty. Fixed by
reading and parsing *every* sheet in every file unconditionally instead of
picking one — a pivot "Summary" sheet, or any sheet with no real per-permit
rows, correctly parses to nothing on its own (there's no cell reading
exactly `WARD` to build a header from), so concatenating everything and
de-duplicating by permit number is robust to whichever sheet(s) in a given
file actually hold the data, without needing to know in advance. A second
finding shaped a caveat rather than the logic: checked live, a large share
of the declared `VALUE` field for residential permits clusters tightly on a
handful of near-identical $/sqft rates (hundreds of permits within cents of
$167.22/sqft or $185.87/sqft in a single year — not seen on office/retail/
institutional permits in the same file), consistent with a standard
municipal fee-assessment schedule rather than each builder's independently
reported project cost. Rather than strip or "correct" it (no reliable way
to separate schedule-driven from real declared values row by row), the
unit-economics scope note says so plainly: $/sqft here likely tracks
Ottawa's own rate table more than the real market, and $/unit inherits the
same caveat since it depends on the same field. Verified live across all
six cities: zero console errors, Ottawa's applicants panel correctly
hidden while contractors renders, unit-economics and areas/work/use panels
populated and plausible. See [docs/CONSTRUCTION.md](../CONSTRUCTION.md)
and `Python/municipal_permits_etl.py`'s module docstring for the full
writeup.)

Same day, seventh pass: **Montreal added as a seventh city**, this time on
a field list the user supplied directly from `donnees.montreal.ca` (not a
memory mix-up like Mississauga's fields were) — CKAN `datastore_search_sql`,
server-side aggregation over 558,874 rows since 1997, the largest dataset
of any city here. Real signal for a processing-time panel (only 27%
same-day, zero negative-day rows, unlike Edmonton's identical-date dead
end), computed entirely server-side via `percentile_cont` for the median —
the endpoint blocks the `CAST` function outright ("Not authorized to call
function CAST") but allows PostgreSQL's `::type` shorthand, so no client-
side date-diffing was needed at all, a first for this card's processing-
time panels. **No cost field anywhere in this resource's schema**, matching
an earlier evaluation's finding, re-confirmed live rather than assumed
still true — so areas and work panels are ranked and labelled by permit
count, not dollar value, the only city on this page where that's true.
Added a `"value_basis": "count"` flag the page reads to switch the areas
panel's title/format, rather than hardcoding a dollar assumption across
every city as the code had done up to now. No concentration panel (no
contractor/applicant field), no build-time or unit-economics panel (no
completion date, no cost).

The other half of that earlier evaluation — Lachine and Saint-Léonard
boroughs excluded over an in-progress system migration — turned out to be
**stale**, the same pattern as Ottawa's rejection the pass before it: the
dataset's own methodology page still says their data "n'est pas disponible
actuellement", but checked live, both boroughs have permits dated exactly
as recently (2026-08-24) as an actively-updated borough like Le
Plateau-Mont-Royal. The migration evidently finished and nobody updated the
caveat text; both boroughs are included here. One data-quality note carried
into the docstring rather than silently worked around:
`description_type_batiment` carries real casing duplicates across boroughs
(`"Commercial"`/`"commercial"`/`"Commerce"` all appear as separate values,
since each borough's service counter enters data somewhat independently,
per the dataset's own methodology text) — normalized to uppercase for
grouping rather than picking one casing arbitrarily. Also used this pass to
fill in two gaps in the module docstring's top-level city roster and
per-city SOURCES list that Ottawa's own addition had left behind — its
SOURCES entry and full seven-city count were missing, added now alongside
Montreal's. Verified live across all seven cities plus Quebec (a province,
no CMA match): zero console errors, Montreal's areas panel renders as
"Permits by borough" in plain counts rather than "$M", processing panel
populated, concentration/build-time/econ correctly absent. See
[docs/CONSTRUCTION.md](../CONSTRUCTION.md) and
`Python/municipal_permits_etl.py`'s module docstring for the full writeup.)

Same day, eighth pass: **Halifax added as an eighth city**, again on a field
list the user supplied directly from the source
(`data-hrm.hub.arcgis.com`). This turned out to be the cleanest dataset of
any city built this session: a plain Esri TABLE (no geometry at all —
`Community` is the only geography, unlike every other city here, which all
have at least lat/long), 18,817 rows since 2020-12, small enough to page
raw like Mississauga. `Estimated_Project_Value` is populated on 99.3% of
rows with none of Ottawa's fee-schedule clustering or Mississauga's need
for a scope filter to fix physically-impossible figures — the cleanest cost
field found across all eight cities. `Net_New_Units` is pre-computed and
100% populated, so unlike Mississauga's RES_UNITS or Calgary's
housingunits, no derivation was needed. A genuine three-date chain
(submission/issuance/completed, zero negative-day rows on either interval,
checked live) gives Halifax both a processing-time and a build-time panel
on top of a real unit-economics table — Mississauga's combination, but
built on materially cleaner underlying data, so unlike every other city's
unit-economics panel this session, this one needed no data-quality caveat
in its scope note.

`Occupancy_Type = 'Residential Use'` was used to scope unit economics
instead of `Type_of_Structure` alone after checking live and finding a
permit with `Type_of_Structure = 'Dwelling - Single Detached'` and
`Occupancy_Type = 'Garage'` — an accessory structure on a residential lot,
not a home, which the occupancy field correctly excludes and the structure
field alone would not have. `Building_Footprint_Area` turned out to be in
square metres, the same unit-mixing trap hit on Mississauga and Ottawa's
2026 file — caught the same way, by checking sample rows' magnitudes
against known real building sizes before trusting the field, not after.
The user also flagged `Most_Recent_Inspection`/`Inspection_Outcome` as
worth checking for a richer external dataset; checked live and it's just
this same permit's own current inspection stage/result, no external
inspections table found — not built into a panel, since a status snapshot
doesn't trend the way a date interval or dollar figure does, and forcing
one would manufacture insight the data doesn't support. No concentration
panel: no applicant/contractor field exists in this schema at all.

One geography note worth keeping: Halifax Regional Municipality's boundary
is unusually close to its full CMA (the amalgamated former cities of
Halifax and Dartmouth plus surrounding county), so its cross-check line
should track the metro figures elsewhere on the page far more closely than
most cities here — closer to Calgary's ≈88%-of-CMA case than to
Vancouver's or Toronto's fraction-of-CMA case. Verified live across all
eight cities plus Nova Scotia (a province, no CMA match): zero console
errors, Halifax's areas panel correctly dollar-ranked (unlike Montreal's
count-only panel from the pass before it), processing/build-time/econ
panels all populated, concentration correctly absent. See
[docs/CONSTRUCTION.md](../CONSTRUCTION.md) and
`Python/municipal_permits_etl.py`'s module docstring for the full writeup.)

Same day, ninth pass: **Winnipeg added as a ninth city**, again on a field
list the user supplied directly from the source
(`data.winnipeg.ca/.../it4w-cpf4`). This is the last of the eight CMAs this
page tracks to get a matching city-level permit desk — Montreal was passed
over in an earlier evaluation and added anyway earlier this same day, so
Mississauga (inside the Toronto CMA) is now the only city here without its
own CMA. Socrata SoQL, server-side aggregation like Calgary, 162,558 rows
since 2010 — the deepest history of any city here besides Montreal.

**No cost field at all**, disclosed plainly in the dataset's own
description ("containing most information about the permit WITH THE
EXCEPTION OF declared construction value"), matching it to a separate
aggregate dataset (by year, neighbourhood and permit type; single-permit
cells have their value stripped for privacy and rolled into a "WINNIPEG
OMITTED CONSTRUCTION VALUE" bucket) with no permit-level key to join back
to individual rows — same reasoning as Montreal not using its own separate
stats file, so areas/work/use panels here are ranked by permit count, the
second city on this page where that's true. What's unusually clean instead:
`applicant_business_name` carries real, unredacted business names (Qualico
Developments, A&S Homes, Randall Homes, Kensington Homes, all genuine
Winnipeg builders) with none of Ottawa's placeholder-redaction pattern
(`CONTRACTOR UNKNOWN`/`***CONTRACTOR***`) — checked live, the only
non-name value found was a genuine blank, so the concentration panel here
needed no placeholder-string filtering at all, unlike every other city
with one. A genuine three-date chain (application received/issued/final,
100%/100%/91.6% populated, only 3 and 30 negative-day rows respectively out
of 162,558) gives both a processing-time and a build-time panel, computed
entirely server-side via SoQL's `median()` and `date_diff_d()` — the same
mechanism Calgary already used, so no new query pattern was needed.

One caveat disclosed on the dataset's own page, not found by inspecting the
data itself: the city revised its dwelling-unit counting methodology and
states plainly that "data before November 14, 2022 has not been updated"
to match, so `dwelling_units_created` before and after that date may not be
perfectly comparable. Stated in the card's quality note rather than
silently plotted as one continuous series implying full comparability.
Verified live across all nine cities plus Manitoba (a province, no CMA
match): zero console errors, Winnipeg's areas panel correctly count-ranked,
applicants panel populated with contractors correctly absent (Winnipeg has
an applicant field but no separate contractor field), processing/build-time
panels populated and plausible, unit-economics correctly absent (no cost
data). See [docs/CONSTRUCTION.md](../CONSTRUCTION.md) and
`Python/municipal_permits_etl.py`'s module docstring for the full writeup.)

Prior update **2026-08-31** (**Heat Pump Explorer** — the "potential AC" cooling
scenario, built end to end: what a home without AC would emit/cost if it got
one, and how a standard AC compares to a heat pump for cooling specifically.
**Now wired into the live page**, not just the data layer: an opt-in "Show
potential AC" toggle adds a cooling section (load-vs-temperature chart,
estimated peak/energy/balance-point KPIs, and a standard-AC-vs-selected-unit
kWh/GHG/$ comparison, with an honest "no cooling curve for this unit"
fallback for the 4 of 9 cells without one) plus matching Simple/Advanced
methodology copy stating the SEER-badge caveat in plain language. `engine.js`
gained `solveCoolingBalancePoint()` (a live, in-browser port of the Python
CDH-inversion solve, run against the actual TMY series rather than a
precomputed grid) and `simulateCooling()` (the cooling-side hourly
load→capacity→COP→kWh/GHG/$ pass, mirroring `simulate()`'s heating pass).
One chart-scaling fix during testing: a mild-summer city's design cooling
temperature sits close enough to the fixed 25°C indoor anchor (Vancouver:
25.7°C) that `UA_cool` — inversely proportional to that gap — blows up, so
the chart's hot-end axis is now capped near each city's own design cooling
temperature rather than a fixed ceiling, instead of extrapolating into a
climatically-meaningless range.

Real ERS fields did almost all the work, replacing Phase 0's assumed-SEER
calibration for the peak/energy inputs. **Peak heat loss correlates with peak
cool loss** (r=0.683, R²=0.467, n=209,272 homes pooled across 14 cities) —
`cool_peak_kW = 0.2789 × heat_peak_kW + 1.3254` — which is what removes the
need for a separate AC-sizing control. **Peak cool loss correlates with
annual cool energy** far more strongly than annual heat and cool energy
correlate with each other (r=0.778 vs. only ~0.2–0.25) — used as a
through-origin ratio, `annual_cool_kWh = 838.3 × cool_peak_kW`. Both,
plus the same CDH-inversion balance-point solve already built for real
cooling data, are folded into `build_city_house_profiles.py` as new
`cool_peak_est_kW`/`cool_energy_est_kWh`/`balance_point_Tc_est_C` columns —
populated for every heating-solved home, not gated on real cooling fields,
so a no-AC home still gets a "what would adding AC do" estimate. Along the
way, confirmed `AIRCOP` (Coefficient of performance for A/C system) is a
real, 100%-filled-among-cooling-users field the earlier cooling-energy basis
had missed, fixing an inconsistent (consumption vs. delivered) energy
comparison; and confirmed `ThermostatCooling` is a fixed 25.0°C HOT2000
constant (zero variance across 620,107 records), not an audited value.

A standard-AC baseline (Goodman GLXS4B 3-ton, `build_ac_curves.py` →
`ac_curves.json`) covers 92–99.5% of real homes across all 14 cities at
their own design temperature. Real cooling curves now exist for **5 of 8**
`hp_curves.json` heat pump models and **5 of 9** live `hp_cell_curves.json`/
`hp_tier_selection.json` cells (a separate, newer pipeline the live page
actually reads — cooling data added to one file does not reach the other).
Two vocabulary misses were caught and fixed same-day: Carrier's cooling
tables are titled "DETAILED COOLING CAPACITIES" (indexed by "condenser
entering air temperature"), and Daikin's don't say "Outdoor Ambient
Temperature" either — both were initially reported as having no cooling
data, which was wrong.

**Headline finding: SEER/SEER2 badges don't predict which unit actually uses
less electricity in a real climate.** GREE (SEER 18) and Tosot (SEER2 15.5)
both carry a higher badge than the Goodman AC (SEER2 13.8–14.5) but sit
*below* it in COP across most of the hot range once plotted against real
measured points — confirmed on three independent real units (Fujitsu
ducted, Tosot, GREE), not a one-off. Reconciled with an actual AHRI
210/240 bin-method reconstruction: the standard's published temperature
bins barely sample above 35°C (the hottest bin, 102°F, is only 0.4% of
assumed cooling hours), while a real TMY-integrated calculation is
dominated by the hottest hours near each city's own design temperature —
exactly where these curves diverge from their badges. Also caught and
fixed same-day: an early chart showing a heat pump beating the Goodman AC
below ~22°C turned out to be an artifact of flat-clamping Goodman's curve
below its published floor instead of extrapolating its own real (rising)
trend — linear-extrapolating instead puts Goodman ahead at every checked
temperature. See
[HeatPump/METHODOLOGY.md](../../HeatPump/METHODOLOGY.md) "Cooling / potential AC
scenario" and "Cooling curve library expanded, and SEER2 badges don't
predict real-TMY performance.")

Prior update **2026-08-31** (**Construction Tracker** — new **"Builder confidence"**
card: CHBA's Housing Market Index, a quarterly builder-sentiment survey (0–100
scale, 50 = neutral), national single-family and multi-family lines from
Q1 2021 to the current quarter, plus a regional tile for Ontario/BC/Prairies/
Atlantic views. Same cite-only, hand-transcribed pattern as Greener Homes and
CHBA Net Zero, added to `Python/cited_figures.json` as a new `chba_hmi` source
— `cited_figures_verify.py` needed no code change, since it already loops
generically over every source. Two findings shaped the build. **(1)** CHBA's
HMI page publishes only static chart images, no data file; a check of their
auto-generated alt text (an obvious shortcut around reading 21 quarters of
prose) found it unreliable — one chart's alt text swapped which
selling-condition category a percentage belonged to (a 46% "average"/Fair
reading mislabelled as "Good"), another mislabelled a quarter's index value
by a full year. The card is built entirely from the page's own "Key Findings"
narrative text instead, cross-checked quarter to quarter for
self-consistency. **(2)** CHBA's only regional cuts are Ontario, British
Columbia, Prairies (Alberta+Saskatchewan+Manitoba combined) and Atlantic
Canada (NB+NS+PE+NL combined) — no Quebec, no territories, no per-province
split within the two aggregate regions. An early draft labelled the regional
tile with this page's own (single-province) geo label, e.g. "Nova Scotia
single-family HMI," when the figure underneath is really the four-province
Atlantic aggregate — caught in browser verification, fixed by labelling the
tile with the actual CHBA region ("Atlantic Canada (NB+NS+PE+NL)") and adding
a note whenever a Prairies/Atlantic province is selected. Regional index
figures also only go back to 2024 Q2, since CHBA reported them as qualitative
description (not index numbers) before that quarter, and multi-family
Atlantic Canada is never reported in any quarter checked — both gaps are
shown as `null`/"not reported" rather than interpolated or omitted silently.
Verified live via a local static server across Canada/Ontario/Quebec/Nova
Scotia/Alberta/Toronto: card renders, hides its regional tile correctly for
Quebec with an explanatory note, shows "not reported" for multi-family
Atlantic, zero console errors. Pre-existing and unrelated: `chba_net_zero`'s
transcription is now stale against CHBA's live page (3 of 7 verify strings no
longer match) — flagged, not fixed, since it wasn't part of this pass. See
[docs/CONSTRUCTION.md](../CONSTRUCTION.md).)

Same-day follow-up **2026-08-31** (**Construction Tracker** — the flagged
`chba_net_zero` staleness fixed: CHBA updated the page 2026-08-28 (3,979 →
**3,982** labels, all three new labels single-detached houses; every other
figure unchanged). Re-transcribed and re-verified live. Along the way,
evaluated CHBA's other Net Zero page (chba.ca/net-zero/) at the user's
request — it embeds a Power BI report with a per-builder map/table (units,
province, city, and a **named contact with personal email and phone**, one
row per company). Declined to build against it: extracting name/contact-level
rows would cross the same line this project already held for CaGBC's project
database, more so — it's individual people's contact details, not an
aggregate. Also spent real effort trying to drive the report's custom filter
dropdown via browser automation to get *only* a per-province unit total (no
names); the slicer proved too unreliable to trust — two different automated
attempts at the same province (BC) returned two different numbers on
different tries, so nothing from that report shipped. `chba_net_zero`'s
`note` field now documents the Power BI report and why it's excluded, for
the next time this comes up.)

Prior update **2026-08-28** (**Construction Tracker** — reversal of a Tier-3 "not
built" call. Tier 3 (2026-08-27) declined to build a CaGBC LEED/Zero Carbon
count on the assumption that their project database required a sign-in and
carried a licence restriction. Both premises turned out to be wrong on closer
check: the project-search tool at `leed.cagbc.org` needs **no sign-in** and
exports its full national list, and CaGBC's actual Terms and Conditions page
plus their Member Terms & Conditions PDF — both read in full, not just
searched — say nothing about the project database, scraping, or data reuse.
The Member Terms PDF turned out to be entirely about certification-*mark*
misuse (a builder falsely claiming certification), not data. The generic
"All rights reserved" site footer is the same boilerplate on every page,
including the Privacy Policy — not a term attached to the export function.

Built a new **"Certified green buildings"** card from a manual export
(`project_profile.csv`, 10,670 rows, gitignored — no API exists, so this is a
point-in-time snapshot re-exported by hand): 9,952 LEED-family registrations
(7,541 certified) and 461 certified Zero Carbon Buildings, nationally, with a
per-province breakdown as ranked bars and a province-specific stat tile. One
data-quality finding worth keeping: "certified" means *has a certification
date*, not *has a certification level* — 152 rows carry a date but a blank
level, and every one of them is Zero Carbon (which is pass/fail and never
issues a Gold/Silver/Platinum-style level). Filtering on level would have
silently zeroed out every Zero Carbon certification. A second: one row
declares a 399,420,000 sq ft floor area (a waterfront redevelopment, clearly
a unit or entry error) — excluded from the floor-area sum via a 10M sq ft
plausibility gate, counted and reported, never silently dropped.

Published as **aggregates only** — province/program/year counts and a floor-
area sum, never a project name or address — deliberately more conservative
than the licence question alone required, because a compiled list of names
and addresses sits closer to what CaGBC actually built than any single fact
in it does. Verified in the browser on desktop and mobile across
ca/on/pe/toronto: card renders, hides its province tile correctly for Canada
(no province code to key into), and a run of the apostrophe through a
double-escaping bug (`\u2019` written literally into the page instead of
being interpreted) was caught and fixed before shipping. See
[docs/CONSTRUCTION.md](../CONSTRUCTION.md) and `Python/cagbc_leed_etl.py`'s
module docstring for the full terms-of-use walkthrough.)

Prior update **2026-08-27** (**Construction Tracker** — Tier 3, the last tier of the
data-sources expansion. Three new pipelines and one settled question.

**Inside one city** (new advanced section, Vancouver and Toronto): permit-desk
data straight from the city portals — value by neighbourhood/FSA, work-type
split, and a city-vs-metro cross-check against the StatCan CMA series. Two
cities on purpose; Calgary and Ottawa are reachable and deliberately skipped,
because four schemas is maintenance rather than insight. **Large buildings,
measured** (Ontario/Toronto only): Ontario's EWRB disclosure — median
weather-normalized energy intensity by building type for every Ontario building
over 100,000 sq ft, about half of it multifamily, which is the MURB stock the
Retrofit Explorer models from the other side. **CHBA Net Zero labels** join the
Greener Homes card as cited figures.

Four findings worth keeping. **(1)** The provincial under-construction gap is
settled: CMHC's own HMIP `ExportTable` endpoint returns *"This data series is
now archived."* for Ontario July 2026, while December 2022 returns real data
(162,813 units) and Ontario *starts* for July 2026 returns real data. So it is a
genuine CMHC discontinuation, not a StatCan publication decision — the Tier-1
hypothesis that HMIP might still carry it is disproved and the caveat stays.
**(2)** Toronto's `EST_CONST_COST` is the literal string `DO NOT UPDATE OR
DELETE THIS INFO FIELD` on ~45% of rows, so its dollar totals are an undercount
of unknown size; its counts and dwelling-unit series are sound, so the
cross-check compares Toronto on units created and Vancouver on permit value —
each city on what its data can actually support. **(3)** Toronto needs *both*
permit sets: "cleared" means closed, so alone it is badly right-censored (74
permits in the final month against ~375 two months earlier); active + cleared
gives a steady ~3,000/month. **(4)** EWRB is self-reported and published
uncleansed — 27,685 of 30,693 rows usable, with every gate counted on the card,
and the Data Quality Checker flag reported but never used as a filter because it
records that a reporter ran a tool, not that the data passed.

Deliberately **not** shipped: any CaGBC LEED or Zero Carbon count. CaGBC
publishes no running total and its project database is behind a sign-in, so
there is no figure that could be verified the way the CHBA and NRCan ones are —
getting one means asking CaGBC. The Efficiency Canada code-stringency column
proposed in Tier 2 is also still unbuilt for the same reason. `greener_homes_*`
generalised to `cited_figures_*` now that two publishers use the pattern.
Verified in the browser on desktop and mobile across ca/on/bc/toronto/vancouver:
20 charts, no console errors, no horizontal overflow, and each new card
correctly hidden where its data does not exist. See
[docs/CONSTRUCTION.md](../CONSTRUCTION.md).)

Prior update **2026-08-27** (**Construction Tracker** — Tier 2 of the data-sources
expansion, same day as Tier 1. Four additions: a **"Did it sell?"** card
(34-10-0149 absorptions vs unsold inventory, with a months-of-inventory mode)
closing the pipeline past completions; **"The cost of a building, by trade"**
(18-10-0289 BCPI by CSI division — envelope, windows/doors, HVAC, electrical,
concrete, wood — with a building-type picker); a **rental vacancy column** on
the CMA table (34-10-0127); and a **Greener Homes program card** showing grants,
per-province totals and the top-5 retrofit *measure counts*, which are directly
comparable with the ERS-derived measure counts on the Retrofit Explorer.

Three findings shaped the build. **(1)** The BCPI divisions all share one
reference period, **2023 = 100** — verified, the 2023 quarterly mean is 100.00
for composite, wood, concrete and envelope alike. A first draft re-based every
line to 2017 = 100; that was wrong and was removed, because it amplified
whichever series started lowest (wood, off a lumber-cycle trough) and read as a
claim about the trades rather than about their starting points. Plotted as
published, the interesting result is that **HVAC** has run furthest above the
all-trades average since 2023 — which bears directly on heat-pump economics.
**(2)** 34-10-0149 and 34-10-0127 are **CMA tables with no provincial members**,
so the absorptions card shows metros directly, shows the all-CMA aggregate for
Canada (labelled, since it excludes smaller centres and rural areas), and hides
itself on a provincial view rather than inventing a number. **(3)** NRCan's
Greener Homes page publishes no data file, and each province's *name follows its
numbers* in document order — a positional parser pairs them off by one and
silently mis-assigns every province. So those figures are **hand-transcribed**
into `Python/greener_homes_data.json` on `main`, and a new
`greener_homes_verify.py` asserts every one still appears verbatim on the live
page before publishing; it runs `continue-on-error` in the monthly workflow so a
newer NRCan update raises a warning instead of taking the data refresh down.

BCPI division detail ships as a **separate `construction_json/bcpi.json`**
(170.6 KB, 630 series) that the page lazy-loads, because it outweighs the whole
of context.json and only one advanced card reads it. `context.json` 160 KB →
201 KB, 320 series. Verified in the browser on desktop and mobile across
ca/on/pe/ns/toronto: absorptions correctly hidden for provinces, BCPI falling
back to the 15-CMA composite for PEI and Canada, vacancy column sorting, and the
verifier negative-tested to confirm it exits non-zero on a stale figure. See
[docs/CONSTRUCTION.md](../CONSTRUCTION.md).)

Prior update **2026-08-27** (**Construction Tracker** — Tier 1 of the data-sources
expansion. Three new StatCan series join the context ETL and two new page
sections are built on them, plus one section that needed no fetch at all.
**"What it costs"**: the old trailing-12-month investment-by-work-type chart
(2017-start, nominal-only) is replaced by the **Housing Economic Account**
(36-10-0677) — new construction vs renovations vs ownership transfer costs,
annual from **1961**, with a nominal/real toggle; and a new **renovation price
index by project** (18-10-0286) showing heat pump, furnace, windows, solar
panels and roofing against the all-projects composite. **"How green is what we
build"**: housing starts against the median EnerGuide rating of new homes
evaluated in the same province and year, read straight from the existing
`newhomes_json/` — no new pipeline. Advanced mode gains **construction job
vacancies and average offered wage** (14-10-0442) beside the employment-vs-
backlog chart, because employment alone can't separate a labour shortage from a
demand slump.

Two coverage rules drove real UI decisions rather than footnotes: 18-10-0286
publishes its 45 project types for **CMAs only** (provinces and the national
composite carry the composite alone; PEI has no member), so that card has its
own metro picker instead of following the page geography into an empty cell;
and EnerGuide covers only the evaluated share of new construction, so years
under 30 evaluations are suppressed, provinces with fewer than three usable
years are hidden outright (Quebec, which has two), and the note reports the
latest median with its sample size rather than a first-to-last delta — these
medians are not monotonic and an endpoint change would imply a trend the data
doesn't show. Also re-verified the documented provincial pipeline gap against
34-10-0136 and 34-10-0143 through 2026-07: still null for every province *and*
Canada, including the Toronto and Montréal members inside 0143. The caveat
stands. One shared-helper change: `extract_table()` takes an optional `floor`
and normalizes annual `REF_DATE` from bare `YYYY` to `YYYY-01` before the floor
comparison — without it the 1990 default trim would have silently dropped a
year of the annual cube. `context.json` 79 KB → 160 KB, 287 series. Verified in
the browser on desktop and mobile across ca/bc/qc/pe/toronto, no console errors.
See [docs/CONSTRUCTION.md](../CONSTRUCTION.md).)

Prior update **2026-08-27** (**Heat Pump Explorer** — new collapsible "The 8,760
hours behind these numbers" section, immediately before the methodology
accordion: a 16-column, row-per-hour readout of the full simulated year
(outdoor temp, load, run status, and COP/capacity/energy/GHG/cost split by
baseline/heat pump/backup), with a month filter and a full-year CSV export.
No new calculation — the heat pump's per-hour COP and capacity were already
computed inside the dispatch loop and discarded after use, now captured
into the engine's returned `hourly` object; per-hour cost reuses the
existing `buildHourlyCostSeries()` the cost chart already relies on, so the
table can't drift from it. Building it surfaced a real bug, fixed same
pass: the sticky header's tinted group-background colours were low-alpha
`rgba()` with nothing opaque behind them, so scrolled body rows showed
through the header on scroll; fixed by compositing the tint over an opaque
base in the same `background` shorthand. See `HeatPump/METHODOLOGY.md`'s
2026-08-27 "Full hourly data table" entry.)

Same-day follow-up **2026-08-27** (**Retrofit Insights** §10 reworked from user
feedback: a **building-type multi-select filter** (pills, all on by default)
now drives every chart/table in the section; the old "all cases" table became
a **project summary table** (Project, Location, Year Built, Status, Building
Type, Energy Saving, Retrofit Type, Performance Level); and a new **R-value
slopegraph** — one small chart per envelope component (attic/roof, wall,
foundation wall, each on its own R-value axis since the scales don't share
well), pre-retrofit axis on the left and post on the right, one line per
project coloured by that project's overall energy saving % — sits above a
matching **envelope-values table** (the chart's data, in table form, limited
to the ~34 cases reporting at least one envelope R-value). Hand-built inline
SVG for the slopegraph, same pattern as the choropleth map elsewhere on this
page (colours resolved from `readPalette()` and baked in at render time, so
the section re-renders on every theme change rather than relying on CSS
`var()` inside the SVG string). Filter state persists across a theme toggle.)

Same-day follow-up **2026-08-27** (**Heat Pump Explorer** — performance fix
for the new hourly table, reported live within hours of shipping: the table
was rebuilding all 8,760 rows of DOM on **every recompute** while its
section stayed open, not just once when opened, so leaving it expanded
turned every slider drag or dropdown change into a 5–10s stall. Fixed with
virtualized rendering — only the ~30–40 rows inside the scroll viewport
are ever in the DOM, via two spacer `<tr>`s sizing the rest of the
scrollbar for it; row *data* (`hdtRows`, plain JS objects) still rebuilds
in full every time, only the DOM render is windowed. Measured live on the
deployed page: table-render cost dropped from ~780ms to ~60ms, and the
added cost of having the section open during a recompute dropped from
~780ms+ to ~190ms (on top of the page's pre-existing ~440ms recompute cost
from its own chart redraws, unrelated to this feature and unchanged).
Verified against the exact reported scenario — table open, then a real UI
dropdown change (baseline fuel) — with no perceptible lag and correct
table contents. See `HeatPump/METHODOLOGY.md`'s 2026-08-27 "Full hourly
data table" entry, updated in place.)

Prior update **2026-08-25** (**Retrofit Insights** — new §10 "One house at a time":
a second, external dataset alongside the ERS-derived numbers. Scraped Retrofit
Canada's case-study library (48 self-submitted deep/net-zero home retrofits,
shared under their site's open-content terms) via new
`Python/retrofit_casestudies_scrape.py` into `retrofit_casestudies_json/_all.json`,
filtering out 7 non-residential/non-Canadian cases (documented, not silently
dropped) to 41. Shows min–median–max ranges (R-values, ACH50, EUI, GHG/energy
savings) by performance-level bucket, plus a sortable table linking out to each
source; kept deliberately separate from and never averaged with the ERS numbers
elsewhere on the page. See `docs/RETROFITS.md`'s 2026-08-25 changelog entry.)

Prior update **2026-08-24** (**Heat Pump Explorer** — Ontario grid-EF surface
temperature proxy switched from Toronto to London. Toronto's 2020–2026
weather record only reaches −22.6 °C (5 hours colder than −22 °C), so the
surface's coldest `coarse_t` bins were thin/absent and Step 5's grid-carbon
chart flatlined below −22 °C (fell through every thin-bin fallback to the
flat global-mean shape ratio). Checked against IESO's hourly generation
data first: London tracks province-wide gas output as tightly as Toronto
does (winter `corr(temp, gas MW)` = −0.420 vs −0.419; both track within
1–3 °C of Toronto at the actual top-30 gas-output hours 2020–2026) while
reaching −24.8 °C with 44 hours below −22 °C — Ottawa was also checked and
rejected as colder but a worse demand proxy (runs 5–10 °C colder than
Toronto/London at the same peak-demand hours). `ef_surface_on.json`
regenerated (`build_ef_surface.py`, `PROVINCES["ON"]` now `London`);
reconstruction validation still passes (worst per-year diff 5.2%, within
the ±10% tolerance). Separately, added cold/warm-tail **extrapolation** to
the browser engine (`extrapolateShape()` in heatpump.html) so any
temperature beyond the surface's thin-bin edge — for any province, not just
ON — gets a least-squares trend fit through the tail's 6 most extreme
sufficiently-sampled `coarse_t` bins instead of snapping to the flat global
mean; a naive 2-point edge slope was tried first and rejected as too noisy
(outermost bins have the fewest hours). `METHODOLOGY.md` "Province vs. city
temperature" and "Thin-bin fallback" sections updated with the correlation
check and the extrapolation method.)

Prior update **2026-08-21** (**Heat Pump Explorer** — four UI/methodology fixes
from user testing. (1) **Month/week zoom** added to all 7 "Full year"
charts (weather, load, equipment, energy, grid GHG, emissions, cost): a
per-chart month dropdown (day-by-day view) and week dropdown (hour-by-hour
view), independent per chart, built on a shared `sliceRange()` helper so
axis ticks and hover tooltips report the real calendar date even when
zoomed. (2) **Propane backup** added to the "Backup heat" dropdown — the
simulation engine already supported it (90% AFUE) but it wasn't selectable;
also fixed a latent `stepCurves().isFuel` bug that would have shown propane
backup as if it were electric (no switch-over line/label) had it shipped
without the check. Backup AFUE (gas 95% / oil 85% / propane 90%, fixed, not
user-adjustable) documented in the methodology under "Energy purchased" for
the first time. (3) **Two backup colors**: fossil-fuel backup (gas/oil/
propane combustion) and electric-resistance backup now render in distinct
colors (new `--backup-fossil` / `--backup-elec` tokens in
`assets/site-theme.css`, themed for light/dark/colour-blind) instead of
sharing one amber swatch, with the fuel name threaded through every legend
("Backup — propane") instead of a bare "Backup". (4) **Upstream-methane
hourly bug fixed**: the "Upstream losses" toggle's methane-equivalent adder
was only ever added to the *annual* total (`m_base_ch4`/`m_proj_ch4`), never
to the *hourly* emissions arrays (`h_base_ghg`/`h_bk_ghg`) that every
temperature/weighted/full-year chart reads — so those charts showed only
line-loss's effect on electricity when the toggle was flipped, never
methane's effect on gas, even though the annual total was already correct.
Fixed by folding each hour's methane contribution into the hourly series
too; verified live that `sum(hourly.base_ghg_kg) === base.ghg.total` exactly
(no double-count) and that toggling upstream now moves the hourly sum
(+4,428 kg/yr on a gas baseline in Ottawa). Also added the switch-over/
hard-cutoff reference lines and a green/backup-color stacked split to the
emissions "By temperature" view, matching the equipment chart's convention.
Verified live via a local static server (screenshots render blank in this
sandbox's preview pane per the known no-rAF quirk — confirmed via DOM/JS
inspection instead): engine self-test still passes, zero console errors
across all 7 charts' daily/hourly/week/month combinations.) Same-day follow-up
(**Heat Pump Explorer** — chart-readability pass, also from user testing.
**(a)** Y-axis titles shortened across every chart to a plain `<unit> <what>`
(e.g. "kg CO₂e/hr", "kWh purchased"), with the fuller explanation left to
each chart's existing note paragraph rather than crammed into the axis
label. **(b)** Every axis/label now says *which* quantity it is — "heat
needed" (load, Step 2), "heat delivered" (equipment, Step 3), or "purchased"
(electricity/fuel bought, Step 4) — so the three are never ambiguous against
each other. **(c)** Full-year day-by-day views for the three *quantity*
charts (Step 4 energy, Step 6 emissions, Step 7 cost — kWh/kg/$) now show
each day's **total**, not its mean; the three *rate* charts (Step 2 load,
Step 3 equipment, Step 5 grid intensity — kW/°C/g-per-kWh) correctly keep
the daily mean, since summing a rate isn't meaningful. New `toDailySum()`
alongside the existing `toDaily()`, selected via a `sumMode` flag on
`sliceRange()`. **(d)** Step 6's "By temperature" view was missing the
zero-heat/design/switch-off reference lines that Steps 1, 2 and 5 already
draw — it turned out a shared `drawStepRefLines()` helper already existed
(built for Step 5) and Step 6 just wasn't calling it; now it does, replacing
the equipment-style switch-over/HP-cutoff pair that didn't belong on a
weather-exposure chart. **(e)** Final numbers section tidied: the
before/after bar rows (`.beforeafter`/`.ba-row`) were each their own
independent CSS grid, so sibling rows' label columns sized to their own
text and the bars started at different x-offsets row to row — moved the
grid to the shared parent with `.ba-row{display:contents}` so all rows
share one set of column tracks. The "Annual operating cost" card also
repeated the same two dollar figures twice (once in the bar chart, again in
a text list below) — the text list is gone, the bars gained a third
"Saves/Costs" delta row (matching the emissions card's existing three-row
convention) and each bar's sub-detail (kWh/m³ breakdown) moved into a
`<small>` under its label instead. **(f)** Added a "Download one-page
summary" button (Final numbers section) that populates a dedicated
`#print-summary` block — scenario recap (every dropdown/slider's current
value, read live from the DOM), the verdict headline, the KPI tile strip,
the energy chart rasterized to a PNG via `canvas.toDataURL()`, and the
emissions/cost bars, with page CSS vars force-overridden to light-theme
values so it prints correctly regardless of the page's current theme — then
calls `window.print()`. No PDF library, no server round-trip: the browser's
own print-to-PDF is the only dependency-free option under this repo's "no
build step, no external runtime deps" rule, so that's what "download" means
here (Save as PDF in the print dialog). Verified live: all DOM content
populates correctly (selections table, 7 KPI tiles, verdict text, rasterized
chart image, both bar sets), the `@media print` rule is present and scoped
to `#print-summary`, zero console errors.) Prior pass
**2026-08-19** (**Heat Pump Explorer** — three result-affecting
defects fixed, found by an external methodology audit and each verified
against the code before acting (the same audit's three "P0" retrofit findings
were checked and rejected as false positives — already-correct behaviour it
couldn't see because the reviewer had no access to `assets/retrofits.js` or
the Python). (1) **Upstream-oil adder removed**: `buildOpts()` passed
`oilUpstreamFrac: 0.12` unconditionally, so "Upstream & grid losses: **No**"
never zeroed it, despite the page stating that switch zeroed every upstream
term; the 12% had no source anywhere in the repo and no propane equivalent.
Removed outright — option, accumulator and `upstream_oil` output field — not
merely defaulted to zero, so it cannot be silently reinstated. (2) **Fuel
constants reconciled with the retrofit pipeline**: combustion factors were
181 / 275 / 214 g CO2e/kWh against `Python/ghg_factors.py`'s
185.4 / 255.4 / 213.6 for the same fuels, each hardcoded beside its own
inconsistent energy content (gas 10.55 kWh/m³, oil 10.0 kWh/L) — and the gas
entry did not reproduce its own stated basis (1.921 ÷ 10.55 = 182.1, not
181). Factors are now *derived* from volumetric factor ÷ energy content, with
both tools reading one set of conversions, and the cost layer's separately
hardcoded oil conversion now reads the engine's exported constant. (3)
**Default grid-basis contradiction resolved**: the page (in two places) and
`HeatPump/METHODOLOGY.md` all described marginal as the default, but
`state.efBasis` has always initialised to `'average'`. Aligned docs to code
by user decision — the tool opens on hourly average, the like-for-like basis
with the studies it benchmarks against, with marginal one click away in
Advanced. Impact: an **oil-heated baseline falls ≈17%** (7.7% from the
factor, the rest from the dropped adder), taking the oil savings headline
from ~46% to **35%**; gas baseline rises ≈2.4% (savings 47→48%); propane
−0.2%. The TAF +65% methane calibration was re-checked under the new
constants and survives (+64.8% → +64.4%); an exact re-solve would give 2.152%
rather than the shipped 2.14%, deliberately left un-retuned rather than churn
every published figure for a rounding-level gain. Verified live: all 15
engine self-test vectors pass (two expected values moved with the constants),
zero console errors, oil path exercised end-to-end through the UI.) Prior
pass **2026-08-12** (**Heat Pump Explorer** — in-page methodology section
rebuilt: reordered to follow the page's own Step 1–7 sequence (was drifting
from it as sections were added over time), all "previously X, now Y" /
dated-correction narrative removed (page states only what's currently
true — the chronological history stays in `HeatPump/METHODOLOGY.md`), long
paragraphs replaced with bullets/tables, every assumption paired with its
source. Three previously-separate analyses folded into the step they
actually support: the ERS per-house balance-point derivation into Step 2
(Heat load), the AHRI/ERS tier-selection method into Step 3 (Equipment),
and the methane leakage map into Step 6 (Emissions) as part of the
upstream-methane term it backs. The three `data-method` info-button jump
anchors (`m-grid`, `m-lifecycle`, `m-methane-map`) were preserved. No
calculation changed — presentation only. Verified live: correct step
order, zero console errors, all jump links resolve.) Prior pass **2026-08-12**
(**Heat Pump Explorer** — line loss made
province-specific, replacing the flat 5%. User's original ask was to apply
ENERGY STAR's 1.83 "source-site" ratio (reasoning: IESO data is generation,
not purchase) — investigated first rather than implemented blind, since 1.83
is dominated by generation *thermal-conversion* inefficiency (already baked
into the grid EF's g/kWh figure) not delivery loss, and applying it would
have double-counted; IESO's own transmission loss is only ~2%, nowhere near
83%. The legitimate version of the concern (generation-basis EF vs.
delivered-electricity purchase) is the existing line-loss term — re-derived
with real province-specific regulator data instead of a flat Canada-wide
estimate: **ON 7.4%** (OEB's audited distributor Total Loss Factor +
IESO's own transmission loss, compounded), **AB 7.68%** and **QC 7.5%**
(both already-blended CEA/Régie de l'énergie figures) — all higher than the
old flat 5%, all dated 2002–2008 sources (best available, flagged as such).
BC/MB/NS/SK keep the 5% fallback (no province-specific source found, no
hourly grid pipeline either). Small impact on already-published benchmark
figures (+2.3–2.6% on the electricity-GHG term only, flagged in the
Phase 7 validation section rather than silently left stale). New standing
rule from this pass: flag inaccessible/unverified sources and shaky
premises before building on them (project memory
`source-access-and-assumption-transparency`).) Prior pass **2026-08-12**
(**Heat Pump Explorer** — tiered electricity pricing
removed by user request: correctly pricing the added heating load within a
tiered plan required assuming a non-heating household baseline (750 kWh/mo
ON, 25 kWh/day QC) this tool has no way to know for a real household.
Removed from `heatpump.html` (tier cost functions, baseline constants,
`tiered` plan-selector entry) and `Python/rates_etl.py` (ON no longer
collects the OEB tiered tariff; regenerated `prices_json/on.json`). Quebec
had no non-tiered plan at all (Hydro-Québec Rate D has no flat residential
option), so rather than leave Quebec's cost card broken, its plan is now
priced at Rate D's tier-2 marginal rate applied to all modelled
electricity — needs no baseline assumption, since any home with a material
electric heating load pushes daily usage past the 40 kWh/day first-tier
threshold regardless of its other draws. `rates_etl.py`'s Montreal
self-check band updated ($150–200, was $120–185) to match. Verified live:
ON shows only TOU/ULO, Quebec's cost card renders with "marginal (top-tier)
plan" and no console errors.) Prior pass **2026-08-12** (**Heat Pump
Explorer** — refrigerant charge mass
replaced with real manufacturer data: found that the spec-sheet PDFs
already on file for capacity/COP curve work (`data/raw/spec_sheets/`) also
list factory refrigerant charge — extracted 6 R-410A and 4 R-454B
data points (model, rated capacity, factory charge, all cited in
`HeatPump/reference/refrigerant_charge_datapoints.csv`) and fit a linear
`charge_kg = a + b × capacity_kW` model per refrigerant, replacing the
prior flat, unsourced 0.250 kg/kW R-410A baseline. Real units run 15–142%
higher than that baseline across the sampled capacity range, and show
smaller units carrying *more* charge per kW — a shape a flat ratio can't
express. R-32/R-290 (no manufacturer data found) still fall back to a
peer-tool ratio, now applied to the new curve's shape rather than a flat
number. Also corrected how the prior GWP sourcing pass was reported: the
primary IPCC AR6 table had returned HTTP 403 to the fetch tool and was
never actually opened, though the writeup at the time said "confirmed" —
user added the PDF to the repo directly, it was read in full, and every
GWP20/GWP100 figure already shipped matches the primary table exactly, to
the decimal. New standing rule saved to always flag inaccessible sources
and weak corroboration explicitly going forward (project memory
`source-access-and-assumption-transparency`).) Prior pass **2026-08-12**
(**Heat Pump Explorer** — refrigerant GWP20 added as a
user toggle: the refrigerant leak term previously only ever used GWP100; a
new "GWP horizon" segmented control (100-yr default / 20-yr) lets a reader
see the near-term-forcing view, matching the horizon the upstream-methane
term already uses. GWP100 values independently reproduced from AR6's own
per-molecule table (GHG Protocol's AR6 reprint); GWP20 values (sourced from
BDA's peer-tool review) cross-checked against a second independent source, a
refrigerant-industry compliance table built for NY State's AR6-20yr mandate
— both confirm the same blend-weighted figures almost exactly. Charge-mass
ratios also spot-checked against generic HVAC density-based line-set-charge
guidance (R-32/R-454B ratios land within ~1-2 points of independent
industry figures). `heatpump.html`, `METHODOLOGY.md` and
`BDA_COMPARISON.md` updated; engine self-tests unaffected (18/18 Python
mirror assertions pass).) Prior pass **2026-08-12** (**Heat Pump Explorer** — real-homes balance-point bug
fix: the per-house "0-heat" balance point in the real-homes explorer
(`house_profiles_<city>.json`) was anchoring its UA calculation on the balance
point being solved for, instead of HOT2000's fixed 21°C indoor design
setpoint — inflating UA and biasing every solved balance point 3-4°C too low
(confirmed on a 10-home Toronto sample), worst for high-loss "worst" homes,
which is why Toronto's worst-house figure (11.5°C) read far colder than
NRCan/CanmetENERGY's comparable published figures (~10-16°C). A regression of
a bug already caught once at the archetype level (see METHODOLOGY.md "UA from
design heat loss"). Fixed in `check_balance_point_k1s.py` and
`build_city_house_profiles.py`; all 14 cities' `house_profiles_*.json`
regenerated (747,829 homes, drop rates unchanged); `heatpump.html`'s
real-homes advanced-methodology text and a new `METHODOLOGY.md` "Real-homes
balance-point fix" section document the before/after math. The fix closes
roughly a third to a half of the gap to CanmetENERGY's figures — the rest is
an already-documented, not fully closable, steady-state/occupant-behaviour
modelling gap, unaffected by this change.) Prior pass **2026-08-12** (**Heat Pump Explorer**: new "Where upstream methane
comes from" section — a Canada map of fugitive oil/gas/coal methane
(NASA GES DISC's Global Fuel Exploitation Inventory, 2016, the newest vintage
at this scope) grounding the page's existing 2.14% upstream-methane lever in
real geography. Shipped, then refined same day across two follow-up passes:
native 0.1° resolution rendered to a canvas pixel buffer (not SVG rects —
doesn't scale to ~115k cells) with oil/gas/coal/total toggle; "background"
cells flagged and shown flat-gray, distinct from the real amber log-ramp
signal, after checking the raw data directly (56–78% of nonzero *gas* cells
share an exact value with other cells — a shared regional proxy rate GFEI
applies where it can't spatially resolve, not real per-cell detail — vs.
~1% for oil), with a toggle to hide them; cropped to a unioned Canada
boundary polygon (built from the existing FSA choropleth geometry plus
Yukon, which was missing from it) instead of a raw bbox that bled into the
US, with a simplified version of the same polygon drawn as a reference
outline; and a sinusoidal (Sanson-Flamsteed) projection replacing the flat,
unnaturally-wide-at-the-north raw grid, itself swapped same day for an
**Albers Equal-Area Conic** projection (Canada's standard thematic-map
parameters) after comparing six candidates side by side — Albers over the
more familiar Lambert Conformal Conic specifically because this map's
colour encodes emissions *per km²*, and Albers (unlike Lambert) keeps
on-screen area proportional to real land area. A conic projection needs a
real per-pixel inverse-project-and-sample remap rather than Sinusoidal's
per-row scale; that lookup table is built once per data load and reused by
every re-render and by hover (~60ms build, ~15-20ms per toggle, measured
in-browser). Section (and "What real homes in \<city\> look like") now
`<details>`-collapsed by default, with the map's ~3MB JSON fetch deferred
to first expand; default view is gas + background hidden, the most
legible combination. New `Python/gfei_ch4_extract.py` +
`Python/canada_boundary.py` pipeline steps. Explicitly labelled as a bundled
oil+gas+coal fugitive-emissions layer, not a pipeline-only one, despite
starting as "pipeline GIS data" in an earlier session — see
`HeatPump/METHODOLOGY.md`'s "Methane leakage map — GFEI 2016" entry and its
two same-day follow-ups.) Prior pass **2026-08-09** (**Heat Pump Explorer** — theme parity: brought the
page onto the shared `assets/site-theme.css` system so it finally carries the
light/dark/colour-blind toggle every other advanced page already had. Deleted
its duplicated, drifted light-only chrome (reset, `:root`, header, hero,
`.info-btn`, footer) in favour of the shared file; reclassified every legacy
`var(--white)` to `--card` (surfaces that must invert) or `--on-navy` (text on
navy), added a themed `--brown`, and pinned the spec-table's fixed-pale legend
cells to dark text so dark mode stays legible; restructured the header to the
shared `.header-left`/`.header-title` pattern plus the 3-icon theme pill; and
added the pre-paint theme script + `setTheme`/`syncThemeButtons`/
`redrawAllCharts` (charts already read colours through a `css()` helper, so a
toggle just rebuilds them). The bespoke "Advanced settings" disclosure was kept
as an intentional exception rather than swapped for the shared Simple/Advanced
pill. Verified in-browser across all three themes — chrome inverts, the SVG
charts re-theme (surface `#E8EDF4`↔`#1B2735`), the lazy tier-viz canvases
rebuild without error, and there were zero console errors; the "CEUD Explorer"
header link was dropped to make room for the theme pill (still reachable via
"All tools"). CSS/markup only — no pipeline or data change. This was the last
interactive tool still off the shared theme.) Prior pass **2026-08-07**
(**Heat Pump Explorer**, later same day: extended the
Step 1 KPI-rail/toggle-in-title-row layout to every step (2 through 7),
flattened the top verdict KPI row from 3 tier-grouped rows to one 7-column
row, and reworked several steps' KPIs and chart content while auditing them
— Step 1's set changed to HDD/hours-below-zero-heat/hours-below-switch-off/
hours-below-−20°C/hours-below-−10°C; Step 2 lost the redundant "By month"
toggle, gained design-temp/switch-off reference lines and an average-load
KPI, and fixed a mislabeled "Heat delivered" legend that should have read
"Heat needed"; Step 3 dropped COP (now redundant with Step 4's dedicated
chart) and gained a "Hours it could run" upper-bound KPI. That Step 3 audit
surfaced two real rendering bugs, now fixed: the by-temperature chart's
delivered-heat line sloped across the last 0.5°C step at the cutoff instead
of dropping vertically (implied output that wasn't real), and the full-year
hourly chart's backup-heat polygon closed with a single straight line
between the year's first and last hour instead of tracing every hour
in between, self-intersecting with the load curve and painting spurious
backup-heat slivers in summer months with zero heating load.) Earlier that
day: Step 1's weather chart now marks
the zero-heat and switch-off temperatures on both the by-temperature and
hour-by-hour views, with collision-avoiding label placement so the two don't
overlap when they land close together (common with an electric-backup tier,
where the switch-off temperature is the tier hard-stop rather than a fuel
switchover). Controls box condensed: now sticky below the header on scroll
(same pattern as `retrofits.html`'s filter bar, labels drop once scrolled),
grid widened to 5 columns, "Grid emissions basis" converted from a 3-button
segmented control to a dropdown, and "Methane leak" + "Line losses" collapsed
into a single "Upstream & grid losses" Yes/No toggle (Yes = methane 1.5%, line
loss 5% — fixed representative values, not independently adjustable; **flagged
as a to-do** below to reinstate per-term control). The old "All years" weather
comparison button and its chart section were removed — fully superseded by
the new Step 1 chart, which already overlays every year as backdrop with
TMY/coldest/mildest/selected highlighted. Controls condensed further same day:
grid widened again to 7 columns (2 tidy rows), several labels shortened to
fit ("Zero-heat temp.", "Emissions basis", "Upstream losses") with a
nowrap+ellipsis safety net so a too-long label clips instead of wrapping and
throwing sibling controls out of vertical alignment, the switch-over
auto-reset button shrunk to an icon, and the "Selected heat pump" model-name
readout removed again — it only existed to fill a slot that's no longer
free.) Then, on 2026-08-06: (**Retrofit
Explorer**: re-measured the `HPCAP`-vs-AHRI
sizing claim and resolved the `COP` rating-condition question raised while prepping
the NRCan/EnerGuide demo. `HPCAP` (auditor-entered capacity) still runs unreliable —
median 1.6× the certified 47°F capacity over 318,585 rows, 1×/2×/4× clustering, 63%
of repeated AHRI codes inconsistent row-to-row — but the generic `COP` field turned
out not to be an error at all: a NEEP performance-table cross-check for the site's
most common installed unit (AHRI 211644151) shows the ERS `COP` median (2.99)
matches NEEP's **47°F**-rated COP (3.00), not the certificate's 5°F COP (1.80) it was
being compared against. AHRI's own search API has no 47°F COP field to validate
against directly (confirmed by enumerating all 40 fields it returns). The
cold-climate-ASHP-only fields `CCASHPCOP` and `CCASHPCAPACITYMAINTENANCE` already
carry a same-condition comparison and track the certificate closely (median 0.0pp
difference on capacity maintenance, 85% within ±10pp) — not yet used on the page.
Removed the old "1.55×" figure from `retrofits.html`'s sizing-chart note and added
a full writeup to the AHRI-enrichment methodology section. Also added, to the
pairing-gates methodology note: a full gate-by-gate breakdown of the ~177,880
nationally-dropped D&E pairs (roughly two-fifths Gate B date-order, one-fifth Gate C
floor-area, one-third Gate D structural), extending the existing Gate A/B
measurement to Gates C/D. New diagnostics: `Python/diagnose_hpcap_vs_ahri.py`,
`Python/diagnose_ccashp_vs_ahri.py`; `Python/diagnose_pairing_drops.py` updated to
match the shipped pipeline (it had gone stale after the 2026-07-18/-24 gate fixes
below). See `docs/RETROFITS.md`'s 2026-08-06 changelog entry.
Then, on 2026-08-05: new CEUD-sourced
**energy impact KPI card** — kWh/GWh saved, priced $ saved, a "homes powered for a
year" equivalent, and an EV-km equivalent, plus icons on both the GHG and energy
equivalency grids — and a **cumulative-audits-vs-housing-stock line** on the Retrofit
Insights timeline chart. Also fixed: the scorecard table's max-value bars used to run
edge-to-edge and blend into the next column; and `Heating_Change`/`HeatPump_Addition`
were double-counting the same homes in every aggregate measure-mix chart on **both**
pages (a heat pump addition is itself a furnace type/fuel change) — `Heating_Change`
now excludes heat pump additions downstream, no ERS pipeline rerun needed. Also new:
a **peak-demand card** — design/peak heat-loss decrease, by province, for the 388,842
matched pairs that were electrically heated pre-retrofit (732,283 kW national total,
42% of which added a heat pump), with a dropdown pricing the avoided kW against any of
the 12 resources in IESO's 2024 generation resource-cost table. See
`docs/RETROFITS.md`'s 2026-08-05 changelog entry.
Then, on 2026-08-04: new
**"Program era" filter** — ecoENERGY (2007–2012) / no program / Greener Homes
(2021–2024), classified by each home's initial audit year — in Retrofit Explorer's
FSA, province and Canada views, plus a companion "what did each era build" measure-mix
chart on Retrofit Insights. See `docs/RETROFITS.md`'s 2026-08-04 changelog entry.
Then, on 2026-08-03: new
**pipeline-overview diagram** at the top of `retrofits.html`'s advanced
methodology — the CSV → parquet → JSON → page flow as hoverable/focusable SVG
boxes, each tooltip carrying the real numbers, filters and datasets behind that
stage, including the emission-factor and retrofit-cost branches. Then a
**documentation and deploy audit across both retrofit pages**, which turned up
one live-site break and several drifted claims. Fixed: `deploy.sh`'s `PATHS`
was missing `retrofit_costs_json`, so the next full deploy would have silently
deleted the entire cost feature from the published site (it was live only via
an earlier incremental push); Retrofit Insights §06B was **already dead on the
live site** because `insights_json/hp_ahri_scatter.json` and `cchp_screen.json`
were never generated into the deployed tree —
`Python/build_hp_equipment_insights.py` is a separate script from
`build_insights.py` and had been missed, now re-run and documented as its own
step; every relative `docs/`/`ROADMAP.md`/`HeatPump/` link on both pages 404'd
(those paths aren't deployed to `gh-pages`) and now point at the `main` blob;
Retrofit Insights' NRCan open-data footer link was a dead dataset ID. Corrected
on the pages: the cost POC's coverage is **10 provinces + NT/NU**, not "12
provinces + 2 territories"; its 1,420,044-record input is now explained
(apartments/duplexes/triplexes excluded, 31,389 records) instead of silently
contradicting the 1,451,433 matched-pair figure beside it; **solar PV and
HRV/ERV** were priced and rendered but documented in neither methodology
section; REMDB and the ECCC emission factors added to Sources.
`docs/RETROFITS.md` corrected in seven places — stale oil/wood conversion
factors, the superseded exactly-one-D-and-E pairing rule, three sections still
describing `raw.githubusercontent.com` fetches from `main`, the "no dollar
figures are possible" caveat, and the audit range. Full detail:
[docs/RETROFITS.md changelog](../RETROFITS.md).
**Then a local-checkout audit, which found the deploy hazard was far wider
than the cost tree**: 1,429 of the 4,903 files published on `gh-pages` were
absent from this working copy — the whole of `newhomes_fsa/` (1,311 files),
`ceud_json/`, `construction_json/`, `newhomes_json/`, `geo_json/`,
`FSA_Maps/`, `grid_json/`, `Geothermal/output/index.html` and two `lookup/`
files. Since `./deploy.sh` builds `gh-pages` from the working tree, running
it from this machine would have wiped the New Homes Explorer, CEUD, the
Construction Tracker, the grid dashboard, every FSA map and the geothermal
page. All 1,429 restored from `origin/gh-pages` (188.7 MB); `deploy.sh`'s
preflight now passes all 31 paths. **Ottawa Case Study Phase 4's feeder half
is unblocked as a result** — `GridCapacity/Hydro.py` and
`ottawa_capacity.geojson` (3,884 feeder polygons with capacity attributes)
were both recovered intact from the 2026-07-27 deploy snapshot, which was the
only place `Hydro.py` had ever existed. Root cause: `/GridCapacity/` was
gitignored wholesale, so unlike every other pipeline script it had no home on
the decision-record branch. `.gitignore` now excludes the directory's
*contents* and re-includes `Hydro.py`, which is committed to `main` here; the
8MB geojson stays ignored. Caveat carried forward: `Hydro.py` is the original
working script, not a cleaned-up one — its `WHERE` clause still matches every
LDC whose name contains "Ottawa" (a `# tighten after you see the distinct
names` note was never actioned) and it writes its output to the current
directory rather than to `GridCapacity/`. It ran and produced the geojson we
hold, so it works; it just hasn't been tidied.) Prior pass
2026-08-02 (**Retrofit Insights + Retrofit Explorer**: GHG
emissions overhaul, in two parts. **Part 1** — new Retrofit Insights section
02 "The climate impact": national + per-province net tCO2e/yr saved (avg per
home and total), priced two ways (2024 federal carbon-tax rate $80/tCO2e;
ECCC's 2024 Social Cost of Carbon, $266/tCO2e C$2021 at 2% discount), plus an
equivalency-card strip (vehicles, flights, oil barrels, forest absorption,
propane cylinders) ported inline from Ottawa Visuals' `ghg_calculator.html`
(no iframe/cross-repo dependency). **Part 2** — building it surfaced that
`Pre_/Post_GHG` (raw `ERSGHG`) is only populated for **50.5%** of matched pairs
nationally (Quebec ~78%, Ontario ~43%, Saskatchewan ~9%), silently limiting
every GHG chart/median on **both** retrofit pages to half the data. Fixed with
a new **GHG basis** dropdown (4 scenarios: `reported` = raw ERSGHG;
`current`/`current_corrected` = flat 2026 official ECCC factor, corrected for
Alberta/Newfoundland; `as_audited` (default) = ERS-calibrated, matched to each
home's own audit year — validated to −0.66% national aggregate bias) on both
pages. Along the way, fixed a **survivorship-bias bug** in
`Python/ers_ghg_factors.py` (excluding true-zero-GHG rows from the factor
derivation had overstated the national aggregate by +12.8%; fixed to +0.16%),
and found the official ECCC electricity factor diverges 18–29% (Alberta) /
27–49% (Newfoundland) from what the ERS data itself implies — not a
within-province effect (see [ENERGUIDE_QUESTIONS.md §5.4](../ENERGUIDE_QUESTIONS.md),
a new open question for NRCan). New: `Python/ghg_factors.py`,
`Python/compute_ghg_scenarios.py` (Step 1c). Full pipeline rerun and both
pages verified in-browser this session — not just code-written-untested.
Full detail: [docs/RETROFITS.md "GHG scenarios"](../RETROFITS.md).)
Prior pass 2026-07-31 (**Ottawa Case Study**: Phase 4's grid half shipped —
new `Geothermal/scripts/build_heat_demand.py` aggregates the 414k-building
stock onto the canonical 500 m grid; every summed column validated exact
against the building-level total, and city-wide totals independently
reconcile against Phase 2.5/Phase 3's already-published numbers with no
adjustment (6.68 TWh residential exactly; all three electrification policies'
added GWh/MW match to the reported digit). `build_suitability.py`'s existing
demand upgrade hook fired automatically once the file existed. Phase 4's
feeder half was recorded as **blocked** here — `GridCapacity/Hydro.py` and
`ottawa_capacity.geojson` both absent from the checkout, `Hydro.py` never
committed to `main` — **unblocked 2026-08-03**, see the top entry. Full
detail: [Geothermal/README.md §3.13](../../Geothermal/README.md),
[GEOTHERMAL_STATUS.md](GEOTHERMAL_STATUS.md).) Prior pass same day
(**Retrofit Costs**: like-for-like ASHP heating BAU
(was a uniform gas-furnace assumption — now the home's own pre-audit
equipment, mapped to REMDB, with two self-derived REMDB rows for Oil Furnace
and Electric Boiler REMDB never fit); POC moved from session scratchpad to a
permanent, committed pipeline (`Python/retrofit_cost_extract_fields.py`,
`retrofit_cost_estimate.py`); scaled to full national coverage, all 10
provinces + NT/NU (1.42M paired records, 1.24M priced); electricity
utility-rate source swapped after catching a stale "high confidence"
Saskatchewan rate (~67% understated, over a year stale) in the prior source —
new source is a third-party blog, flagged for further verification, not yet
trusted as settled; natural gas rates found similarly stale (~21 months,
every province) but left as-is pending a replacement source. Full detail:
[docs/RETROFIT_COSTS.md](../RETROFIT_COSTS.md).) Prior pass 2026-07-30
(**Retrofit Costs** POC: audited each priced measure's
REMDB area basis directly against the raw REMDB data sheets (air sealing =
house floor area, windows = window's own area, wall/roof = surface area —
all confirmed, not assumed); confirmed REMDB has a real, unused `Air
Sealing` regression driven by measured leakage reduction, flagged as the
next measure to add; checked the NRCan open-data dictionary and confirmed
ERS has no wall-construction-type field (Wood/Steel Stud + Batt stays a
stated assumption); added window frame-material classification from ERS's
`UGRWINDOWCODE` (via `Support.xlsx`'s `Frame` sheet) mapped to REMDB's
Vinyl/Metal classes — 82% of PEI window-change records now get a reported
class instead of a blanket Vinyl guess. Full methodology:
[docs/RETROFIT_COSTS.md](../RETROFIT_COSTS.md).) Prior pass same day
(new project **Retrofit Costs** started: a PEI-scoped proof of concept
pairing ERS retrofit records against PNNL/DOE's REMDB ($/measure cost
regressions, committed under `retrofits/USCosts/`) to estimate retrofit cost
per home. Confirmed no per-component envelope area exists anywhere in the
public NRCan ERS extract, so envelope costing runs on documented
rectangle-footprint area proxies; `Python/join_hp_capacity.py` extended to
surface `cooling_capacity_btuh`/`seer2` (already in `lookup/ahri_numbers.json`,
previously unused) enabling ASHP costing with an explicit reported-vs-assumed
ductless/ducted classification. 8,535 / 12,554 PEI records (68%) now have at
least one priced measure.) Prior pass same day
(Retrofit Insights: new section 06 "Cold-climate
equipment" — AHRI COP-vs-capacity-maintenance scatter + the US DOE CCHP
Challenge screen, resolving the "where does this go" decision left open
2026-07-27. New pipeline step `Python/build_hp_equipment_insights.py`; see
[docs/archive/ROADMAP_COMPLETED.md](ROADMAP_COMPLETED.md) item
14.) Prior pass same day (heat-pump **page re-organised** on the retrofit-page
pattern: outcome-first 7-section flow — 01 The verdict (one consolidated block
with KPI tiers: Emissions / Cost & energy / Equipment), 02 Where your emissions
come from (new before→after emissions bar beside the by-category bars), 03 Why:
heat needed vs delivered (was "How the model works"), 04 Across the year (the two
by-outdoor-temperature charts removed as redundant with §03), 05 What it costs to
run (new before→after cost bar; promoted above sensitivity), 06 How confident
should you be? (was "Sensitivity lenses"), 07 methodology. Single-view (no
Simple/Advanced toggle). Prior pass 2026-07-29 (heat-pump engine rebuild
**implemented**: design-load +
balance-point sliders replace archetype auto-sizing, tier × capacity-band
dropdowns pin one of 9 real AHRI-certified cell curves from the new
`build_cell_curves.py` pipeline, backup switchover is derived from backup type
instead of a manual control-strategy dropdown, and the propane
efficiency/methane-leak engine bugs are fixed in both `engine.js` and the
inlined copy. `validate_engine.py` passes.) Prior pass 2026-07-28 (heat-pump
engine rebuild redirected: F280 excludes gains so the ERS design heat loss
stands, sizing moves to a user-set design load, NRCan archetypes parked,
selection becomes tier × capacity — tier-selection scatter built). Same day:
BDA Heat Pump Lifecycle Emissions Explorer reviewed;
lifecycle-update candidates logged — see
`HeatPump/BDA_COMPARISON.md`. Prior pass
2026-07-27: heat-pump load-model rebuild started: city design temperatures step shipped; CCHP Challenge screen added; earlier 2026-07-24 pass verified against the repo and commit history — GitHub Actions run status not directly queried, inferred from bot-authored commits).

- 📦 Full record of completed items (prompts + build notes): [docs/archive/ROADMAP_COMPLETED.md](ROADMAP_COMPLETED.md)
- 🗺️ Visual status page: [project-atlas.html](../../project-atlas.html) — <https://ottawavisuals.github.io/Energy/project-atlas>
- 📖 Main readme (all links): [README.md](../../README.md)

---

## 📊 Status board

### Shipped & live ✅

| Tool | Live | Docs | Notes |
|---|---|---|---|
| 🏠 **Retrofit Explorer** | [/retrofits](https://ottawavisuals.github.io/Energy/retrofits) | [docs/RETROFITS.md](../RETROFITS.md) | v1 + post-launch additions, audit funnel, pairing fixes (matched 538k → 1.37M → 1.45M → 1.52M, 2026-09-24), bill card, visual polish, program-era filter (2026-08-04), `Heating_Change`/`HeatPump_Addition` double-count fixed (2026-08-05), HPCAP/COP/CCASHP validated against AHRI+NEEP + full pairing-gate breakdown (2026-08-06), mobile filter bar collapses to a one-line summary on scroll (2026-09-23) |
| 📈 **Retrofit Insights** | [/retrofit-insights](https://ottawavisuals.github.io/Energy/retrofit-insights) | [docs/archive/ROADMAP_COMPLETED.md](ROADMAP_COMPLETED.md) (item 13) | national big-picture page: leaderboards, choropleth, success analysis, climate/equity linkage, missed-opportunity ranking, program-era timeline; shipped 2026-07-19; measure-mix-by-era chart added 2026-08-04; energy-impact KPI card + cumulative-audits timeline line (CEUD-sourced), electric-pre-retrofit peak-demand card (IESO-priced), and scorecard/`Heating_Change` fixes added 2026-08-05; §10 "One house at a time" added 2026-08-25 — Retrofit Canada case-study ranges (41 residential Canadian cases), kept separate from the ERS numbers; reworked 2026-08-27 — building-type filter, project summary table, and a per-component R-value slopegraph (pre→post, coloured by energy saving %) with its backing table |
| 🏡 **New Homes Explorer** | [/newhomes](https://ottawavisuals.github.io/Energy/newhomes) | [docs/NEWHOMES.md](../NEWHOMES.md) | EnerGuide new-construction slice (plan/as-built); shipped 2026-07-15; pipeline reworked 2026-07-22/23 (P/N column-fill, `ers_pn_column_fill.csv`) |
| 📊 **CEUD Explorer** | [/ceud](https://ottawavisuals.github.io/Energy/ceud) | [docs/CEUD.md](../CEUD.md) | all 5 sectors live; Ontario residential deep-dive (38 charts) published 2026-12-08; review fixes 2026-12-08: crisp pixel-width charts, 2x2 grids, CSV + PNG per chart, fossil/electric colour semantics, side-by-side donuts, per-household region comparison |
| 🏗️ **Construction Tracker** | [/construction](https://ottawavisuals.github.io/Energy/construction) | [docs/CONSTRUCTION.md](../CONSTRUCTION.md) | monthly auto-refresh; **first scheduled run 2026-07-20 — watch it go green** |
| 🌍 **Ottawa Geothermal Map** | [/Geothermal/output/](https://ottawavisuals.github.io/Energy/Geothermal/output/) | [Geothermal/README.md](../../Geothermal/README.md) | v2 complete: conductivity sensitivity, drilling difficulty, segment suitability |
| 🔥 **Heat Pump Explorer** | [/heatpump](https://ottawavisuals.github.io/Energy/heatpump) | [HeatPump/METHODOLOGY.md](../../HeatPump/METHODOLOGY.md) | v2 complete: 14 cities, weather-year lens, sizing sweep, lifecycle sourcing, operating costs; page re-organised 2026-07-30 (outcome-first 7-section flow, KPI tiers, before→after bars); Step 1 chart gets zero-heat/switch-off markers + controls box condensed to a sticky, 7-col bar (2026-08-07); migrated onto shared `assets/site-theme.css` with light/dark/colour-blind toggle, matching every other advanced page (2026-08-09); propane backup + per-chart month/week zoom on all 7 full-year charts + two-color backup (fossil vs. electric) + hourly-methane bug fix; axis-label cleanup, daily-sum vs. daily-mean split, Step 6 reference lines, Final-numbers tidy-up, one-page PDF summary button (2026-08-21); ON grid-EF proxy city Toronto→London + cold/warm-tail extrapolation (2026-08-24); full 8,760-hour data table with CSV export, before the methodology section, virtualized same-day after a live perf report (2026-08-27) |
| 🧱 **Permits Explorer** | [/permits](https://ottawavisuals.github.io/Energy/permits) | [docs/PERMITS.md](../PERMITS.md) | shipped 2026-09-02 — nine municipal permit desks at permit level, lifted out of the Construction Tracker's advanced-only "Inside one city" section (which rendered as *nothing* on a Canada or provincial view). Full history per city from its own first month (Montreal 1990, Calgary 1999-06, Edmonton 2009, Winnipeg 2010, Ottawa 2011) instead of the shared 2017 floor; a 0.004° permit-density map with a year slider for the six cities that publish coordinates; category×year matrices; a filer word cloud (4 cities, 20+ permit threshold kept); and Toronto's approval/build intervals, which `municipal.json` has no panel for. Four data-quality finds shaped it — see docs |
| ⚡ **Grid Dashboard** | [/grid](https://ottawavisuals.github.io/Energy/grid) | [docs/GRID.md](../GRID.md) | ON/AB generation mix + emissions intensity, average-vs-marginal explainer, Advanced typical-day-by-season panel; shipped 2026-07-24 |
| 🏙️ **District Energy Explorer** | [/districtenergy](https://ottawavisuals.github.io/Energy/districtenergy) | [docs/DISTRICT_ENERGY.md](../DISTRICT_ENERGY.md) | shipped 2026-09-03 — definitions (IEA 1G→4G ladder incl. their objection to "5G", carriers, single/two-pipe/ambient loops, fuels, plant equipment) + CEEDC's full national inventory: 254 systems mapped on a Lambert conic with the 3,390-facility IEF superset as an Advanced context layer, filterable by province/source/service/status/era, per-system detail panel. Data-honesty content is a first-class section, not a footnote: 21% response rate, 90 of 238 operating systems with zero quantitative data, `year_reported` spanning 2014–2023, and a computed file-vs-report delta table. Static data — CEEDC surveys periodically; no auto-refresh |
| 🚪 **Landing page** | [/](https://ottawavisuals.github.io/Energy/) | — | one card per tool, cross-linked from every tool's header (`↳ All tools`); shipped 2026-07-24 |
| 🗺️ **Project Atlas** | [/project-atlas](https://ottawavisuals.github.io/Energy/project-atlas) | — | internal status/assumptions page — keep in sync when items ship |

**Data layers behind the tools (all built, all auto-refreshing):**

| Layer | Refresh | Status |
|---|---|---|
| Energy prices (`prices_json/`) | monthly, 3rd — `rates-refresh.yml` | ✅ built; first scheduled run **2026-08-03** (not yet happened) |
| Grid mix ETL (`grid_json/`) | weekly, Mon — `grid-refresh.yml` | ✅ first scheduled run went **green 2026-07-13** |
| AHRI cert lookup (`lookup/ahri_numbers.json`) | weekly, Mon 15:00 UTC — `ahri-refresh.yml` | ⛔ **retired 2026-11-10** (was shipped 2026-07-22). Workflow archived at `Python/ahri_archive/ahri-refresh.yml.retired`; `lookup/` is a frozen snapshot |
| Construction data (`construction_json/`) | monthly, 20th — `construction-refresh.yml` | ✅ first scheduled run confirmed **green 2026-07-20** |
| Municipal permits detail (`permits_json/`) | monthly, 20th — `construction-refresh.yml` | ✅ shipped 2026-09-02; ~4.9 MB across 9 cities, `gh-pages` only; wired into `construction-refresh.yml` (monthly, 20th) alongside `construction_json/`; first scheduled run **2026-09-20** |
| Utility rates for bill cards (`utility_rates_reference.json`) | manual (`Python/utility_rates_reference.py`) | ✅ shipped 2026-07-18 |

### In flight 🔨

| Project | Progress | Next step |
|---|---|---|
| 🏙️ **Ottawa Case Study** (heat demand → electrification → grid) | `██████▓░░` Phase 4 grid half done, feeder half unblocked 2026-08-03 | **Phase 4 (feeder half):** both inputs recovered from the 2026-07-27 `gh-pages` snapshot — `GridCapacity/Hydro.py` (now committed to `main`) and `ottawa_capacity.geojson` (3,884 feeder polygons, `capacity`/`capacityrange`/voltage/`ldc_name`). Next: build `feeder_demand.geojson` by intersecting the Phase 4 grid against those polygons, then derive the coincidence/diversity factor from real feeder loading → [item 7](#7-ottawa-case-study--heat-demand-electrification-grid-in-progress) |
| 💰 **Retrofit Costs** (ERS × REMDB cost pairing) | `███████░░` live in `retrofits.html` behind a "Proof of concept" tag — band dropdown, per-measure breakdown, view totals, payback, national data (all 10 provinces + NT/NU; Yukon has no ERS records) | Verify province-mode UI once deployed (local checkout lacks `province_json`/`geo_json`); band-specific payback (currently mid-band only); investigate utility-rate source further (electricity just swapped after catching a stale rate, unverified beyond SK; gas found ~21mo stale, unresolved); source a real footprint-aspect-ratio dataset → [docs/RETROFIT_COSTS.md](../RETROFIT_COSTS.md) |
| 🎮 **The Cold Call** (HVAC escape room, training tool) | listed on the landing page since 2026-11-05 (tile + art); live at [/coldcall.html](https://ottawavisuals.github.io/Energy/coldcall.html) since 2026-11-04 — six puzzles, furnace → heat pump, propane base case | playtest with colleagues; then favicon/social card and a decision on the external-dependency exception ([docs/COLDCALL.md](../COLDCALL.md)) |
| 🎯 **Energy Quiz** (10-question rounds from CEUD + construction data) | `██████░░░` built and tested locally 2026-11-07; not published | **Publish:** add landing tile + icon, OG card, then deploy `quiz.html` + `quiz_json/`. Then try retrofits/heat-pump topics. Full notes: [docs/QUIZ.md](../QUIZ.md) |
| 🎤 **District Energy deck** (federal priorities, barriers, program) | `███████░░` 15-slide draft built 2026-12-11; internal only | **Simon:** slides 6 (TochLight), 8 (FCM GMF), 14 (program), 15 (ask). **Then:** confirm the pipeline-line licence with CER; open in PowerPoint and check slides 3 and 5; soften the Maritimes wording on slide 5. See `docs/DISTRICT_ENERGY_DECK.md` |

### Queued 🆕

- 🔀 **Heat pump tool — reinstate adjustable upstream methane / line-loss
  rates** (added 2026-08-07). The "Upstream & grid losses" Yes/No toggle on
  `heatpump.html` collapsed two previously-independent sliders (methane leak
  0–5%, line loss 0–12%) into one switch that applies a single fixed value to
  each when on (methane 1.5%, line loss 5%) — done to fit the condensed
  controls box, at the cost of losing the ability to reason about the two
  independently (e.g. a high-leakage gas region on an average-loss grid).
  **Next step:** either bring back per-term adjustability in a more compact
  form (e.g. one combined low/mid/high preset instead of two full sliders),
  or confirm the fixed values are an acceptable permanent simplification.

- ♨️ **Heat pump tool — Phase 3c bucket rework, 36-cell candidate table**
  (spec done, curves outstanding; **superseded as the user-facing priority**
  by the engine rebuild below, which shipped 2026-07-29 with 9 real cells
  wired into `heatpump.html` — see that bullet). Equipment selection rebuilt
  on **AHRI as sampling frame / manufacturer datasheets as measurement**: a
  3×3 grid of COP @ 5 °F × capacity maintenance, 36 representatives chosen by
  real Canadian installation frequency from 439,975 EnerGuide record
  appearances. Spec: `HeatPump/TIER_SPEC.md`. The live
  tool already selects one of 9 real, individually AHRI-certified units (3
  tiers × 3 capacity bands) with datasheet-sourced curves — no scaling, no
  interpolation — so this bullet now tracks only the **full 36-cell
  candidate table** (for future tier/band boundary decisions and the CCHP
  screen), which remains gated on the `hp_units_joined.csv` reproducibility
  gap below. **Next step, if picked up:** hand-fetch the remaining priority
  units' performance data (datasheets give capacity + lockout; NEEP needed
  for power/COP), then extend `hp_curves.json`.

- 🌡️ **Heat pump tool — heating-load model rebuild** (started 2026-07-27,
  step 1 shipped). The load model is being rebuilt from scratch so the design
  load and load curve are explainable and defensible end to end.

  **Step 1 done: city design temperatures from the station HOT2000 actually
  used.** `HeatPump/pipeline/build_city_design_temps.py` →
  `data/processed/city_design_temps.json`. The raw ERS files carry `WEATHERLOC`
  and `WTHDATA`, which were never carried into `ers_web_*.parquet`; recovering
  them lets each home's `EGHDESHTLOSS` be divided by the design temperature it
  was actually computed at, instead of the 2.5%-ile proxy in
  `build_archetypes.py`. Scanned 1,430,221 matched pairs — **100% matched, 0
  unmatched** — and joined to NBC Appendix C via the new committed
  `HeatPump/reference/nbc_station_design_temps.csv`. **84 cities, 1,020,246
  homes (71.3%), zero homes without a design temperature.** Method + caveats in
  [HeatPump/METHODOLOGY.md](../../HeatPump/METHODOLOGY.md) "City design temperatures
  from HOT2000 weather stations".

  **Step 2 done: archetypes rebuilt on NRCan's published loads.**
  `HeatPump/pipeline/build_archetypes_nrcan.py` →
  `data/processed/archetypes_nrcan.json`. Decision taken 2026-07-27: **stop
  fitting a balance point to our own data and take both quantities from one
  published source** — NRCan CanmetENERGY *Cold-Climate ASHPs*
  (Cat. M154-149/2022E-PDF) Table 1 + Figure 1. Because each NRCan archetype is
  one house relocated to 16 cities, regressing the 16 published peaks against
  the 16 NBC design temperatures recovers UA and T_balance per archetype
  (R² 0.90–0.93), and independently reproduces the Figure 1 intercepts within
  0.5 °C for archetypes A and B — which also **settles that Table 1 is a
  design-condition load, not a TMY-series peak** (a 16% difference in UA).
  UA is taken **per city** from the published peak, preserving a real
  wind-infiltration effect the single fit discards (archetype A: 389 W/K in
  St. John's vs 291 in Kamloops). **Scope is NRCan's 16 cities for now**;
  TMY covers 11 of them. Full method + limitations in
  [HeatPump/METHODOLOGY.md](../../HeatPump/METHODOLOGY.md) "NRCan-published archetypes".

  **⚠️ Redirected 2026-07-28 — see "engine rebuild" below.** Decisions taken
  after discussion with a colleague supersede the archetype approach entirely:
  `EGHDESHTLOSS` is a CSA F280 design heat loss and **F280 takes no credit for
  solar or internal gains**, so the ERS heat loss was correct for sizing all
  along and the balance-point worry was the wrong frame for the sizing question.
  Sizing moves to a **user-set design heat load** plus a **distribution chart of
  local design heat loss**, and the **NRCan report and archetypes are parked as
  reference, not used for the methodology**. Step 1 below is therefore
  **cancelled, not outstanding**. Full reasoning in
  [HeatPump/METHODOLOGY.md](../../HeatPump/METHODOLOGY.md) "Design-heat-load &
  selection rework — decisions taken 2026-07-28".

  **Steps outstanding:**
  1. ~~**Wire `heatpump.html` onto `archetypes_nrcan.json`**~~ — **cancelled
     2026-07-28.** This had in fact been *written* (uncommitted working-tree
     changes to `heatpump.html` and `project-atlas.html`: fetch
     `archetypes_nrcan.json`, city list cut to NRCan's 11, archetypes A–D). It
     was **never committed and never deployed**, and was **reverted on
     2026-07-28** rather than shipped, since decision 2 replaces archetype
     sizing altogether. The live tool continues to run the ERS
     `archetypes.json` / 14 cities until the rebuild lands.
     `build_archetypes_nrcan.py` is committed, so the analysis is reproducible
     if it is ever wanted.
  2. ~~**Commit an explicit peak-load field on a stated percentile**~~ —
     **superseded 2026-07-29.** Moot once sizing moved to a user-set design
     load + balance point (decision 2 in the engine rebuild below): there is
     no computed peak-load field to pin a percentile to anymore, since the
     number comes from the user's own EnerGuide/HOT2000 figure rather than
     a fitted TMY statistic. The 4-point reference display beside the slider
     still uses archetype-vintage medians, not a stated percentile — leave
     as-is unless it causes confusion in practice.
  3. **Decide whether to credit the night setback when sizing.** ERS SOC drops
     to 18 °C for 8 h and the sizing hour falls inside it; CSA F280 takes no
     setback credit because the system must recover. Simulate with, size without,
     and say so.
  4. **Display gross vs net** design load with both definitions stated, and say
     which one sizes the equipment.
  5. **Send the NRCan question list.** All open EnerGuide/HOT2000 questions
     across every ERS-based tool are now consolidated in
     [docs/ENERGUIDE_QUESTIONS.md](../ENERGUIDE_QUESTIONS.md) — the blocking
     one is the four monthly HOT2000 fields (`energy_loadGJ`, `solar_gainsGJ`,
     `internal_gainsGJ`, `aux_energy_GJ`) or, failing that, the SOC solar gain
     per city. Answering it would let us return to ERS-derived archetypes and
     recover the population sample, floor areas, local construction practice
     and the townhouse archetype. Also collects the design-temperature /
     weather-library questions, `EGHDESHTLOSS` semantics, `HPCAP` vs
     `CCASHPCAP`, `ERSRating=0`, the pairing-key question, and the ON/QC NBC
     tier gap.

  **Superseded:** the ERS design-temperature rewiring of `build_archetypes.py`
  (step 1's original purpose). `city_design_temps.json` is still the input for
  any future ERS-based work, and the 84-city table stands.

  **Two engine bugs — fixed 2026-07-29** in both `HeatPump/app/engine.js` and
  the inlined copy in `heatpump.html`: propane backup now defaults to 90%
  AFUE instead of falling through to 100%, and the upstream-methane leak
  adder is restricted to `fuel/backup.type === "gas"` only (was misapplied to
  propane using natural-gas density/energy constants). Propane gets no leak
  adder rather than reusing gas's number — no defensible propane
  upstream-loss constant exists yet. Still open, lower priority: no
  part-load/cycling degradation (curves are steady-state, so mild hours are
  optimistic) and no defrost penalty.

- 🔧 **Heat pump tool — engine rebuild: user-set design load + tier/capacity
  selection — implemented 2026-07-29.** Supersedes the archetype sizing path
  above. Four decisions, recorded with their reasoning in
  [HeatPump/METHODOLOGY.md](../../HeatPump/METHODOLOGY.md) "Design-heat-load &
  selection rework":
  1. **The ERS heat loss was right for sizing.** CSA F280 excludes solar and
     internal gains by design, so `EGHDESHTLOSS` needs no repair as a *design
     load*. The gains question stays open for the *energy* simulation only.
  2. **Sizing moved to the user** — a design-heat-load slider plus a balance-
     point slider, with `UA_W_per_K` derived from both against
     `city_design_temps.json` (84 cities, 1,020,246 homes). A lightweight
     4-point reference display (this city's archetype-vintage medians) sits
     beside the slider for calibration only.
  3. **NRCan report + archetypes parked** as reference; not used for the
     methodology.
  4. **Heat-pump selection = two dropdowns** (performance tier, capacity
     band), replacing auto-sizing. `HeatPump/pipeline/build_cell_curves.py`
     ships `hp_cell_curves.json` — 9 cells (3 tiers × <18k/18–30k/30–42k Btu/h),
     each pinned to exactly one real AHRI-certified unit, no scaling.
     `build_tier_curves.py` now imports `UNITS` from this module.
  5. **Backup dispatch derived from backup type**, not a manual dropdown:
     electric resistance tops up capacity shortfall; gas/oil is a temperature
     switchover via a repurposed switch-over-temperature slider. The existing
     hour-by-hour `simulate()` already implemented both dispatch modes
     correctly, so it was not rewritten — only how the UI derives
     `control.strategy` changed.
  6. A quick ERS check (`HeatPump/pipeline/check_hp_sizing_correlation.py`,
     finding in `HeatPump/TIER_SPEC.md` §6.1) found real installs scattered
     widely against design load (median ratio 0.66, only 24% within ±20%),
     so the UI implies no "correct" sizing ratio.

  Done: the tier-selection scatter (`build_tier_scatter.py` →
  `data/interim/tier_scatter.html`), `build_cell_curves.py`, the ERS sizing
  check, and the full `heatpump.html`/`engine.js` rewiring above.
  `validate_engine.py` passes against the rebuilt engine wiring.

  **Still open:** the `hp_units_joined.csv` reproducibility gap (no producer
  script) still gates the 36-cell candidate table / CCHP screen specifically —
  it does not affect the 9 cells actually shipped, which now have a real
  producer script (`build_cell_curves.py`). The ≥42k Btu/h band is identified
  in the 36-cell table but not yet wired into the simulation (only the 9
  cells across <18k/18–30k/30–42k are simulated).

- 🔬 **Heat pump tool — lifecycle updates from the BDA comparison** (reviewed
  2026-07-28, nothing implemented yet). The Building Decarbonization Alliance
  shipped a [Heat Pump Lifecycle Emissions
  Explorer](https://buildingdecarbonization.ca/report/heat-pump-lifecycle-emissions-explorer/)
  in June 2026 — a single-equation scalar tool with no weather or dispatch, so
  no threat to our load/performance model, but **ahead of us on refrigerants and
  on a forward-looking grid**. Full review, their constants, and where each tool
  wins: `HeatPump/BDA_COMPARISON.md`. Candidate work,
  in priority order:
  1. **Refrigerant GWPs → IPCC AR6, blend-weighted.** Ours are AR4/AR5-era
     (R-410A 2088, R-32 675, R-454B 467, R-290 3) vs AR6 2256 / 771 / 531 / 0.02,
     and the UI's 2088 **contradicts the engine test vector's 2256** for the same
     refrigerant. Correctness fix.
  2. **AC counterfactual credit** — if the household would have installed AC
     anyway, that AC's refrigerant and electricity belong to the baseline. We
     omit it entirely. Should ship as a toggle, not a default.
  3. **Per-refrigerant charge mass** — our single capacity-scaled `charge_kg`
     gives the R-290 option an R-410A-sized charge.
  4. **Forward grid trajectory** from CER *Canada's Energy Future 2026* Current
     Measures, alongside (not replacing) the existing three EF bases. Closes the
     "does not forecast future levels" limitation already flagged in
     METHODOLOGY.md — the one place BDA genuinely leads us.
  5. **Freed-kWh displacement framing** for clean-grid provinces (their QC
     answer). Undecided whether it is in scope.

  Explicitly **not** copying their scalar seasonal COPs (their weakest link,
  our strongest) or their `skeptic`/`central`/`best` preset naming (advocacy
  framing, fails the two-audience test).

- ✅ **US DOE CCHP Challenge screen — shipped on Retrofit Insights (2026-07-30).**
  `HeatPump/pipeline/screen_cchp.py` screens all 15,148 models against
  the [Challenge specifications](https://www.energy.gov/cmei/buildings/cchp-technology-challenge-specifications)
  Table II-3. Headline: **4 models, 8 of 439,975 ERS appearances (0.00%)** clear
  every checkable criterion, and three of the four sit *exactly* on the
  threshold. 34.4% of the base is `out_of_scope` (<24,000 Btu/h, which the
  Challenge deliberately does not address). Surfaced as its own section
  (06 — "Cold-climate equipment") on
  [retrofit-insights.html](../../retrofit-insights.html), alongside an AHRI
  COP-vs-capacity-maintenance scatter, rather than folded into the 3×3 tier
  grid (no qualifying unit is a cell representative). New pipeline step:
  `Python/build_hp_equipment_insights.py`. Full build note:
  [docs/archive/ROADMAP_COMPLETED.md](ROADMAP_COMPLETED.md) item 14.
  Method in [HeatPump/METHODOLOGY.md](../../HeatPump/METHODOLOGY.md) "US DOE Cold
  Climate Heat Pump Challenge screen"; caveats in
  `HeatPump/TIER_SPEC.md` §6.7.

- 🧾 **Reproducibility gap: two Phase 3c inputs cannot be regenerated**
  (found 2026-07-27). `HeatPump/data/interim/hp_units_joined.csv` — the joined
  15,148-model universe that the bucket grid *and* the CCHP screen both read —
  **has no producer script anywhere in the repo**; it was built ad hoc in an
  earlier session. And `lookup/ahri_numbers.json`, the AHRI scrape itself, is
  not on local disk. Both are gitignored, so the "process, not bytes" rule does
  not currently hold for them: losing `hp_units_joined.csv` would strand Phase
  3c. **Fix:** write the join as a real pipeline step, and confirm the weekly
  `ahri-refresh.yml` still restores `lookup/`.

- 🔧 **Tech debt: consolidate the two heat-pump engines** (deferred, do later).
  `HeatPump/app/engine.js` and the copy inlined verbatim in `heatpump.html`
  (~line 743 onward) are the same ~600-line engine maintained twice — any logic
  change has to be applied to both by hand or they silently diverge, and only
  the inlined copy is what users actually run. Target: one source of truth
  (build step that injects `app/engine.js` into the page, or ship it as a
  separate `<script>` and drop the inline copy), keeping `engine.test.js` and
  `pipeline/validate_engine.py` pointed at it. **Not part of the current
  heat-pump-selection rework — flagged now, scheduled later.**

Otherwise nothing queued — next up is finishing the in-flight Ottawa Case Study
(below), then picking from the project ideas.

---

## 🎯 What's next — recommended order

1. **Ottawa Case Study Phases 4 → 5 → 6** (item 7). The only thing left on the
   board. Phase 4 is the defensibility step (coincidence factor — Phase 3
   proved the undiversified sums are upper bounds); Phase 6 is the public
   narrative page the whole project builds toward.
2. Once Phase 6 ships, pick from **Project ideas** below — nothing queued
   ahead of it.

**Site-wide polish pass — 2026-07-24:**

- [x] Social previews: `assets/og/*.png` (1200×630, generated by
      `Python/build_og_images.py`) + `og:image`/`og:url`/`twitter:card` on all
      nine pages. Rerun the script when a page's title or pitch changes.
- [x] Google Fonts made non-blocking everywhere (`rel="preload"` + onload swap,
      `<noscript>` fallback).
- [x] Analytics (`G-3QLS1Q554N`) now on all nine pages; the loader on
      retrofits.html had been requesting a placeholder `G-XXXXXXXXXX` ID.
- [x] `retrofits.html` CSS/JS extracted to `assets/retrofits.css` +
      `assets/retrofits.js` — repeat-visit transfer 93 KB → 26 KB gzipped.
- [x] New Homes: explicit empty state for the code-tier section, which was
      showing a heading over blank space in ON/QC (0 of 70,568 ON evaluations
      carry a tier). See [docs/NEWHOMES.md](../NEWHOMES.md).
- [x] Retrofit Explorer: new aggregate "Where the heat escapes" chart, the
      per-FSA/province twin of the per-home heat-loss breakdown.
- [x] Pairing Gates A (2026-07-24) and B (2026-09-23) resolved — moved to
      [docs/archive/ROADMAP_COMPLETED.md](ROADMAP_COMPLETED.md) item 15.

**Small loose ends (fold into any session):**

- [x] ~~`Geothermal/scripts/build_building_demand.py` parquet-metadata clobbering
      bug~~ — fixed 2026-07-24. Both phase writers now call the shared
      `Geothermal/scripts/parquet_meta.py:write_with_meta()`, which carries
      every `heatdemand_*` note across a rewrite. **Phase 4 must use it too.**
- [ ] Watch first scheduled run: rates **2026-08-03**. (Construction's first run
      went green 2026-07-20; AHRI lookup is now a weekly automated refresh as of
      2026-07-22 — both resolved, no longer loose ends.)

---

## 7. Ottawa Case Study — heat demand, electrification, grid (in progress)

The end product is the **Ottawa Case Study**: a six-step narrative (grid
constraints → ground resource → building heat loads → electrified share →
electrification peak vs grid → candidate areas), delivered as a case-study page
with the interactive geothermal map as the expert explorer. Full plan + prompts:
**[HEATDEMAND_PLAN.md](../../HEATDEMAND_PLAN.md)** (§0 narrative, §5 paste-able
prompts). Build log: [GEOTHERMAL_STATUS.md](GEOTHERMAL_STATUS.md).

| Phase | What | Status |
|---|---|---|
| 0 | Source scouting memo | ✅ 2026-07-16 |
| 1 | Canonical building stock (414k buildings, height/type/vintage) | ✅ 2026-07-16 |
| 2 | Per-building current heat load + fuel | ✅ 2026-07-16 |
| 2.5 | Stock reconciliation — implied dwellings 1.005× census, sums defensible over `in_ottawa_cd` | ✅ 2026-07-17 |
| 3 | Electrified load per building (validated 0.00% vs shipped engine) | ✅ 2026-07-17 |
| **4** | **Grid half:** ✅ 2026-07-31 — `heat_demand_grid.geojson`, 6,722/13,778 cells, validated exact against Phase 2.5/3's own totals; `build_suitability.py`'s demand upgrade hook now fires for real. **Feeder half: 🔓 unblocked 2026-08-03** — `Hydro.py` + `ottawa_capacity.geojson` recovered from the 2026-07-27 deploy snapshot (the only place the script had ever existed); `Hydro.py` now committed to `main` and `.gitignore` narrowed so it stays there. feeder_demand.geojson and the coincidence factor are still unstarted | 🔨 **feeder half next** |
| 5 | New map layers (demand, grid stress, intervention score) | 🆕 |
| 6 | The case-study page — the narrative deliverable | 🆕 |

Key Phase-3 findings that shape Phase 4 (details in GEOTHERMAL_STATUS.md):
the "average installed" ccASHP locks out at −15 °C so policy (a)'s design peak
is an equipment problem (Tier 1 halves it); the ~90% hybrid target is
unreachable with that curve (stalls at 81–84%); **the peak columns are
undiversified** — already-electric stock alone sums to 1,275 MW ≈ 98% of Hydro
Ottawa's system peak, so Phase 4 must derive a coincidence factor from real
feeder loading rather than quote raw sums. That derivation was blocked on the
missing `GridCapacity/Hydro.py`; both it and `ottawa_capacity.geojson` were
recovered 2026-08-03, so the feeder loading data is now in hand — see
GEOTHERMAL_STATUS.md's 2026-07-31 and 2026-08-03 entries.

---

## 💡 Project ideas (not committed — pick when the queue clears)

1. **EWRB Large-Buildings Explorer.** Ontario's Energy & Water Reporting
   Benchmark publishes *actual reported* energy + floor area + property type for
   every building ≥ 50k ft². Already identified as a heat-demand input
   (HEATDEMAND_PLAN §3.2); a standalone benchmarking page ("how does this
   office/MURB compare to its peers?") would be the suite's first
   *measured-data* tool and reuses the whole design system.
2. **Solar PV layer / explorer.** The ERS data already tracks PV adoption
   (retrofits.html measure flag); NRCan publishes municipal photovoltaic
   potential. Per-FSA adoption vs potential = "who's leaving sun on the table" —
   a natural sibling of the Retrofit Insights choropleths.
3. **Case-study template → second city.** Once Ottawa Case Study Phase 6 ships,
   the pipeline (footprints → stock → load → electrified peak vs feeders) is
   reusable wherever a utility publishes feeder capacity maps (several ON LDCs
   do under the same OEB CCIM mandate). A second city would prove the method
   generalizes.
4. **Bill comparator standalone.** The rates layer (`prices_json/` +
   `utility_rates_reference.json`) + heat pump engine could back a simple
   "what would switching cost *me*" page — narrower and more shareable than the
   full Heat Pump Explorer.
5. **EV charging load layer.** Same grid-stress framing as the case study's
   Phase 4: per-feeder added MW from EV adoption scenarios. Complements the
   heat-pump electrification story on the same GridCapacity polygons.
6. **CMHC HMIP data layer.** Catalogued 2026-11-05 ([docs/HMIP_CATALOGUE.md](../HMIP_CATALOGUE.md)).
   First use shipped locally 2026-11-05: construction time on the Construction Tracker.
   **Ruled out 2026-11-05:** converting tract data to FSAs for rents and vacancy. In
   Ottawa, 53–97% of tract rent/vacancy cells are suppressed, and rural FSAs (18% of
   dwellings) have no tracts. Counts (starts, rental units) would convert cleanly, but
   that boundary test was not run. Other fits: rental stock and rents **by year of construction** at tract level (links
   building age to the retrofit tools), and starts by census tract next to the FSA-level New
   Homes data. Blockers to check first: CMHC Data License terms for republishing, the
   undocumented `ExportTable` export, and small-n suppression (`**`, reliability codes a–d).

---

## ✅ Completed items (full record in [docs/archive/ROADMAP_COMPLETED.md](ROADMAP_COMPLETED.md))

| # | Item | Done |
|---|---|---|
| 1 | Ship the Geothermal map | 2026-07-10 |
| 2 | Repo housekeeping — AHRI legacy files | 2026-07-12 |
| 3 | Heat Pump tool, all 7 phases | 2026-07-10 |
| 4 | Energy prices layer, all 3 phases | 2026-07-12 |
| 8 | Geothermal v2 (4 phases) | 2026-07-15 |
| 9 | Heat Pump v2 (6 workstreams) | 2026-07-17 |
| 10 | Retrofit Explorer post-launch additions | 2026-07-17 |
| 11 | Retrofit audit funnel + pairing-filter fix | 2026-07-18 |
| 12 | Retrofit EnerGuide-demo visual polish | 2026-07-18 |
| 13 | Retrofit Insights — national "big picture" page | 2026-07-19 |
| 6 | Live grid dashboard — ETL + page (`grid.html`) | 2026-07-12 (ETL) / 2026-07-24 (page) |
| 5 | Landing page hub (`index.html`) | 2026-07-24 |
| — | New Homes Explorer (built outside the roadmap) | 2026-07-15 |
| 14 | Heat Pump — methodology-audit fixes (upstream-oil, fuel constants, default basis) | 2026-08-19 |
| — | District Energy Explorer (built outside the roadmap, from a direct request) | 2026-09-03 |

---

## Session hygiene

- Each prompt is self-contained; run in a fresh session, in order within an item.
- After each session: update the project's STATUS/METHODOLOGY file, flip the
  status board here, and commit.
- Opus for methodology-heavy or design-heavy work (silent-error risk); Sonnet
  for data plumbing with clear validation criteria.
- When an item completes: move its full text to
  [docs/archive/ROADMAP_COMPLETED.md](ROADMAP_COMPLETED.md) and
  keep one line in the Completed table.
