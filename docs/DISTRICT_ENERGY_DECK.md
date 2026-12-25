# District Energy deck

Status: **draft, internal only.** Written 2026-12-11. Files live in `slides/`; the border-gas ETL is `Python/border_gas_crossings.py`.
Related: [DISTRICT_ENERGY.md](DISTRICT_ENERGY.md) (the web page this deck draws on), [DESIGN_PROCESS_SOURCES.md](DESIGN_PROCESS_SOURCES.md) (design-stage slides), [CONSTRUCTION.md](CONSTRUCTION.md) (build time).

## Purpose

Show how district energy could meet some federal priorities, what the barriers are, and (written by Simon, not here) propose a program to help. Two audiences, as everywhere in this repo: general and technical. Every slide carries its source and its limits in the footnote and the speaker notes.

## Build

`python slides/build_deck_editable.py` writes `slides/district_energy_deck_editable.pptx`: native text boxes, tables and charts, plus **one picture** (the border-crossings map). Slides are built in code order, then reordered at the end by title prefix, so a renamed or missing slide fails the build instead of shifting the order silently. `district_energy_deck.pptx` (all pictures) is the 2026-12-09 version and is stale.

## Slide order (15 slides, 2026-12-11)

| # | Slide | Origin |
|---|---|---|
| 1 | Title | new; bracketed placeholders |
| 2 | Gas supplies about two-thirds of building heat | CEUD 2023 |
| 3 | Most crossings export gas; the Maritimes crossing imports | new, see below |
| 4 | Federal priorities | PM releases 2025-09 to 2026-05 |
| 5 | Where district energy could answer a priority | new; **our argument** |
| 6 | TochLight biomass CHP | placeholder, Simon |
| 7 | Countries comparison | CEEDC, RAP, DBDH |
| 8 | FCM GMF projects | placeholder, Simon |
| 9 | Barriers are mostly not technology | BDA + Dunsky 2025 |
| 10 | Rarely on the drawing board | IDEA, HPAC, UBC |
| 11 | Design stages | see DESIGN_PROCESS_SOURCES.md |
| 12 | How long design takes | Guelph, Vermont templates |
| 13 | Build time, as context | CMHC via HMIP |
| 14 | Proposed program | placeholder, Simon |
| 15 | Closing ask | placeholder, Simon |

Story: slides 2 to 5 are why now and what Ottawa wants; 6 to 8 what is possible; 9 to 13 what blocks it; 14 and 15 the ask.

## Border-crossings map (slide 3)

**Pipeline:** `Python/border_gas_crossings.py` -> `slides/border_gas_crossings.{json,csv}`, `slides/border_gas_lines.geojson`; `slides/border_gas_map_slide.py` -> `border_gas_map_slide.png` (full slide, scratch) and `border_gas_map_only.png` (the picture used in the deck). Cache in `Python/border_gas_cache/` (gitignored).

**Volumes (measured):** CER *Pipeline Throughput and Capacity Data*, natural gas files for TC Canadian Mainline, Foothills, Alliance, Westcoast, TQM and M&NP (Open Government Licence - Canada). Each row is one day, so annual GJ is the sum of the year's daily GJ/d and annual m3 is the sum of 1000 m3/d x 1000. Net = exports minus imports. 2025 is the latest complete year; data run to 2026-09-30.

**Partial years are excluded and printed, not dropped silently** (2026 has 273 of 365 days; Niagara import 2012, Iroquois import 2018, Emerson II import 2010 and St. Clair 2010 and 2017 also start or end mid-year).

**Crossing sites:** 13 CER key points grouped into 11 sites (Emerson I and II; Chippawa and Niagara). 10 sites have a complete 2025. St. Clair stopped reporting 2017-10-31.

**Result (2025):** Kingsgate BC 997 PJ net export, Emerson 740, Alliance border 684, Huntingdon 505, Iroquois 200, Monchy 175, East Hereford 154, Philipsburg 27. Net imports: Niagara 288 (largest *shown*, see the StatCan cross-check), Baileyville ME / St. Stephen NB 61. At Baileyville, exports fell from 106 PJ (2006) to 0.1 PJ and imports rose from 0.7 PJ to 61 PJ.

**Lines:** CER "Canadian Pipeline" polylines, 231 features, hosted on ArcGIS Online (item `4e036b4f61a142a49e402bd781087876`, a third-party copy, last modified 2022-07-12). 26 features are named systems; 9 are gas systems and are drawn. The other 205 are unnamed and not used. Geometry is CER-"generalized" and Canada-only.

**Outlines:** Natural Earth 1:50m admin-1 (public domain).

### Cross-check against Statistics Canada (added 2026-12-11)

StatCan table 25-10-0086-01 (*Natural gas supply and disposition, monthly*, 2016-01 to 2026-09; replaces 25-10-0029 and others), full-table CSV, gigajoules x scalar (thousands), 2025 with all 12 months, our sums:

| | PJ, 2025 |
|---|---|
| New Brunswick imports from the US | **61** (CER Baileyville import: 60.7, so the two sources agree) |
| Nova Scotia receipts from other provinces | 25 (equal to NB's deliveries to other provinces, 25) |
| New Brunswick deliveries to its own consumers | 19 |
| Ontario imports from the US | **1,051** |
| Ontario receipts from other provinces | 958 |
| Ontario exports / deliveries to other provinces | 245 / 423 |

- The "about half of Ontario's gas is imported from the US" claim in the IDEA Ontario white paper holds in this table: 1,051 / (1,051 + 958 + 2 production) = 52% (storage withdrawals left out).
- **Border counts are not origin.** Ontario is a transit hub (it also exports 245 PJ and passes 423 PJ to Quebec). Our working explanation, not confirmed by the table, is that some Western Canadian gas leaves at Emerson and re-enters in Ontario.
- **Our map under-shows Ontario.** Niagara is 288 PJ net import, but StatCan has Ontario at 1,051 PJ from the US: Vector, Great Lakes and other crossings have no CER volume file. The slide therefore says Niagara is the largest net import *shown*, and states the StatCan total.

### Decisions and why

- **Points plus lines, not points only.** Earlier we believed no open route lines existed (the District Energy page says so). We then found this layer. Chosen over schematic lines we would draw ourselves because it is CER's own geometry.
- **Rejected sources:** NACEI "Natural Gas Pipeline" layer is 99 border-crossing *points* (2017 snapshot, only ~30 have volumes, some province labels wrong), not lines. CanVec pipelines are patchy (New Brunswick has 20 segments, 1 gas, newest 1992, no M&NP). CER and CAPP pages offer images only.
- **Brunswick Pipeline excluded** from crossing totals: its gas enters M&NP, so adding it to Baileyville risks double counting. This is our assumption; CER does not say.
- **Net, not gross, sets the bubble.** Baileyville and several others flow both ways over the years.

### Limits (what the data can't tell us, what we assumed, what would change the answer)

- Flow at a key point is not use in a province. Baileyville is not proof of all Maritimes supply, and the slide title says "crossing".
- CER flows are not customs records. NGTL has no border key point; Vector and other crossings have no CER volume file and appear as lines only. The gap is large: Ontario's US imports are 1,051 PJ (StatCan) against 288 PJ at Niagara on the map.
- Lines are generalized, Canada-only, not to scale. They stop at the border.
- **Open: the line layer's licence is unconfirmed.** The ArcGIS item has no licence text. CER data is normally OGL-Canada but this copy is third-party. Keep the deck internal until CER confirms; fall back to schematic lines if CER says no.
- Would change the answer: a CER-published line layer, or CER confirming how Brunswick volumes are counted.

## Slide 5 (priorities -> district energy)

Our argument, not federal statements: none of the releases reviewed mentions district energy. The right column says what the deck can back up. Electricity and jobs rows are hypotheses; the faster-building row says no evidence found. The energy-security row says gas "now enters the Maritimes from the US", which is stronger than the crossing data alone supports: soften or back it up before presenting.

## IDEA Ontario white paper (read 2026-12-11)

*District Energy: A Smarter Way to Meet Ontario's Growing Demand for Electric Heat* (IDEA, November 2026, 17 pages; provided by Simon, public status and quoting terms unchecked). Advocacy by the industry association, modelled, Ontario and existing systems only. Usable for slide 5's electricity row as "IDEA estimate": electrifying Ontario's 62 existing systems (4,955 MW installed) on an electric-first basis adds about 826 MW at peak, against about 1,376 MW for individual heat pumps (COP 3.0) and 4,129 MW for resistance heating. Avoided system cost: **$740M a year vs heat pumps** (use this one), $2,468M vs resistance. **$701M of the $740M is avoided capacity**, which assumes the district system draws zero at the grid peak by burning its retained gas boilers. Enwave Toronto case: about 6 MW of district heat pumps vs 9 MW (in-building heat pumps) or 18 MW (electric boilers), reported by Enwave. Program routes for Simon's section: a long-term IESO capacity contract, or an eDSM program. Heating is only 4.3% to 8.6% of Ontario's forecast demand growth to 2050 (IESO 2026 outlook).

## Not used

IDEA2026 (Ottawa, 2026-06-23 to 26) proceedings are on IDEA's Learning Center for registered attendees. Not public, so nothing from them is in the deck. Simon builds any slide from them from his own notes, citing the session as presented.

## Open items

1. Confirm the line-layer licence with CER.
2. Simon: slides 6, 8, 14, 15. Check TochLight and GMF reuse terms before embedding.
3. Not yet merged: design stages and design time (slides 11 and 12). One is 31 shapes, the other 62 (a Gantt chart); merging would be unreadable. Cut one, or keep both.
4. No `.pptx` renderer in the dev environment (no LibreOffice): layout verified by shape bounds and the PNG only. Open in PowerPoint and check slides 3 and 5.
5. Slide 3 label for the Baileyville bubble sits close to the East Hereford bubble (cosmetic).
6. Update the Maritimes wording on slide 5 (see above).
7. Slide 5's electricity row could cite the IDEA Ontario white paper (see above) once its public status is checked.
