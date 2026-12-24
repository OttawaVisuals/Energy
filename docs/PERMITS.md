# Permits Explorer

**Page:** [permits.html](../permits.html) · **Live:** https://ottawavisuals.github.io/Energy/permits

Nine Canadian cities' building permits at permit level: the full record, a density map, who
files permits, how long approval and building take, and what a new home costs to build. The
Construction Tracker shows only a summary per city and links here.

## What it shows

| Section | Cities |
|---|---|
| Roster: record span, permits, last 12 months, change, trend | 9 |
| Every month published: permits, declared value or homes | 9 (value: 7) |
| Density map by year | 6 |
| Busiest areas and how they shift | where the city publishes an area |
| Work type and building type by year | where published |
| Who files permits | 4: Vancouver, Calgary, Ottawa, Winnipeg |
| Approval time and build time | where dates exist |
| Cost per home and per square foot | where cost and size exist |
| What the data can't tell you | 9 |

## Pipeline

```
Python/permits_detail_etl.py    # nine city portals
        → permits_json/_index.json        city list + what each city supports
        → permits_json/<city>.json        full record
        → permits_json/<city>_grid.json   density grid (six cities)

construction_json/municipal.json  # from Python/municipal_permits_etl.py; the page reads its
                                  #   timing, cost, quality and coverage panels
```

`municipal_permits_etl.py` makes the comparable summary from 2017 on.
`permits_detail_etl.py` makes the full record. They do not repeat each other's figures.

## Refresh

```bash
cd Python
python permits_detail_etl.py                          # all nine cities
python permits_detail_etl.py --only calgary,toronto   # some cities; keeps the others
python permits_detail_etl.py --refresh                # Ottawa: download closed years again
```

The run stops with an error on any fetch failure. `permits_json/` is gitignored on `main` and
published on `gh-pages`.

## Rules

**Record start.** Each city starts at its own first month, except two whose early rows are not a full record:

- **Toronto starts 2017-01.** The file covers permits cleared since 2017. Its 173,236 earlier
  permits are only those still open at that date, so they are left out of the time series.
  They stay in the all-time total and category tables, and the page shows both counts.
- **Ottawa starts 2011-01.** Its workbooks begin then; one row is dated 2003-07.

`check_leading_ramp()` warns when a city's first three full years average under a quarter of
its median year.

**Current month.** It is left out because it is incomplete. The newest year in the tables is marked year-to-date.

**Undated permits.** Charts need an issue date. 66,481 rows have none and are left out:

| City | Undated | Share of rows |
|---|---:|---:|
| Toronto | 45,652 | 8.0% of 571,296 |
| Calgary | 18,340 | 3.7% of 498,889 |
| Halifax | 2,478 | 13.2% of 18,838 |
| Ottawa | 11 | under 0.1% |

Each city file reports `source_rows` and `rows`, and the page shows the difference.

**Map.** Permits with coordinates are counted in 0.004° cells, which still shows city blocks
at a reasonable file size. Colours are quantiles of the year shown, so the same colour can mean a different
count in another year; the legend prints the values. Cells hold a count and, where published,
a dollar total. They never hold an address, permit number or name.

**No map for three cities.** Toronto and Halifax publish no coordinates. Ottawa publishes ward
and community only.

**Names.** A name appears only with 20 or more permits, so private homeowners are not shown. Up
to 120 names per city. The word cloud is for a quick look; quote the table below it.

**Cost.** Montreal and Winnipeg publish no cost, so they use permit counts and the value
switch is off. About 45% of Toronto's cost cells hold a placeholder; those are counted and left out.

**Vancouver building type.** A permit can list several uses. We take the first, so each
permit counts once.

**Late fields.** Winnipeg records building type from 2020 only. The page says when a table
starts later than the city's record.

**Toronto timing.** Approval and build times come from permits that are already closed, so
recent years include only the projects that finished fast.

## Source notes for maintainers

- Montreal's CKAN endpoint returns at most 32,000 rows with no warning. The script pages with a
  fixed order, compares the total with the source count, and stops on a mismatch.
- Socrata (Calgary, Edmonton, Winnipeg) has no `round()`, so coordinates are fetched in `:id`
  order and grouped in Python.
- Ottawa's workbooks are cached in `Python/ottawa_cache/`. The current year is always downloaded again.
- Toronto's `BUILDER_NAME` is filled on 2.2% of a 6,000-row sample, mostly with individuals, so it is not used.

## Limitations

- **What the data can't tell us:** what happened to a permit after it was issued, except where
  a completion date exists; costs in Montreal and Winnipeg; who files in Edmonton, Mississauga,
  Halifax, Montreal and Toronto.
- **What we assumed:** the first-listed use is the main one; declared cost is the applicant's estimate.
- **What would change the answer:** coordinates for Toronto, Ottawa or Halifax, or issue dates for the undated rows.
- **A city is not its metro area.** These numbers do not match the metro figures on the
  Construction Tracker. Halifax comes closest. Mississauga is inside Toronto's metro area.
