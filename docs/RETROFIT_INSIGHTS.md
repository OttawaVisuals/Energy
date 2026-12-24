# Retrofit Insights

**Page:** [retrofit-insights.html](../retrofit-insights.html) · **Live:** https://ottawavisuals.github.io/Energy/retrofit-insights

What worked across Canada's home retrofits, and where programs could look next. It covers the
same **1,541,128 matched homes** as Retrofit Explorer. Matching, units and flags are explained in
[RETROFITS.md](RETROFITS.md).

**Savings are modelled, not metered.**

## Data sources

| Source | Used for |
|---|---|
| [NRCan EnerGuide / ERS](https://open.canada.ca/data/en/dataset/0a7619fd-2ffe-44b5-9027-3dfcec0866fd) | homes, energy, emissions, measures |
| [Statistics Canada, 2021 Census Profile](https://www12.statcan.gc.ca/census-recensement/2021/dp-pd/prof/index.cfm?Lang=E) | dwellings, income, home value, repairs needed, by postal area (FSA) |
| [ECCC Climate Normals](https://climate.weather.gc.ca/climate_normals/) | heating and cooling degree days, base 18 °C |
| [ECCC social cost of carbon](https://www.canada.ca/en/environment-climate-change/services/climate-change/science-research-data/social-cost-ghg.html) | value of emissions saved |
| AHRI certificates | heat pump ratings, section 06B |
| [Retrofit Canada case studies](https://retrofitcanada.com/case-studies) | deep retrofit examples |

## Method by section

**What makes a retrofit succeed.** Uses only homes with at least one tracked measure. Homes with
none are counted but left out, because their small "savings" are mostly audit noise.

**Program eras.** ecoENERGY (2007-2012), no program, Greener Homes (2021-2024), by year of the first audit.

**Emissions value.** Tonnes saved a year × $80 (2024 federal carbon price) and × $266 (ECCC social
cost of carbon, 2024, in 2021 dollars). The consumer carbon charge ended on 2025-04-01, so the first is an illustration.

**Energy equivalents.** Homes powered: total kWh saved ÷ average household use (CEUD, 2023).
Electric car distance: 19 kWh per 100 km, one illustrative value.

**Peak demand.** Change in design heat loss, for homes that heated with electricity before the
retrofit. This is heat, not metered electric demand, and it misses the gain from a heat pump's efficiency.

**Participation.** Audited homes since 2004 ÷ dwellings in the 2021 Census. Compare areas with
it; do not read it as an exact share. Hidden where an area has fewer than 1,000 dwellings, is not in the census, or
the ratio is above 1. Reported for 1,542 of 1,685 areas.

**Opportunity score** (areas with 30 or more homes; readers can change the weights):

```
score = 100 × ( 0.375 × rank(energy intensity before)
              + 0.25  × rank(emissions before)
              + 0.125 × rank(share of homes built by 1980)
              + 0.25  × (1 − rank(participation)) )
```

`rank` is the percentile among eligible areas. The weights are our judgement.

**Who takes part.** Areas are split into five groups with equal numbers of households, by:

| Measure | Cut points |
|---|---|
| Median household income (2020) | $67,000 · $77,500 · $86,000 · $103,000 |
| Median dwelling value (2021) | $280,000 · $400,000 · $552,000 · $800,000 |
| Homes needing major repairs (2021) | 3.8% · 5.2% · 6.5% · 8.1% |

- Repairs are reported by the household, not inspected. The rate is hidden below 1,000 households (1,544 of 1,636 areas remain).
- Areas with no audits stay in the repairs group's participation figure.
- Participation falls from 14.6% (fewest repairs) to 10.9% (most). Rural areas need more repairs and also have less
  access to auditors, so this does not show that condition is the cause.

**Heat pump ratings (06B).** COP at 5 °F against capacity kept at 5 °F, for 7,314 of 15,148 units (67.8% of
installations); the rest lack a rating. Units are also **screened** against the US DOE Cold Climate Heat Pump
Challenge. Only COP at 5 °F, capacity ratio, HSPF2 and refrigerant can be checked from published ratings, so a unit
can "pass the screen", never "meet the Challenge". Four certificates (three models) pass.

**Deep retrofit examples.** 41 Canadian home projects from Retrofit Canada, collected 2026-08-25. Seven were left out: six
non-residential and one outside Canada. Eleven report savings above 100% because of solar. Projects chose to be
listed, so they show what is possible, not what is typical. They are never mixed with the audit figures. Terms allow reuse with credit to
Retrofit Canada.

## Pipeline

```bash
python Python/build_fsa_audit_totals.py       # all audited homes per area
python Python/build_insights.py               # -> insights_json/ (most of the page)
python Python/build_hp_equipment_insights.py  # -> hp_ahri_scatter.json, cchp_screen.json (06B only)
python Python/retrofit_casestudies_scrape.py  # -> retrofit_casestudies_json/_all.json
```

- Run the first two after the ERS parquets change (Steps 1 to 1c in [RETROFITS.md](RETROFITS.md#pipeline)).
- **The third is separate and easy to miss.** Run `HeatPump/pipeline/build_hp_units_joined.py` and `screen_cchp.py` before it.
- `build_insights.py` also reads `census_json/fsa_census.json`, `climate_json/fsa_climate.json` and `utility_rates_reference.json`.
- The page also reads `geo_json/` and `province_json/CA.json`. Text figures are filled from the same files, so
  they follow a rebuild.
- Thresholds, cut points and definitions are written to `insights_json/meta.json`.

## Limitations

- **What the data can't tell us:** metered savings, or the income of the people who took part. Income and value describe
  the **neighbourhood**.
- **What we assumed:** the score weights, a carbon price applied to every year, and today's utility rates.
- **What would change the answer:** household-level income, metered data, or a random sample of homes.
- **Provinces drive many patterns.** Heat pumps look more common in lower-income areas mainly because Quebec and Atlantic
  Canada install more of them.
