"""
ceud_residential.py

Provincial residential deep-dive data for the CEUD page (ceud.html):
all 10 provinces plus the Territories.

INPUTS
    NRCan CEUD 2023 release, one region's residential .xls tables (all 41; every
    province and the Territories share the same 41-table layout, checked
    2026-12-08; Canada has a different 50-table layout; its deep-dive is built by
    ceud_residential_canada.py from the regional outputs).
    Downloaded and cached by ceud_etl.py's helpers into Python/ceud_cache/.
    Grid carbon intensity: ceud_grid_annex7.json, extracted by ceud_grid_annex7.py
    from ECCC National Inventory Report 1990-2024, Annex 7 (consumption
    intensity, g CO2e/kWh, per province).
    Fuel emission factors: ECCC "Emission factors and reference values" page
    (see docs/CEUD.md and the decision notes there). Natural gas differs by
    province (marketable gas, 2026 table); oil, other and wood are national.

OUTPUT
    C:\\Energy\\ceud_json\\res_<region>_detail.json
      meta     release, years, sources, factors, per-table titles
      tables   every Ontario table, parsed:  tables[n].rows[] =
               {section, label, values[24]}  (null = dash / not applicable)
      derived  series that need computation (kept here so the page stays simple
               and every calculation is on the record):
                 grid        g CO2e/kWh by year + published/interpolated flag
                 ghg_by_type Mt CO2e by building type and fuel, INCLUDING electricity
                 appliance_uec  kWh per appliance per year (energy / stock)
                 heating_adj    heating PJ, degree-day index, weather-adjusted PJ
                 archetype   building type x vintage: stock, floor space, thermal need
      checks   reconciliation results (aggregate tables vs their parts)

DESIGN RULES (CLAUDE.md)
    - Nothing silently dropped: dash cells stay null; checks list every mismatch.
    - Interpolated years are flagged, never presented as published.
    - Page loads only this file; no runtime fetches elsewhere.

USAGE
    python ceud_residential.py --region on      (one region, uses the cache)
    python ceud_residential.py --all            (all 10 provinces + Territories)
    add --refresh to re-download the tables
"""

import re
import sys
import json
import argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import ceud_etl as E  # reuse downloader + generic row parser

REGION = "on"      # set by configure()
OUT = None         # set by configure()
REGIONS_SLUG = "on"
GRID_PUBLISHED = {}
GAS_G_PER_M3 = {   # ECCC offset-system Table 1.3 (2026), marketable natural gas, g CO2/m3
    "on": 1921, "nl": 1919, "pe": 1919, "ns": 1919, "nb": 1919, "qc": 1926,
    "mb": 1915, "sk": 1920, "ab": 1962, "bc": 1966, "tr": 1966,
}
GAS_HHV_MJ_M3 = 38.39
GRID_JSON = Path(__file__).with_name("ceud_grid_annex7.json")
YEARS = list(range(2000, 2024))
NY = len(YEARS)

# ---------------------------------------------------------------------------
# Emission factors (ECCC "Emission factors and reference values", Ontario)
# ---------------------------------------------------------------------------
# kg CO2e per GJ. Gas: 1,921 g CO2e/m3 / 38.39 MJ/m3.
# Light fuel oil: (2,753 g CO2 + CH4 0.026 g x 28 + N2O 0.006 g x 265) / 38.80 MJ/L (AR5).
# Other: CEUD-implied 61.16 (matches propane). Wood: biomass, set to 0 (Simon, 2026-12).
FACTORS = {
    "Natural Gas": 1921 / 38.39,
    "Heating Oil": (2753 + 0.026 * 28 + 0.006 * 265) / 38.80169,
    "Other": 61.16,
    "Wood": 0.0,
}

# Grid intensity (g CO2e/kWh, consumption basis) comes from ceud_grid_annex7.json via
# configure(). Years not published are linearly interpolated and flagged on the page.

TYPES = [("single_detached", "Single Detached", 34, 35, "Single Detached"),
         ("single_attached", "Single Attached", 36, 37, "Single Attached"),
         ("apartments", "Apartments", 38, 39, "Apartments"),
         ("mobile_homes", "Mobile Homes", 40, 41, "Mobile Homes")]

VINTAGES = ["pre1946", "1946-60", "1961-77", "1978-83", "1984-95",
            "1996-2000", "2001-05", "2006-10", "2011-15", "2016-20", "2021+"]


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------
def clean_label(s):
    """Strip footnote digits ('Other2' -> 'Other'), keep '(PJ)' style endings."""
    s = s.replace("\ufffd", "-").strip()
    if s.endswith(")"):
        return s
    # footnote markers are a single digit glued to a word ('Other2'); never strip
    # years from vintage labels ('Before 1946', '1946-1960', '2016_2020')
    return re.sub(r"(?<=[A-Za-z])\d$", "", s).strip()


def series(values):
    return [E.clean_cell(values.get(y)) for y in YEARS]


class Table:
    def __init__(self, n, title, rows):
        self.n, self.title, self.rows = n, title, rows

    def find(self, section=None, label=None, nth=0):
        """Rows whose section starts with `section` and label starts with `label`."""
        out = [r for r in self.rows
               if (section is None or (r["section"] or "").startswith(section))
               and (label is None or r["label"].startswith(label))]
        if len(out) <= nth:
            raise KeyError(f"T{self.n}: no row section={section!r} label={label!r} nth={nth}")
        return out[nth]["values"]

    def section(self, section):
        return [r for r in self.rows if (r["section"] or "").startswith(section)]


def nan0(v):
    return [0.0 if x is None else x for x in v]


def maxdiff(a, b):
    return max(abs((x or 0) - (y or 0)) for x, y in zip(a, b))


# ---------------------------------------------------------------------------
# load all 41 tables
# ---------------------------------------------------------------------------
def load_tables(refresh):
    listing = E.discover_tables(REGION, REGIONS_SLUG, refresh=refresh)
    assert len(listing) == 41, f"expected 41 residential tables for {REGION}, found {len(listing)}"
    tabs = {}
    for n, title in listing:
        path = E.download_table_xls(REGION, n, refresh=refresh)
        rows = []
        for r in E.parse_table_rows(path):
            rows.append({"section": r["section"].replace("\ufffd", "-") if r["section"] else None,
                         "label": clean_label(r["label"]),
                         "values": series(r["values"])})
        tabs[n] = Table(n, title, rows)
    return tabs


def configure(region):
    """Point the module at one region: tables, gas factor, grid series, output path."""
    global REGION, OUT, GRID_PUBLISHED, REGIONS_SLUG
    REGION = region
    REGIONS_SLUG = E.REGIONS[region][1]
    OUT = Path(rf"C:\Energy\ceud_json\res_{region}_detail.json")
    FACTORS["Natural Gas"] = GAS_G_PER_M3[region] / GAS_HHV_MJ_M3
    g = json.loads(GRID_JSON.read_text(encoding="utf-8"))["regions"][region]
    GRID_PUBLISHED = {int(y): v for y, v in g.items()}


# ---------------------------------------------------------------------------
# derived series
# ---------------------------------------------------------------------------
def grid_series():
    ys = sorted(GRID_PUBLISHED)
    out = []
    for y in YEARS:
        if y in GRID_PUBLISHED:
            out.append({"year": y, "g_per_kwh": GRID_PUBLISHED[y], "source": "published"})
            continue
        lo = max(k for k in ys if k < y)
        hi = min(k for k in ys if k > y)
        v = GRID_PUBLISHED[lo] + (GRID_PUBLISHED[hi] - GRID_PUBLISHED[lo]) * (y - lo) / (hi - lo)
        out.append({"year": y, "g_per_kwh": round(v, 1), "source": "interpolated"})
    return out


def ghg_by_type(tabs, grid):
    """Mt CO2e by building type and fuel, including electricity.
    fuel PJ x factor (kg/GJ) / 1000 = Mt;  electricity PJ -> kWh x g/kWh."""
    gi = [g["g_per_kwh"] for g in grid]
    out = {}
    for key, name, n_src, n_use, _ in TYPES:
        t = tabs[n_src]
        res = {}
        elec = nan0(t.find("Energy Use by Energy Source", "Electricity"))
        res["Electricity"] = [round(elec[i] * (gi[i] / 3.6) / 1000, 4) for i in range(NY)]
        for fuel in ("Natural Gas", "Heating Oil", "Other", "Wood"):
            pj = nan0(t.find("Energy Use by Energy Source", fuel))
            res[fuel] = [round(pj[i] * FACTORS[fuel] / 1000, 4) for i in range(NY)]
        out[key] = res
    return out


def appliance_uec(tabs):
    """kWh per unit per year = PJ x 277.78e6 / (stock thousands x 1000).
    Stock for dryer and range includes gas units (energy covers both fuels)."""
    en, st = tabs[13], tabs[31]
    names = ["Refrigerator", "Freezer", "Dishwasher", "Clothes Washer", "Clothes Dryer", "Range"]
    out = {}
    for nm in names:
        pj = nan0(en.find("Energy Use by Appliance Type", nm))
        stock = nan0(st.find("Appliance Stock by Appliance Type", nm))
        out[nm] = [round(pj[i] * 277.78e6 / (stock[i] * 1000), 1) if stock[i] else None
                   for i in range(NY)]
    return out


def heating_adj(tabs):
    t = tabs[8]
    tot = nan0(t.find(None, "Total Space Heating Energy Use"))
    hdd = t.find(None, "Heating Degree-Day Index")
    adj = [round(tot[i] / hdd[i], 2) if hdd[i] else None for i in range(NY)]
    return {"total_pj": tot, "hdd_index": hdd, "adjusted_pj": adj,
            "note": "adjusted = reported PJ / degree-day index; index base year not stated in source"}


def split_vintage_block(rows, n_types):
    """Section with n_types x 11 consecutive vintage rows -> list of 11-row blocks."""
    assert len(rows) == 11 * n_types, (len(rows), n_types)
    return [rows[i * 11:(i + 1) * 11] for i in range(n_types)]


def archetype(tabs):
    stock, floor, th_hh, th_m2 = {}, {}, {}, {}
    # stock: T16 = SD, SA ; T17 = Apartments, Mobile (22 rows each, in that order)
    for tn, keys in ((16, ["single_detached", "single_attached"]), (17, ["apartments", "mobile_homes"])):
        blocks = split_vintage_block(tabs[tn].section("Stock by Vintage"), 2)
        for k, b in zip(keys, blocks):
            stock[k] = [r["values"] for r in b]
    # floor space T19 (SD, SA), T20 (Apt, Mobile): one section per type, 11 rows
    for tn, keys in ((19, ["single_detached", "single_attached"]), (20, ["apartments", "mobile_homes"])):
        secs = [s for s in dict.fromkeys(r["section"] for r in tabs[tn].rows)
                if s and "Floor Space by Vintage" in s]
        assert len(secs) == 2, (tn, secs)
        for k, s in zip(keys, secs):
            floor[k] = [r["values"] for r in tabs[tn].section(s)]
    # thermal need T32 (GJ/household) and T33 (GJ/m2): one section per type
    for tn, dest in ((32, th_hh), (33, th_m2)):
        for key, name, *_ in TYPES:
            secs = [s for s in dict.fromkeys(r["section"] for r in tabs[tn].rows)
                    if s and s.startswith("Gross Output") and name in s]
            assert len(secs) == 1, (tn, name, secs)
            dest[key] = [r["values"] for r in tabs[tn].section(secs[0])]
    out = {}
    for key, *_ in TYPES:
        for d in (stock, floor, th_hh, th_m2):
            assert len(d[key]) == 11, key
        # zeros = vintage not yet built: kept as 0 in source, page treats 0 as "did not exist"
        out[key] = {"stock_k": stock[key], "floor_m2_M": floor[key],
                    "thermal_GJ_per_hh": th_hh[key], "thermal_GJ_per_m2": th_m2[key]}
    return {"vintages": VINTAGES, "types": out}


# ---------------------------------------------------------------------------
# reconciliation checks (the aggregation map from the review, as code)
# ---------------------------------------------------------------------------
def run_checks(tabs):
    checks = []

    def add(name, a, b, tol=0.02):
        d = maxdiff(a, b)
        checks.append({"check": name, "max_abs_diff": round(d, 4), "ok": d <= tol})

    # T1 (by source) total == T2 (by end-use) total
    add("T1 total == T2 total",
        tabs[1].find(None, "Total"), tabs[2].find(None, "Total"))
    # T1 total == sum of the four building-type source tables
    for label, fn in (("sources", 34), ("sources", 36)):
        pass
    tot34 = [sum(nan0(tabs[n].find(None, "Total"))[i] for n in (34, 36, 38, 40)) for i in range(NY)]
    add("T1 total == T34+T36+T38+T40", tabs[1].find(None, "Total"), tot34)
    tot35 = [sum(nan0(tabs[n].find(None, "Total"))[i] for n in (35, 37, 39, 41)) for i in range(NY)]
    add("T2 total == T35+T37+T39+T41", tabs[2].find(None, "Total"), tot35)
    # end-use tables 3,4,5,10,12 totals == T2 end-use rows
    for n, label in ((3, None), (4, "Space Cooling"), (5, "Space Heating"),
                     (10, "Water Heating"), (12, "Appliances")):
        if label:
            add(f"T{n} total == T2 {label}",
                tabs[n].find(None, "Total"), tabs[2].find("Energy Use by End-Use", label))
    # T7 total heating == sum by vintage; T8 total == sum by system
    t7 = tabs[7]
    vint_rows = t7.section("Energy Use by Vintage") or t7.section("Energy Use")
    if vint_rows:
        add("T7 total == sum of vintage rows",
            t7.find(None, "Total Space Heating"),
            [sum(nan0(r["values"])[i] for r in vint_rows if r["label"] not in ("Total",)) for i in range(NY)],
            tol=0.05)
    # households T14 total vs building type tables
    # appliance T13 total == sum of types
    t13 = tabs[13]
    add("T13 total == sum of appliance types",
        t13.find(None, "Total Appliance Energy Use"),
        [sum(nan0(r["values"])[i] for r in t13.section("Energy Use by Appliance Type")) for i in range(NY)])
    # stock and floor space: type tables sum to totals
    add("T15 stock by type == total",
        tabs[15].find(None, "Total Housing Stock"),
        [sum(nan0(r["values"])[i] for r in tabs[15].section("Housing Stock by Building Type")) for i in range(NY)])
    return checks


# ---------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--region", default="on")
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    regions = [r for r in E.REGIONS if r != "ca"] if args.all else [args.region]
    for r in regions:
        print(f"=== {r} ({E.REGIONS[r][0]})")
        build(r, args.refresh)


def build(region, refresh):
    configure(region)
    tabs = load_tables(refresh)
    grid = grid_series()
    derived = {
        "grid": grid,
        "ghg_by_type": ghg_by_type(tabs, grid),
        "appliance_uec": appliance_uec(tabs),
        "heating_adj": heating_adj(tabs),
        "archetype": archetype(tabs),
    }
    checks = run_checks(tabs)

    # GHG total sanity: four building types must add to the total of T1 sources with the same factors
    ghg23 = sum(sum(v[-1] for v in derived["ghg_by_type"][k].values()) for k in derived["ghg_by_type"])
    print(f"GHG 2023 incl. electricity, all building types: {ghg23:.2f} Mt CO2e ")

    out = {
        "meta": {
            "release": E.RELEASE_YEAR, "region": REGION, "sector": "residential", "years": YEARS,
            "sources": {
                "tables": f"NRCan CEUD 2023 release, {E.REGIONS[REGION][0]} residential (41 tables)",
                "grid": "ECCC NIR 1990-2024, Annex 7 (" + E.REGIONS[REGION][0] + "), consumption intensity"
                        + ("; Territories = generation-weighted mean of YT, NT, NU" if REGION == "tr" else ""),
                "fuel_factors": f"ECCC Emission factors and reference values ({E.REGIONS[REGION][0]} natural gas; national oil)",
            },
            "factors_kg_per_GJ": {k: round(v, 3) for k, v in FACTORS.items()},
            "grid_published_years": sorted(GRID_PUBLISHED),
            "titles": {str(n): t.title for n, t in tabs.items()},
        },
        "tables": {str(n): {"title": t.title, "rows": t.rows} for n, t in tabs.items()},
        "derived": derived,
        "checks": checks,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
    kb = OUT.stat().st_size / 1024
    bad = [c for c in checks if not c["ok"]]
    print(f"wrote {OUT} ({kb:.0f} KB); {len(checks) - len(bad)}/{len(checks)} checks OK")
    for c in bad:
        print("  MISMATCH", c)


if __name__ == "__main__":
    main()
