# Construction Tracker

**Pages:** [construction.html](../construction.html) · [buildtime.html](../buildtime.html) (construction length)
**Live:** https://ottawavisuals.github.io/Energy/construction

Canadian building permits, housing starts, investment, costs and build times, for Canada, the
provinces and the main metro areas (CMAs). City permits in full detail are in the
[Permits Explorer](PERMITS.md).

## Contents

- [What it shows](#what-it-shows)
- [Data pipeline](#data-pipeline)
- [Rules for the main series](#rules-for-the-main-series)
- [How long it takes to build](#how-long-it-takes-to-build)
- [City permit records beside CMHC](#city-permit-records-beside-cmhc)
- [Project timelines](#project-timelines)
- [City permit summary](#city-permit-summary)
- [Green building figures](#green-building-figures)
- [Limitations](#limitations)
- [Refresh](#refresh)

## What it shows

| Section | Data | Source |
|---|---|---|
| Headline, pipeline, what's being built | permits, starts, under construction, completions | Statistics Canada, CMHC |
| Builder confidence | CHBA Housing Market Index, 0-100, 50 = neutral | CHBA |
| Did it sell? | homes sold and unsold | 34-10-0149 |
| How long it takes to build | months from start to completion | CMHC, city permits |
| What it costs | new, renovation and transfer costs since 1961; renovation prices; cost by trade | 36-10-0677, 18-10-0286, 18-10-0289 |
| Metro areas | comparison table with rental vacancy | 34-10-0127 and others |
| Inside one city | summary of nine cities' permits | city portals |
| Rate cycle, net new supply, can we build it? (Advanced) | interest rates, demolitions, jobs, vacancies, wages | Bank of Canada, Statistics Canada |
| How green is what we build | EnerGuide ratings, Greener Homes, Net Zero labels, LEED, large-building energy | NRCan, CHBA, CaGBC, Ontario |

## Data pipeline

| Script in `Python/` | Source | Output in `construction_json/` |
|---|---|---|
| `construction_etl.py` | Statistics Canada 34-10-0292 (permits), 0293 (investment), 0151, 0154, 0158, 0148 (CMHC housing) | one file per area, `meta.json` |
| `construction_context_etl.py` | 18-10-0205 (new home prices), 17-10-0009 (population), 14-10-0355 (jobs), 14-10-0442 (vacancies), 34-10-0145 (mortgage rate), 18-10-0286, 18-10-0289, 36-10-0677, Bank of Canada | `context.json`, `bcpi.json` |
| `construction_time_etl.py` | [CMHC Housing Market Information Portal](https://www03.cmhc-schl.gc.ca/hmip-pimh/) | `ctime/` |
| `municipal_permits_etl.py` | nine city portals | `municipal.json` |
| `city_build_time_etl.py` | six city portals | `city_build.json` |
| `calgary_project_timelines.py`, `winnipeg_project_timelines.py` | city permits, trade permits, inspections | `<city>_project_timelines.json` |
| `ewrb_etl.py` | Ontario EWRB (large-building energy) | `ewrb.json` |
| `cagbc_leed_etl.py` | CaGBC project list, exported by hand | `cagbc.json` |
| `cited_figures_verify.py` | figures copied by hand into `cited_figures.json` | `programs.json` |

EnerGuide ratings come from `newhomes_json/`, made by the [New Homes](NEWHOMES.md) pipeline.

## Rules for the main series

- Dollars are stored in millions. Unadjusted series appear only when no seasonally adjusted one exists.
- Permits and investment start in 2017-2018, when Statistics Canada redesigned those surveys. CMHC series start in 1990.
- **Under construction and completions end in December 2022 for Canada and the provinces.** CMHC stopped them; its own portal
  marks them "archived". Metro areas continue.
- **Costs since 1961** (36-10-0677) are provincial, so metro views show their province.
- **Renovation prices by project** (18-10-0286) exist for metro areas only, so that card has its own picker. PEI has none.
- **Cost by trade** (18-10-0289) starts in 2017. The index is plotted as published, 2023 = 100.
- **Job vacancies** (14-10-0442) are not seasonally adjusted. Read the trend, not single quarters.
- **Homes sold** has no provincial data. The Canada view shows the total of all metro areas.
- **Rental vacancy** is yearly (October); the columns beside it are monthly.
- **CSV and PNG buttons** export the full series behind a chart. Charts not built with `dataTable()` have none.

## How long it takes to build

**In plain words:** months from pouring the foundation to a finished home, by month since 1990. In Canada's metro
areas, detached houses went from about 5 months (1990) to about 9 (2025), and apartment buildings from about 11 to 23.
The figure for all homes went from about 8 to 19, partly because more apartments are built now.

- **Source:** CMHC tables 1.2.7 (dwelling type) and 1.2.8 (intended market), with completions. Metro areas only.
- **Definition:** CMHC publishes none. We read it as the average months from start to completion. Not verified.
- **12-month average:** weighted by completions: `sum(months × completions) ÷ sum(completions)`.
- **Small numbers:** a point needs 20 completions, and a 12-month point also needs 6 months of data.
- **0.0 means not recorded.** CMHC shows 0.0 for all of 1992-1993 and some other months. We blank 8,660 of these.
  CMHC's own totals still average them in, so some totals are too low. We show totals as published.
- **Gaps:** Brantford and Sherbrooke start in 2007; Montréal and London in 1998. Windsor has no data from 2023-01 to 2025-06.
- **PEI has no metro area, so no data.** "Ottawa" is the Ontario side of Ottawa-Gatineau.

**Check:** Toronto completions match Statistics Canada 34-10-0154 in all 438 shared months.

## City permit records beside CMHC

Build time and size from cities' own permits for **new homes**, in Calgary, Edmonton, Winnipeg, Halifax, Toronto and
Mississauga. Vancouver, Ottawa and Montréal publish no completion date.

**The clocks differ.** CMHC times foundation to finished home. A permit runs from issue to closing, and some cities close it long
after move-in. Compare the trends, not the levels.

- **Weighting:** by homes and by completion year, like CMHC. The median is the default; the average is CMHC's statistic.
- **Included:** permits for new homes that finished. Cancelled, expired, withdrawn and dormant permits are left out and counted.
- **End date:** Edmonton uses occupancy, the others the closing date.
- **Dwelling types** follow CMHC. Duplexes, multiplexes, stacked townhouses and homes in mixed-use buildings count as apartments.
- **Small numbers:** cells under 20 permits show no value. "All types" shows only if every type with 10% or more of the homes does.
- **First year shown:** late enough that slow builds could appear (first full year plus the 95th-percentile build time).
- **Clean-up years hidden:** years where over a third of closings came more than 5 years after issue. Toronto houses 2025-26 and
  apartments 2024-26; Winnipeg row homes 2026.
- **House size:** median floor area per detached home, 400-15,000 ft² only. Halifax and Winnipeg publish none. We assume
  Toronto's `RESIDENTIAL` field is gross floor area.
- **Apartment size:** median homes per permit with 5 or more homes.

2025 medians for detached homes, against CMHC's metro average: Calgary 6.6 and 7.5 months, Edmonton 7.2 and 7.1, Halifax 11.9 and
8.8, Winnipeg 15.0 and 8.4, Mississauga 24.3 and 13.6 (Toronto metro).

## Project timelines

On `buildtime.html`: the building permit and its trade permits on one timeline, where day 0 is the day the building permit
was issued. New construction only.

| | Calgary | Winnipeg |
|---|---|---|
| Datasets | building `c2es-76ed`, HVAC `cdrc-r4u8`, plumbing `5pvv-k7hn`, electrical `vxgy-id5s`, gas `tg24-jt7r`, inspections `8ced-xbvn` | building `it4w-cpf4`, trades `urbd-qygv` |
| Years available | 2018-2026 | 2011 on |
| Default years | 2019-2024 | 2011-2018 |
| Why | trade data is partial in 2018; slow builds are still missing for 2025-2026 | few trade closing dates after 2018 (82% in 2019, about 1% from 2021) |
| Not available | trade permits for most houses | inspections, gas, HVAC permits for houses |

**Method**

- Trade permits are matched to buildings by address, within 450 days of issue; the nearest wins. We have not checked matches by hand.
- Calgary also uses every address in `locationaddresses`. Winnipeg uses only new-build trade permit types.
- Length of a trade = last closing date − first issue date, over all its permits for that building.
- Summaries use only buildings where every trade permit is matched and closed. Cells under 10 buildings are hidden.
- Winnipeg row houses show no lengths: several permits share one address.

**Medians in the default years**

| Building class | Buildings | All trades closed | Build (days) | HVAC or mechanical (days) | Share |
|---|---:|---:|---:|---:|---:|
| Calgary, 3 or more homes | 2,697 | 2,254 | 372 | 148 | 45% |
| Calgary, 2 homes | 97 | 70 | 410 | 190 | 52% |
| Calgary, 1 home or blank | 47,127 | 336 | 225 | 124 | 65% |
| Calgary, non-residential | 865 | 301 | 417 | 180 | 46% |
| Winnipeg, multi-residential | 301 | 209 | 531 | 332 | 68% |
| Winnipeg, non-residential | 683 | 269 | 348 | 225 | |

- Each figure is its own median, so a row does not describe one real project.
- **Calgary's single houses rest on 336 of 47,127 buildings (0.7%)** and are not typical.
- 395 of Calgary's 2,254 larger buildings look like re-issued permits. Without them the build is 381 days and HVAC 41.9%.
- Winnipeg detached houses: 484 days, with electrical work over 254 of them.

**HVAC by building size.** Median HVAC length by number of homes (3-5, 6-11, 12-29, 30-99, 100+). Boxes show the 25th to 75th
percentile and whiskers the 10th to 90th. In Calgary, small buildings usually file one HVAC permit per home and large ones file
a single permit, so sizes are not directly comparable. The 100+ group has 65 buildings. Winnipeg has too few buildings for yearly figures by size.

## City permit summary

`municipal.json` covers nine cities from 2017, so that they can be compared. Mississauga appears with Toronto because it is part of that metro area.

| City | Source type | Panels beyond areas and work type | Watch out |
|---|---|---|---|
| Vancouver | API | approval time, who files | contractor named on about 62% of permits |
| Toronto | CKAN | | about 45% of costs are placeholder text, so dollar totals are too low; compare on homes. Active and cleared permits are combined |
| Calgary | Socrata | approval and build time, who files, cost per home | applicant on about 66%, contractor on about 60% |
| Edmonton | Socrata | build time, cost per home | occupancy dates only since 2022; city withholds names |
| Mississauga | ArcGIS | approval and build time, cost per home | new buildings only; area is in m² |
| Ottawa | yearly Excel files | who files (contractor), cost per home | declared values follow standard rates, not real costs |
| Montreal | CKAN | approval time | no cost published; ranked by number of permits |
| Halifax | ArcGIS | approval and build time, cost per home | no coordinates; area is in m² |
| Winnipeg | Socrata | approval and build time, who files | no cost published; way of counting homes changed 2022-11-14 |

- **City limits are not metro areas.** Vancouver is about 40% of its metro's permit value and Toronto about 50% of its new homes.
  Calgary holds about 88% of its metro's population. The card shows the current ratio.
- **Names** appear only with 20 or more permits, so private owners are not shown.
- **Approval times** are medians, because a few very slow permits would distort an average.
- Toronto has a `BUILDER_NAME` field but only 2.2% of a 6,000-row sample is filled, so it is not used.

Record start dates and permit-level detail are in [PERMITS.md](PERMITS.md).

## Green building figures

- **EnerGuide ratings** cover only new homes that were evaluated. Years under 30 evaluations are hidden, and a section
  needs three usable years (Quebec has two).
- **Greener Homes, CHBA Net Zero and the Housing Market Index** are copied by hand, because the publishers offer no data file.
  `cited_figures_verify.py` checks that each figure is still on its source page. The index has regional scores only from
  2024 Q2, none for Quebec, and none for multi-family homes in Atlantic Canada.
- **LEED and Zero Carbon:** 9,952 LEED registrations (7,541 certified) and 461 certified Zero Carbon buildings, exported from the public
  search at `leed.cagbc.org`. CaGBC's terms do not mention reuse of the list.
- **Ontario EWRB** is reported by owners and published unchecked. We use 27,685 of 30,693 rows for 2018-2024. Left out: 2,776
  with no weather-normalized value, 195 at zero or below, and 37 above 20 GJ/m². Types with under 20 rows in a year are hidden. Reporting
  buildings grew from 534 to 6,739, so part of any change comes from the sample.

## Limitations

- **What the data can't tell us:** when work was physically done (closing dates are administrative), build times outside metro areas,
  or envelope work.
- **What we assumed:** CMHC's meaning of construction length; that address matches are right; that buildings with every trade closed resemble the others.
- **What would change the answer:** a CMHC definition, a city key linking trade permits to buildings, or more cities publishing occupancy dates.

## Refresh

```bash
cd Python
python construction_etl.py             # --refresh downloads again
python construction_context_etl.py
python municipal_permits_etl.py
python ewrb_etl.py
python construction_time_etl.py        # about 80 minutes: the CMHC server is slow
python city_build_time_etl.py          # about 5 minutes; --only <city>
python cited_figures_verify.py         # exits 1 if a figure is out of date
python cagbc_leed_etl.py               # needs project_profile.csv, exported by hand
python calgary_project_timelines.py    # by hand, not scheduled
python winnipeg_project_timelines.py   # by hand, not scheduled
```

`.github/workflows/construction-refresh.yml` runs monthly (the 20th, 14:00 UTC) and publishes to `gh-pages`. The CMHC, city
build-time and cited-figure steps may fail without stopping the run; the last good files stay in place. The last three scripts above are not in it.
