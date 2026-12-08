"""
ceud_grid_annex7.py

Extract electricity CONSUMPTION intensity (g CO2e / kWh) by province from the
ECCC National Inventory Report 1990-2024, Annex 7 workbook
("EN_Annex7_Electricity_Intensity.xlsx", Tables A7-2 ... A7-14), for the CEUD
residential GHG recomputation (ceud_residential.py).

INPUT   path to the Annex 7 workbook (argument). Public ECCC download; the
        workbook is not committed (source file, not a deliverable).
OUTPUT  Python/ceud_grid_annex7.json  (small, committed: the published values
        only, so the page's GHG numbers can be rebuilt without the workbook)
          { "source": ..., "regions": { "on": {"1990": 219.5, "2005": 240.8, ...}, ... } }

NOTES
  * Only years NRCan/ECCC actually publish are stored (1990, 2005, 2010, 2015,
    2019-2023). 2024 is preliminary and outside the CEUD range, so it is dropped.
    Gaps are interpolated later, by the CEUD script, and flagged on the page.
  * CEUD's "Territories" is Yukon + Northwest Territories + Nunavut. We combine
    the three with a generation-weighted average (Annex 7 "Overall Total"
    generation row, GWh). This is an approximation: consumption would be the
    ideal weight but Annex 7 gives generation. A territory with no published
    intensity for a year ('**' / blank) is left out of that year's average.
  * Table A7-1 (Canada) is stored as "ca" for reference only; the page's Canada
    view uses NRCan's own national tables.

USAGE
    python ceud_grid_annex7.py "C:/path/EN_Annex7_Electricity_Intensity.xlsx"
"""
import sys
import json
from pathlib import Path
import pandas as pd

OUT = Path(__file__).with_name("ceud_grid_annex7.json")
CODES = ["ca", "nl", "pe", "ns", "nb", "qc", "on", "mb", "sk", "ab", "bc", "yt", "nt", "nu"]
KEEP = {1990, 2005, 2010, 2015, 2019, 2020, 2021, 2022, 2023}


def num(v):
    try:
        f = float(v)
        return None if f != f else f
    except (TypeError, ValueError):
        return None


def parse_sheet(df):
    """-> (intensity {year: g/kWh}, generation {year: GWh}) for the published years."""
    years = []
    for v in df.iloc[2, 2:].tolist():
        f = num(v)
        years.append(int(f) if f is not None else None)  # '2024a' -> None
    cons, gen = {}, {}
    for i in range(df.shape[0]):
        label = str(df.iloc[i, 1])
        row = df.iloc[i, 2:].tolist()
        if label.startswith("Consumption Intensity (g CO2 eq"):
            for y, v in zip(years, row):
                if y in KEEP and num(v) is not None:
                    cons[y] = round(num(v), 1)
        # generation block: first 'Overall Total' after the 'Combustion' generation heading (row ~22)
        if label.startswith("Overall Totalf") and i > 15 and not gen:
            for y, v in zip(years, row):
                if y in KEEP and num(v) is not None:
                    gen[y] = num(v)
    return cons, gen


def main(path):
    x = pd.ExcelFile(path)
    sheets = [n for n in x.sheet_names if n.startswith("Table A7") and "A7" in n]
    assert len(sheets) == 14, sheets
    regions, gens = {}, {}
    for code, sn in zip(CODES, sheets):
        regions[code], gens[code] = parse_sheet(x.parse(sn, header=None))
    # Territories: generation-weighted average of YT, NT, NU
    terr = {}
    for y in sorted(KEEP):
        parts = [(regions[c].get(y), gens[c].get(y)) for c in ("yt", "nt", "nu")]
        parts = [(v, w) for v, w in parts if v is not None and w]
        if parts:
            terr[y] = round(sum(v * w for v, w in parts) / sum(w for _, w in parts), 1)
    regions["tr"] = terr
    out = {
        "source": "ECCC National Inventory Report 1990-2024, Annex 7, Tables A7-1 to A7-14: "
                  "Consumption Intensity (g CO2 eq / kWh electricity consumed)",
        "territories_note": "Territories = generation-weighted average of Yukon, NWT and Nunavut "
                            "(Annex 7 Overall Total generation); years with no published value for a territory exclude it.",
        "regions": {c: {str(y): v for y, v in sorted(regions[c].items())} for c in regions},
    }
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    for c, d in out["regions"].items():
        print(c, len(d), d)


if __name__ == "__main__":
    main(sys.argv[1])
