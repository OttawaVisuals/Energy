# District Energy Explorer

**Page:** [districtenergy.html](../districtenergy.html) · **Live:** https://ottawavisuals.github.io/Energy/districtenergy

What district energy is, what Canada has built, who pays for it, and why it is not growing faster.

Related: [DISTRICT_ENERGY_FUNDING.md](DISTRICT_ENERGY_FUNDING.md) (funding programs, with links)

## Contents

- [Page sections](#page-sections)
- [Main sources](#main-sources)
- [The public file is not the report](#the-public-file-is-not-the-report)
- [Rules for the inventory](#rules-for-the-inventory)
- [Fuel supply and trade](#fuel-supply-and-trade)
- [Pipelines map](#pipelines-map)
- [Funded projects and programs](#funded-projects-and-programs)
- [Pipe and system costs](#pipe-and-system-costs)
- [Policy, barriers and world leaders](#policy-barriers-and-world-leaders)
- [Limitations](#limitations)
- [Pipeline and refresh](#pipeline-and-refresh)

## Page sections

1. **District Energy 101:** generations, pipes, costs, equipment
2. **What Canada has built, and what's coming:** inventory, map, new projects, fuels, pipelines
3. **Policy, and why it isn't scaling**
4. **World leaders:** Denmark, Sweden, Germany, Finland
5. **Funding available in Canada**
6. **How this page was built**

Sections 1, 3, 4 and 5 are mostly written by hand from cited reports. They do not change when the data is refreshed.

## Main sources

| Used for | Source | Date |
|---|---|---|
| Inventory of 254 systems | CEEDC, Simon Fraser University: [dashboard](https://cieedacdb.rem.sfu.ca:8006/district-energy-inventory/), "Download data" | 2024-01-24 |
| Other clean-energy sites on the map | CEEDC public file, 3,644 facilities | same |
| National totals | Griffin, B. (2023). *District Energy in Canada*, CEEDC for CanmetENERGY-Ottawa, NRCan | December 2023 |
| Generations | [IEA DHC definitions](https://www.iea-dhc.org/fileadmin/public_documents/2402_IEA_DHC_DH_generations_definitions.pdf) | February 2024 |
| Fuels | Statistics Canada [25-10-0029](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2510002901), [25-10-0021](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2510002101), [25-10-0081](https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2510008101) | 2005-2025 |
| Pipelines | Canada Energy Regulator open data | 2008-2026 |
| Funded projects | Green Municipal Fund, Canada Infrastructure Bank | 2026-11-25 |

**Terms.** CEEDC states no licence. Its staff have no problem with this use; **the condition is to cite the source**, and
the page does so in the header, footer and methodology.

## The public file is not the report

CEEDC withholds confidential answers from the public file, so its totals are lower than the report's.

| | Public file | 2023 report |
|---|---|---|
| Steam capacity | 3,757 MW (n=50) | 3,990 MW (n=57) |
| Hot-water capacity | 932 MW (n=54) | 1,024 MW (n=68) |
| Cooling capacity | 946 MW (n=40) | 981 MW (n=43) |
| Electrical capacity | 276 MW (n=25) | 314 MW (n=26) |
| Steam production | 4.05M MWh (n=31) | 5.13M MWh (n=57) |

Both are correct. National headline numbers use the **report**; anything by system uses the **file**. Each is labelled.
Never present one as the other.

## Rules for the inventory

- **Coverage is thin.** Of 238 operating systems, 38 answered the 2023 survey (21% of those asked) and 90 (38%) report no numbers at all.
- **Dates vary.** Each row was reported between 2014 and 2023.
- **Yes, No and blank stay separate.** 98 systems say they have no cooling; 99 never answered.
- **Odd values are kept and marked:** two hot-water temperatures that look like steam (Confederation Heights 175 °C, Cape Breton
  University 200 °C), a planned system with a 1970 date, and 15 systems dated exactly 1970.
- **Every chart shows its own n.**
- **Coordinates** come from the source. We geocode nothing.

**Generations**, by supply temperature (`de_hw_supply`):

| Generation | Rule |
|---|---|
| 1st | steam, at any temperature |
| 2nd | water above 100 °C |
| 3rd | 70 to 100 °C |
| 4th | 70 °C or less |
| Thermal source network | near-ground-temperature loop with a heat pump in each building; part of the 4th |

- Only 26 systems (11%) report a temperature: 5 second, 17 third, 4 fourth. They are examples, not a national picture.
- The 94 steam systems are counted separately. "Uses steam" is not the same as "is a 1st generation network".
- We avoid "5th generation", as IEA DHC recommends.

**Fuels.** The file names no main fuel, so we keep every fuel of a system and count single-fuel and multi-fuel systems
separately (42% use several). Fuel amounts are fuel in, not heat delivered; 58 systems report any.

**Capacity factor** = `production ÷ (capacity × 8,760)`. Values above 100% are marked. CEEDC averages 13-20%, because
seasons are short and plants keep spare units.

**By era.** Shares are of the systems that answer that question. Eras with fewer than 5 answers are not drawn. This compares today's systems by
the year they were built. It does not show change over time, and closed systems are missing.

**Source file quirks**, handled in the script and listed in `meta.json`:

- The Metadata sheet's descriptions are 4 rows off from row 60. The script's `FUELS` table has the right match.
- Row 1 is units, row 2 field names, row 3 onward data.
- `municipality_type` mixes upper and lower case, and names have extra spaces and accents. Read and write UTF-8.

**Map.** Lambert conformal conic (49°N, 77°N, −96°). SVG's y axis points down, so `LCC()` flips the sign. After any change, check that
CFS Alert is drawn above Windsor. Outlines come from `geo_json/`; Yukon from Statistics Canada's national file.

## Fuel supply and trade

One pair of bars per fuel, in PJ: made in Canada + imported, against exported + left in Canada.

- **"Left in Canada" = made + imported − exported.** It includes stock changes and losses, so it is not consumption.
- **Canada only.** Statistics Canada appears to record imports where fuel crosses the border, so a province supplied through its neighbour
  shows none (Nova Scotia gas, for example). This is our reading of the table.
- **Conversions:** electricity 3.6 GJ/MWh; propane 25.60 GJ/m³ (assumed). Propane covers only full years, 2019-2025.
- **Hidden cells stay blank**, never zero. Provinces therefore add up to less than Canada for oil and propane.
- **Electricity** uses 25-10-0021 throughout. Table 25-10-0029 differs by more than 2% in 21 of 194 cells, mostly before 2018.
- **No wood.** Statistics Canada publishes no wood fuel series.
- Use the full-table CSV. The coordinate service returned values on the wrong rows for this table.

## Pipelines map

**Incidents:** 2,039 since 2008, from the CER; 594 have a volume. The rest are "not provided" (252) or had no release (1,193).

**Flows:** yearly averages at key points of 19 pipelines, in 1,000 m³ a day. 63 points are mapped; 35 have no
coordinates and are listed instead. **Do not add points together.** Two longitudes at Suffield have the wrong sign in the source and are corrected.

**Methane from gas incidents: at least 1.21 Mt CO₂e since 2008 (range 1.07-1.30).**

```
CO₂e = volume (m³) × methane share (90%; range 80-97%) × 0.68 kg/m³ × 28
```

- Uses 384 incidents with a volume; 231 without one are not counted. One incident (INC2013-146) is 23% of the total.
- The methane share, density and warming value (IPCC AR5, 100 years) are our choices.
- The CER does not say at what pressure volumes are measured. The range does not cover this.
- Burned gas, venting and small leaks are not included.

Only federally regulated pipelines are covered, which leaves out most local gas networks. The page shows points only. Gas and oil volumes
are not comparable in energy.

## Funded projects and programs

**Projects:** 63 district energy projects from the Green Municipal Fund (48 studies, 12 capital, 3 pilots) and 3 from the Canada
Infrastructure Bank.

- **Rule:** GMF sub-sector starts with "District Energy"; CIB name contains "District Energy".
- **Facts and links only** (name, place, type, date, amount). CIB's terms do not allow copying its text, and we could not read GMF's.
- Fuel is GMF's own label. Size is project value, not capacity.
- A study is not a built system, and a CIB commitment is a maximum.

**Programs:** a table compiled by hand and checked 2026-12-15. Each row says whether we read the program's own page or a search
result. We did not confirm whether heat-network pipes qualify for the Clean Technology tax credit. "None found" for ON, NS, NB, SK
and MB rests on web searches. Details and links: [DISTRICT_ENERGY_FUNDING.md](DISTRICT_ENERGY_FUNDING.md).

## Pipe and system costs

**No costs of built Canadian systems were found.** The figures below come from feasibility studies, in the dollars of their year.

| Study | Pipe cost | Basis |
|---|---|---|
| Mississauga, FVB Energy, 2023-03-22, Tables 17 and 19 | $5,300 per trench metre ($1,688-7,182 by phase) | 10,840 m, 4 pipes, 2022 $, accuracy −25% to +50%, no taxes |
| Port Alberni, Farallon, 2012-07-16, Appendix 3 | about $481 per metre (our division) | 3,000 m, 3 pipes |

They differ in decade, setting and number of pipes, so the page does not plot them together.

**Whole systems:** the same two, plus Whitehorse (Stantec, 2010) and Squamish (Compass/FVB, 2010). Shares are our arithmetic on their
line items.

- **None shows district energy cheaper than a boiler without a subsidy or a built-in assumption.**
- They compare against different things: gas or oil boilers (Port Alberni, Whitehorse), low-carbon systems (Mississauga), electric heat (Squamish).
- Mississauga's 82% fuel share also includes water, chemicals and sewer.
- Port Alberni's gas-boiler cost of about $29/GJ is $23.34 ÷ 0.8, from the study's own 20% discount rule.

Supplier named on the page: GF Urecon, the one Canadian pipe maker we found in a short search.

## Policy, barriers and world leaders

Main source: Building Decarbonization Alliance and Dunsky, [*Thermal Energy Networks in Canada*](https://buildingdecarbonization.ca/report/thermal-energy-networks-in-canada/) (2025),
pp. 14-25. This group promotes the technology, so the page also shows evidence against it, such as the 2022 UK survey it cites
(1 in 10 customers paid £2,000 or more).

| Topic | Source |
|---|---|
| Vancouver's mandatory connection | [By-law 9552](https://bylaws.vancouver.ca/9552c.pdf) |
| Planning and tools | BDA/Dunsky, FCM guidebook, Boltzmann Institute, *Two Pathways* summary, IEA DHC, Quest |
| Denmark | [RAP, 2025](https://www.raponline.org/wp-content/uploads/2025/01/RAP-Oxenaar-Making-Europes-homes-Hygge-January-2025.pdf) |
| Sweden | [Stockholm Environment Institute](https://www.sei.org/publications/swedish-heat-energy-system-new-tensions-and-lock-ins-after-a-successful-transition/) |
| Germany | [Clean Energy Wire](https://www.cleanenergywire.org/news/germany-connect-100000-buildings-district-heating-annually) |
| Finland | [Hitachi Energy](https://www.hitachienergy.com/us/en/news-and-events/features/2024/03/fortum-to-use-waste-heat-from-data-centers-to-heat-premises-and-homes) |

Figures such as "70% of Canadians live where networks could serve them" (McMaster University) are technical potential, not forecasts.

## Limitations

- **What the data can't tell us:** whether district energy saves energy or emissions. CEEDC says its data cannot answer this, so
  **the page makes no savings claim from it**. Cost and emission figures come from outside sources and are labelled.
- **What we assumed:** the generation rules at the boundaries, the methane values, and the energy content of propane.
- **What would change the answer:** higher survey response, costs from built systems, or CER confirmation of its volume basis.
- **Age:** the inventory shows Confederation Heights at 175 °C. It has since been converted to low temperature.

## Pipeline and refresh

| Script in `Python/` | Output in `districtenergy_json/` |
|---|---|
| `district_energy_etl.py` | `facilities`, `ief_context`, `aggregates`, `canada_outline`, `meta`, `report_2023`, `projects` |
| `district_funders_etl.py` | `funded_projects` |
| `fuel_trade_etl.py` | `fuel_trade` |
| `pipeline_etl.py` | `pipelines` |

```bash
# 1. Download both CEEDC workbooks into districtenergy/raw/ from the dashboard's "Download data"
PYTHONIOENCODING=utf-8 python Python/district_energy_etl.py   # 2. then read the checks it prints
python Python/district_funders_etl.py
python Python/fuel_trade_etl.py                                # about once a year
python Python/pipeline_etl.py --refresh                        # the CER updates incidents every quarter
```

- **Files kept by hand:** `districtenergy/curated/` (`report_2023.json`, `projects.json` with its `reviewed` date, `gmf_capacity.json`).
- The page text, funding table and costs also need a review by hand.
- `districtenergy_json/` is gitignored on `main` and published on `gh-pages`.
