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

## Ontario residential deep-dive (published 2026-12-08)

Added to `ceud.html` for **Residential + Ontario** only: a section of 38 charts in
five parts (stock & size, heating, cooling & hot water, appliances, emissions &
end-use), each with a plain note and an advanced "How this is calculated", plus a page
methodology (simple and advanced). Chart engine: `assets/ceud-charts.js`
(`CeudCharts.mount(container, spec)`, no dependencies).

**Pipeline:** `Python/ceud_residential_on.py` (imports the downloader and parser from
`ceud_etl.py`) reads all 41 Ontario residential tables of the CEUD 2023 release and
writes `ceud_json/res_on_detail.json` (about 253 KB): `tables` (every table, parsed;
dash cells `null`), `derived` (grid intensity, GHG including electricity, energy per
appliance, weather-adjusted heating, the 44-cell archetype table) and `checks` (10 of
10 reconciliations pass, largest difference 0.001). Run `python Python/ceud_residential_on.py`
(`--refresh` re-downloads). `ceud_json/` is gitignored on `main`: the file must be added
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
  National Inventory Report 1990-2024, Annex 7, Table A7-7 (Ontario), **consumption**
  basis; published for 2005, 2010, 2015, 2019-2023, other years linearly interpolated
  and hatched on the page. Our non-electric total is within 2.3% of NRCan's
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

**Open:** publish (`res_on_detail.json` + `ceud.html` + `assets/ceud-charts.js` to
`gh-pages`); "why energy changed" bridge chart not built; other provinces and sectors;
confirm Canadian ENERGY STAR thresholds; investigate the 1.37 thermal-need ratio.

**Review fixes (2026-12-08):** charts draw at real pixel width (no stretched text; hover maps to the right year); thermal-need, system-share, emissions and end-use panels are 2×2; every chart has CSV and PNG export; colours: fossil = orange/red/brown, electricity/heat pump = blue/green, wood = dark green. Older sections: "Where the energy goes" is two separate donuts; region small multiples show energy (or GHG) per household; ranked bars show total and per household side by side (Canada as a grey reference on per-household only). Older trend/equipment charts now also draw at real pixel width and redraw on resize (2026-12-08). Building types carry small home icons (own shapes, inline sprite) in legends and Ontario panel titles.
