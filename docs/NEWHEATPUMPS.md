# New Heat Pumps

**Page:** [newheatpumps.html](../newheatpumps.html) · **Live:** https://ottawavisuals.github.io/Energy/newheatpumps

What is on the federal National Heat Pump Rebate eligible list, how those products
rate, and how many owner households could use the rebate.

## Data flow

```
NRCan SPL "Download all (CSV)" (HP_NHPR)      ENERGY STAR Socrata w7cv-9xjt (CSV export)
HeatPump/data/raw/nrcan/nhpr_eligible_products_2026-11-10.csv     HeatPump/data/raw/energystar/es_heat_pumps_2026-11-10.csv
                       \                         /
              HeatPump/pipeline/build_nhpr_eligible.py   (join on AHRI number)
                       |                         \
   HeatPump/data/interim/nhpr_eligible_joined.csv   newheatpumps_json/{summary,scatter}.json  -> newheatpumps.html

StatCan census 98-10-0056 + tenure            HeatPump/pipeline/build_rebate_pool.py
                                              -> newheatpumps_json/rebate_pool.json
```

Raw files and outputs are gitignored. `deploy.sh` publishes `newheatpumps_json/`.

## Sources and rights

- **Eligible list:** NRCan Searchable Product List, a list of product identifiers. The page
  gives no reuse terms, only an accuracy disclaimer. We cite the source. It is not NRCan's
  heat pump calculator, whose licence is restrictive.
- **Ratings:** ENERGY STAR Certified Air-Source Heat Pumps. U.S. public domain under the
  [EPA data licence](https://edg.epa.gov/EPA_Data_License.html), checked 2026-12-23.
- **AHRI Directory: not used.** Its terms bar using public-site data in software or databases.
- **Program facts:** ECCC program page dated 2026-11-05: $2,000 flat; up to $10,000 below
  median income; retroactive from 2026-11-01; portal early 2027; closes March 2034;
  parameters not final.

## Match results (files of 2026-11-10)

- List: 179,620 rows, 178,954 distinct AHRI numbers; 163,692 ccASHP, 15,262 GSHP;
  112,413 Active, 66,541 Archived.
- ENERGY STAR: 284,449 rows; 12 with no AHRI number are excluded and counted.
- Match, air-source only: Active 92,815 of 97,151 (95.5%); Archived 12,099 of 66,541
  (18.2%); all 104,914 of 163,692 (64.1%). The ratings file has no ground-source units.
- Active matched medians: 32,400 BTU/h at 47 °F, COP 1.96 at 5 °F, HSPF2 9.0.

## Charts

- Histogram buckets: capacity 3,000 BTU/h, COP 0.1, HSPF2 0.5, open at both ends.
- Scatter: COP at 5 °F against capacity maintenance (`Heating Capacity at 5°F` ÷ `at 47°F`).
  One dot per distinct (capacity, maintenance, COP, compressor type), sized by number of
  AHRI numbers. Maintenance above 1.30 or COP above 3.0 is excluded and counted.
- Counts are per **AHRI number** (a certified outdoor + indoor combination), not units sold.
  Rebadged brands each carry thousands of numbers, so the brand chart counts **distinct
  outdoor models**.
- The comparison line (all ENERGY STAR units sold in Canada) includes models that are not
  cold-climate.
- "Include archived" leans toward products ENERGY STAR still certifies.

## Rebate pool by postal area

- **Base rebate:** all owner households (Census 2021 tenure). CRA data has no tenure.
- **Higher tier:** owners × the area's share of households under a provincial income cut.
  This is an **upper bound**: no census table splits income by owner and renter, and owners
  earn more on average.
- **Thresholds:** the program's 2025-dollar limits equal census 2020 median after-tax income
  × 1.1985 in all 65 province × household-size cells, so we deflate them by that factor.
  One cut per province is set where the all-household distribution equals the size-weighted
  share (about 49.7-49.9%).
- 20 postal areas are left out because their census values are suppressed.

## Limitations

- **What the data can't tell us:** sales, installed units, real-world efficiency, which
  products households pick, or whether archived products stay eligible.
- **What we assumed:** ENERGY STAR's figures equal the AHRI certificate. In a check of 3,447
  models, 5 °F capacities agreed within 2%. Ratings are lab-rated, not field-measured.
- **What would change the answer:** a refreshed NRCan list, final program rules, or a rule
  that excludes archived products.
- Unmatched list entries stay in the counts with no rating.

## Refresh

Download both raw files again, update the dated file names, and run
`build_nhpr_eligible.py`. Run `build_rebate_pool.py` only if the thresholds or census change.
Raw census file: `HeatPump/data/raw/statcan/98100056_en.zip` (5.6 GB unzipped).
