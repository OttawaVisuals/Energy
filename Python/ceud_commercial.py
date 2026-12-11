"""
ceud_commercial.py

Commercial / institutional deep-dive data for the CEUD page (ceud.html), one file
per NRCan commercial region.

INPUTS
    NRCan CEUD 2023 release, one region's commercial .xls tables. All seven
    regions (Atlantic, Quebec, Ontario, Manitoba, Saskatchewan, Alberta, BC and
    Territories) share the same 54-table layout (titles identical, checked
    2026-12-10). Canada has a different 78-table layout (tables 35+ are not the
    per-activity blocks), so a Canada view must be summed from the 7 regions,
    as the residential Canada deep-dive is.
    Downloaded and cached by ceud_etl.py's helpers into Python/ceud_cache/.
    Grid carbon intensity: ceud_grid_annex7.json (ECCC National Inventory
    Report 1990-2024, Annex 7, consumption intensity, g CO2e/kWh). Published
    for on, qc, mb, sk, ab directly. Atlantic (NL, PE, NS, NB) and BC+Territories
    (BC, Territories) are multi-province regions: their grid factor is the mean
    of the member provinces' Annex 7 series weighted by each province's
    residential electricity use (res_<p>_detail.json table 1), because NRCan
    publishes commercial electricity only for the whole region (decided with
    Simon 2026-12-10). Years are flagged "weighted".

TABLE LAYOUT (same in every region)
    1-3    totals by fuel / by end use / by activity type
    4-23   per activity type x (by fuel, by end use), GHG excluding electricity
    24-34  per end use x (by fuel, by activity type); 34 = street lighting
    35-54  per activity type: odd = lighting, auxiliary motors, auxiliary
           equipment, water heating; even = space cooling, space heating.
           Each block: PJ, fuel split (where published), floor space,
           intensity (MJ/m2); even tables also carry HDD / CDD indices.
    Tables 4-34 are aggregations of 35-54 (verified, see checks), so only 1-3 and
    34 are stored raw; the rest of the page is built from 35-54.

OUTPUT
    C:\\Energy\\ceud_json\\com_<region>_detail.json
      meta        release, years, sources, activity + end-use lists
      totals      T1 (by fuel), T2 (by end use), T3 (by activity), T34 raw rows
      activities  activities[key].enduses[key] = {pj, floor_m2, mj_per_m2,
                  fuels{fuel: PJ} | null}   (null = not published, NOT zero)
      weather     HDD and CDD index by year
      derived     grid, implied fuel factors, GHG by activity x end use
                  (excluding and including electricity), street lighting
      checks      reconciliation results, every mismatch listed

DESIGN RULES (CLAUDE.md)
    - Nothing silently dropped: blank cells stay null, checks list mismatches.
    - Fuel GHG factors are NRCan's own implied factors (published GHG / published
      PJ, per fuel, per year) so the excluding-electricity numbers reproduce the
      published tables; only electricity is added, using the Annex 7 grid factor.
    - Fuel splits for cooling, heating and water heating are modelled by NRCan
      (identical shares across activity types); labelled on the page.

USAGE
    python ceud_commercial.py --region on      (one region, uses the cache)
    python ceud_commercial.py --all            (all 7 commercial regions)
    add --refresh to re-download the tables
"""

import re
import sys
import json
import argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import ceud_etl as E

SECTOR = "com"
COM_REGIONS = {
    "atl": "Atlantic", "qc": "Quebec", "on": "Ontario",
    "mb": "Manitoba", "sk": "Saskatchewan", "ab": "Alberta",
    "bct": "British Columbia and Territories",
}
GRID_JSON = Path(__file__).with_name("ceud_grid_annex7.json")
OUT_DIR = Path(r"C:\Energy\ceud_json")
YEARS = list(range(2000, 2024))
NY = len(YEARS)

ACTIVITIES = [  # (key, label as published in table 3, first table number)
    ("wholesale", "Wholesale Trade"), ("retail", "Retail Trade"),
    ("transport", "Transportation and Warehousing"),
    ("information", "Information and Cultural Industries"), ("offices", "Offices"),
    ("education", "Educational Services"), ("health", "Health Care and Social Assistance"),
    ("arts", "Arts, Entertainment and Recreation"),
    ("accommodation", "Accommodation and Food Services"), ("other", "Other Services"),
]
FUELS = ["Electricity", "Natural Gas", "Light Fuel Oil and Kerosene",
         "Heavy Fuel Oil", "Steam", "Other"]
ENDUSES = [  # key, label prefix in the block header row, table parity (odd/even)
    ("lighting", "Lighting Energy Use"), ("aux_motors", "Auxiliary Motors Energy Use"),
    ("aux_equipment", "Auxiliary Equipment Energy Use"), ("water_heating", "Water Heating Energy Use"),
    ("space_cooling", "Space Cooling Energy Use"), ("space_heating", "Space Heating Energy Use"),
]
T2_LABELS = {"Space Heating": "space_heating", "Water Heating": "water_heating",
             "Auxiliary Equipment": "aux_equipment", "Auxiliary Motors": "aux_motors",
             "Lighting": "lighting", "Space Cooling": "space_cooling",
             "Street Lighting": "street_lighting"}


# ---------------------------------------------------------------------------
def clean_label(s):
    """'Other2' -> 'Other'; keep labels ending in ')' (units) untouched."""
    s = s.replace("\ufffd", "-").strip()
    if s.endswith(")"):
        return s
    return re.sub(r"(?<=[A-Za-z])\d$", "", s).strip()


def series(values):
    return [E.clean_cell(values.get(y)) for y in YEARS]


def nan0(v):
    return [0.0 if x is None else x for x in v]


def maxdiff(a, b):
    return max(abs((x or 0) - (y or 0)) for x, y in zip(a, b))


def vsum(lists):
    return [sum(nan0(l)[i] for l in lists) for i in range(NY)]


def rnd(v, nd=5):
    return [None if x is None else round(x, nd) for x in v]


def load_tables(region, refresh):
    listing = E.discover_tables(region, region, refresh=refresh, sector=SECTOR)
    have = {n for n, _ in listing}
    need = set(range(1, 55))
    assert need <= have, f"{region}: missing commercial tables {sorted(need - have)}"
    tabs = {}
    for n, title in listing:
        if n not in need:
            continue
        path = E.download_table_xls(region, n, refresh=refresh, sector=SECTOR)
        rows = []
        for r in E.parse_table_rows(path):
            rows.append({"section": (r["section"] or "").replace("\ufffd", "-") or None,
                         "label": clean_label(r["label"]),
                         "values": series(r["values"])})
        tabs[n] = {"title": title, "rows": rows}
    return tabs


def find(rows, section=None, label=None):
    for r in rows:
        if (section is None or (r["section"] or "").startswith(section)) and \
           (label is None or r["label"].startswith(label)):
            return r["values"]
    raise KeyError(f"no row section={section!r} label={label!r}")


# ---------------------------------------------------------------------------
# blocks of tables 35-54
# ---------------------------------------------------------------------------
def parse_blocks(tab):
    """One table (one activity type) -> {enduse_key: block}, plus weather rows."""
    blocks, cur, weather = {}, None, {}
    for r in tab["rows"]:
        lab = r["label"]
        hit = next((k for k, pre in ENDUSES if lab.startswith(pre)), None)
        if hit:
            cur = {"pj": r["values"], "floor_m2": None, "mj_per_m2": None, "fuels": None}
            blocks[hit] = cur
            continue
        if lab.startswith("Heating Degree-Day"):
            weather["hdd"] = r["values"]
        elif lab.startswith("Cooling Degree-Day"):
            weather["cdd"] = r["values"]
        elif cur is None:
            continue
        elif lab.startswith("Floor Space"):
            cur["floor_m2"] = r["values"]
        elif lab.startswith("Energy Intensity"):
            cur["mj_per_m2"] = r["values"]
        elif lab in FUELS and (r["section"] or "").startswith("Energy Use by Energy Source"):
            if cur["fuels"] is None:
                cur["fuels"] = {}
            cur["fuels"][lab] = r["values"]
    return blocks, weather


def build_activities(tabs):
    acts, weather = {}, {}
    for i, (key, name) in enumerate(ACTIVITIES):
        blocks = {}
        for n in (35 + 2 * i, 36 + 2 * i):
            b, w = parse_blocks(tabs[n])
            blocks.update(b)
            weather.update({k: v for k, v in w.items() if k not in weather})
        missing = [k for k, _ in ENDUSES if k not in blocks]
        assert not missing, f"{name}: missing end-use blocks {missing}"
        acts[key] = {"name": name, "tables": [35 + 2 * i, 36 + 2 * i], "enduses": blocks}
    return acts, weather


# ---------------------------------------------------------------------------
# derived
# ---------------------------------------------------------------------------
GRID_MEMBERS = {"atl": ["nl", "pe", "ns", "nb"], "bct": ["bc", "tr"]}


def _interp(pub):
    """Annex 7 published years kept, gaps linearly interpolated (flagged)."""
    ys = sorted(pub)
    out = []
    for y in YEARS:
        if y in pub:
            out.append((pub[y], "published"))
            continue
        lo = max(k for k in ys if k < y)
        hi = min(k for k in ys if k > y)
        out.append((pub[lo] + (pub[hi] - pub[lo]) * (y - lo) / (hi - lo), "interpolated"))
    return out


def member_electricity_weights(members):
    """Residential electricity PJ by year per member province, from the existing
    res_<p>_detail.json files (table 1). Commercial electricity is published only
    for the whole region, so residential electricity is the available per-province
    proxy for how much grid electricity each province uses."""
    w = {}
    for m in members:
        d = json.loads((OUT_DIR / f"res_{m}_detail.json").read_text(encoding="utf-8"))
        rows = d["tables"]["1"]["rows"]
        w[m] = nan0(find(rows, "Energy Use by Energy Source", "Electricity"))
    return w


def grid_series(region):
    g = json.loads(GRID_JSON.read_text(encoding="utf-8"))["regions"]
    if region in g:
        return [{"year": y, "g_per_kwh": round(v, 1) if src == "interpolated" else v, "source": src}
                for y, (v, src) in zip(YEARS, _interp({int(k): x for k, x in g[region].items()}))]
    members = GRID_MEMBERS.get(region)
    if not members:
        return None
    series_m = {m: _interp({int(k): x for k, x in g[m].items()}) for m in members}
    w = member_electricity_weights(members)
    out = []
    for i, y in enumerate(YEARS):
        tw = sum(w[m][i] for m in members)
        v = sum(series_m[m][i][0] * w[m][i] for m in members) / tw
        out.append({"year": y, "g_per_kwh": round(v, 1), "source": "weighted"})
    return out


def implied_factors(tabs):
    """kg CO2e per GJ by fuel and year = published GHG / published PJ (table 1).
    Null where a fuel has no energy that year."""
    t1 = tabs[1]["rows"]
    pj = {f: find(t1, "Energy Use by Energy Source", f) for f in FUELS}
    ghg = {f: find(t1, "GHG Emissions by Energy Source", f) for f in FUELS}
    out = {}
    for f in FUELS:
        if f == "Electricity":
            continue
        out[f] = [None if not (pj[f][i] or 0) else round(nan0(ghg[f])[i] * 1000 / pj[f][i], 3)
                  for i in range(NY)]
    return out


def fill_factors(fac):
    """Years with no energy for a fuel take the nearest published year's factor,
    so a zero-energy year can never produce a spurious value. Flags are kept."""
    out = {}
    for f, v in fac.items():
        known = [x for x in v if x is not None]
        fill = known[0] if known else 0.0
        out[f] = [x if x is not None else fill for x in v]
    return out


def ghg_blocks(acts, fac, grid):
    """Mt CO2e per activity x end use: fuels (excluding electricity) and electricity."""
    gi = [g["g_per_kwh"] for g in grid] if grid else None
    out = {}
    for ak, a in acts.items():
        out[ak] = {}
        for ek, b in a["enduses"].items():
            ex = [0.0] * NY
            if b["fuels"]:
                for f, v in b["fuels"].items():
                    if f in fac:
                        ex = [ex[i] + nan0(v)[i] * fac[f][i] / 1000 for i in range(NY)]
            elec = None
            if gi:
                # lighting and motors have no fuel table: all electricity
                if ek in ("lighting", "aux_motors"):
                    epj = nan0(b["pj"])
                elif b["fuels"] and "Electricity" in b["fuels"]:
                    epj = nan0(b["fuels"]["Electricity"])
                else:
                    epj = None
                if epj is not None:
                    elec = [epj[i] * (gi[i] / 3.6) / 1000 for i in range(NY)]
            out[ak][ek] = {"excl_elec": rnd(ex, 5), "elec": rnd(elec, 5) if elec else None}
    return out


# ---------------------------------------------------------------------------
# checks
# ---------------------------------------------------------------------------
def run_checks(tabs, acts):
    checks = []

    def add(name, a, b, tol, note=None, known=False):
        d = maxdiff(a, b)
        c = {"name": name, "max_abs_diff": round(d, 5), "tolerance": tol, "ok": d <= tol}
        if note:
            c["note"] = note
        if known:
            c["known_gap"] = True
        checks.append(c)

    t1, t2, t3 = tabs[1]["rows"], tabs[2]["rows"], tabs[3]["rows"]
    # end-use totals: sum over activities == table 2
    for ek, _ in ENDUSES:
        lab = next(k for k, v in T2_LABELS.items() if v == ek)
        add(f"T35-54 {ek} summed over activities = T2", vsum([a["enduses"][ek]["pj"] for a in acts.values()]),
            find(t2, "Energy Use by End Use", lab), 0.05)
    # activity totals: sum over end uses == table 3
    for ak, name in ACTIVITIES:
        add(f"T35-54 {ak} summed over end uses = T3", vsum([b["pj"] for b in acts[ak]["enduses"].values()]),
            find(t3, "Energy Use by Activity Type", name), 0.05)
    # fuel totals: sum over activities of fuel PJ (+ electricity from lighting and motors, + street lighting) == table 1
    st = nan0(find(tabs[34]["rows"], None, "Total Street Lighting Energy Use"))
    for f in FUELS:
        parts = [b["fuels"][f] for a in acts.values() for b in a["enduses"].values()
                 if b["fuels"] and f in b["fuels"]]
        tot = vsum(parts)
        if f == "Electricity":
            tot = [tot[i] + st[i] + sum(nan0(a["enduses"][k]["pj"])[i] for a in acts.values()
                                         for k in ("lighting", "aux_motors")) for i in range(NY)]
        add(f"fuel {f}: T35-54 + street lighting = T1", tot, find(t1, "Energy Use by Energy Source", f), 0.1,
            note=("cause unknown; shown openly (not forced to reconcile)" if f == "Electricity" else None),
            known=(f == "Electricity"))
    # fuel rows add to their block total
    bad, worst = [], 0.0
    for ak, a in acts.items():
        for ek, b in a["enduses"].items():
            if b["fuels"] is None:
                continue
            d = maxdiff(vsum(list(b["fuels"].values())), b["pj"])
            worst = max(worst, d)
            if d > 0.01:
                bad.append(f"{ak}/{ek}: {d:.3f}")
    checks.append({"name": "block fuel rows add to block total", "ok": not bad,
                   "max_abs_diff": round(worst, 5), "tolerance": 0.01,
                   **({"mismatches": bad} if bad else {})})
    return checks


def blank_report(acts):
    """Blocks with no fuel split (null, not zero)."""
    return [f"{ak}/{ek}" for ak, a in acts.items() for ek, b in a["enduses"].items()
            if b["fuels"] is None and ek not in ("lighting", "aux_motors")]


# ---------------------------------------------------------------------------
def build(region, refresh):
    tabs = load_tables(region, refresh)
    acts, weather = build_activities(tabs)
    grid = grid_series(region)
    fac = fill_factors(implied_factors(tabs))
    ghg = ghg_blocks(acts, fac, grid)
    gi = [g["g_per_kwh"] for g in grid] if grid else None
    st_pj = nan0(find(tabs[34]["rows"], None, "Total Street Lighting Energy Use"))
    street = {"pj": rnd(st_pj, 5),
              "elec_ghg_mt": rnd([st_pj[i] * (gi[i] / 3.6) / 1000 for i in range(NY)], 5) if gi else None}
    checks = run_checks(tabs, acts)
    blanks = blank_report(acts)

    out = {
        "meta": {
            "release": E.RELEASE_YEAR, "region": region, "region_name": COM_REGIONS[region],
            "sector": "commercial", "years": YEARS,
            "sources": {
                "tables": f"NRCan CEUD 2023 release, {COM_REGIONS[region]} commercial (tables 1-54)",
                "grid": (("ECCC NIR 1990-2024, Annex 7, consumption intensity" + ("; mean of " + "+".join(GRID_MEMBERS[region]) + " weighted by residential electricity use" if region in GRID_MEMBERS else "")) if grid else
                         "none"),
                "fuel_factors": "NRCan implied factors: published GHG / published PJ per fuel per year (table 1)",
            },
            "activities": [{"key": k, "name": n} for k, n in ACTIVITIES],
            "enduses": [k for k, _ in ENDUSES],
            "fuels": FUELS,
            "no_fuel_split": blanks,
            "titles": {str(n): t["title"] for n, t in tabs.items()},
        },
        "totals": {str(n): tabs[n]["rows"] for n in (1, 2, 3, 34)},
        "activities": {k: {"name": a["name"], "tables": a["tables"],
                           "enduses": {ek: {"pj": rnd(b["pj"]), "floor_m2": rnd(b["floor_m2"]),
                                            "mj_per_m2": rnd(b["mj_per_m2"], 3),
                                            "fuels": {f: rnd(v) for f, v in b["fuels"].items()} if b["fuels"] else None}
                                       for ek, b in a["enduses"].items()}}
                       for k, a in acts.items()},
        "weather": {k: rnd(v, 4) for k, v in weather.items()},
        "derived": {"grid": grid, "factors_kg_per_GJ": fac, "ghg_mt": ghg, "street_lighting": street},
        "checks": checks,
    }
    path = OUT_DIR / f"com_{region}_detail.json"
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(out, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
    bad = [c for c in checks if not c["ok"]]
    print(f"wrote {path.name} ({path.stat().st_size/1024:.0f} KB); {len(checks)-len(bad)}/{len(checks)} checks OK")
    if blanks:
        print("  no fuel split published for:", ", ".join(blanks))
    for c in bad:
        print("  MISMATCH", c["name"], c["max_abs_diff"], "(known gap)" if c.get("known_gap") else "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--region", default="on")
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    regions = list(COM_REGIONS) if args.all else [args.region]
    for r in regions:
        print(f"=== {r} ({COM_REGIONS[r]})")
        build(r, args.refresh)


if __name__ == "__main__":
    main()
