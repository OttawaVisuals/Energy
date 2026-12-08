"""
ceud_residential_canada.py

Canada residential deep-dive for the CEUD page (ceud.html), built by AGGREGATING
the 11 regional detail files (10 provinces + Territories) written by
ceud_residential.py. It does not read NRCan's separate 50-table Canada release;
that release is used only as an independent cross-check (ceud_json/res_ca.json).

INPUTS
    ceud_json/res_<region>_detail.json   x 11 (run ceud_residential.py --all first)
    ceud_json/res_ca.json                NRCan's own Canada totals (check only)

OUTPUT
    ceud_json/res_ca_detail.json  -- same layout as the regional files
      meta     as regional + "aggregated_from" and the aggregation rules
      tables   the 41 regional tables, aggregated row by row
      derived  grid (implied average), ghg_by_type (sum of regions, each with its
               own grid and gas factor), appliance_uec / heating_adj / archetype
               recomputed from the aggregated tables
      checks   internal reconciliations + Canada-vs-NRCan comparison

AGGREGATION RULES (every row is classified by its label/section; see classify())
    sum        PJ, Mt CO2e, thousands, million m2 (incl. 'Shares (%)' section rows
               that are really totals)
    wmean      energy intensities (GJ/m2, MJ/m2, GJ/household), weighted by the
               denominator row in the same table, so it equals sum/sum
    wmean      GHG intensity (t/TJ), weighted by the table's total energy
    wmean      degree-day indices, weighted by space-heating (heating index) or
               space-cooling (cooling index) energy
    wmean      appliances per household, weighted by households (T1)
    wmean      thermal requirements per household / per m2, weighted by that
               building type x vintage's stock / floor space in each region
    mean       efficiencies, EER/SEER, capacity ratio, dual-system shares:
               NRCan publishes one series for all regions; we assert they are
               equal (spread reported), else take the plain mean

DESIGN RULES (CLAUDE.md)
    - Nothing silently dropped: partial-null cells (some regions blank) are
      counted and reported.
    - Interpolated grid years flagged; Canada grid = implied average
      (sum of regional electricity x factor / sum of electricity).

USAGE
    python ceud_residential_canada.py
"""

import re
import sys
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import ceud_residential as R  # reuse Table, derived-series functions, checks

JSON_DIR = Path(r"C:\Energy\ceud_json")
OUT = JSON_DIR / "res_ca_detail.json"
REGIONS = ["nl", "pe", "ns", "nb", "qc", "on", "mb", "sk", "ab", "bc", "tr"]
YEARS = R.YEARS
NY = R.NY
TYPE_BY_NAME = {name: key for key, name, *_ in R.TYPES}


def classify(section, label):
    sec, lab = section or "", label
    if "Degree-Day Index" in lab:
        return "ddi_cool" if "Cooling" in lab else "ddi_heat"
    if "GHG Intensity" in lab:
        return "ghgint"
    if "Intensity (GJ/m2)" in lab or "Intensity (MJ/m2)" in lab:
        return "int_m2"
    if "Intensity (GJ/household)" in lab:
        return "int_hh"
    if sec.startswith("Gross Output Thermal"):
        return "thermal_hh" if "GJ/household" in sec else "thermal_m2"
    if "per Household" in sec:
        return "perhh"
    if re.search(r"\((PJ|Mt of CO2e|thousands|million m2)\)", lab):
        return "sum"
    if sec.startswith(("Heating System Stock Efficiencies", "Dual Heating", "New Unit Efficiencies",
                       "Stock Efficiencies", "Unit Capacity")):
        return "asis"
    if re.search(r"\((PJ|Mt of CO2e|thousands|million m2)\)", sec):
        return "sum"
    raise ValueError(f"unclassified row: section={section!r} label={label!r}")


def wmean(vals_by_region, weights_by_region, i):
    num = den = 0.0
    for v, w in zip(vals_by_region, weights_by_region):
        x, wi = v[i], w[i] if w is not None else None
        if x is None or not wi:
            continue
        num += x * wi
        den += wi
    return num / den if den else None


def total_energy_row(rows):
    for r in rows:
        if r["section"] is None and r["label"].startswith("Total") and "Energy Use" in r["label"]:
            return r["values"]
    return None


def den_row(rows, kind):
    """Denominator row of an intensity inside one table."""
    for r in rows:
        if kind == "m2" and (r["label"].startswith("Total Floor Space") or r["label"].startswith("Cooled Floor Space")):
            return r["values"]
        if kind == "hh" and r["label"].startswith("Total Households"):
            return r["values"]
    return None


def main():
    reg = {r: json.loads((JSON_DIR / f"res_{r}_detail.json").read_text(encoding="utf-8")) for r in REGIONS}
    ntab = 41
    stats = {"label_variants": [], "partial_null_cells": 0, "asis_max_spread": 0.0, "asis_unequal_rows": []}

    def rows_of(r, n):
        return reg[r]["tables"][str(n)]["rows"]

    # reference series per region used as weights
    hh = {r: next(x["values"] for x in rows_of(r, 1) if x["label"].startswith("Total Households")) for r in REGIONS}
    heat_pj = {r: next(x["values"] for x in rows_of(r, 8) if x["label"].startswith("Total Space Heating")) for r in REGIONS}
    cool_pj = {r: next(x["values"] for x in rows_of(r, 4) if x["label"].startswith("Total Space Cooling")) for r in REGIONS}
    arch = {r: reg[r]["derived"]["archetype"]["types"] for r in REGIONS}

    tables = {}
    for n in range(1, ntab + 1):
        base = rows_of("on", n)
        for r in REGIONS:  # layout identical across regions (verified at build time)
            other = rows_of(r, n)
            assert [x["section"] for x in other] == [x["section"] for x in base], (r, n)
            for xo, xb in zip(other, base):  # source labels occasionally differ by one year token
                if xo["label"] != xb["label"]:
                    assert re.sub(r"\d{4}", "Y", xo["label"]) == re.sub(r"\d{4}", "Y", xb["label"]), (r, n, xo["label"])
                    stats["label_variants"].append((r, n, xo["label"], xb["label"]))
        out_rows = []
        for k, row in enumerate(base):
            kind = classify(row["section"], row["label"])
            vs = [rows_of(r, n)[k]["values"] for r in REGIONS]
            res = []
            for i in range(NY):
                col = [v[i] for v in vs]
                if kind == "sum":
                    nn = [x for x in col if x is not None]
                    if nn and len(nn) < len(col):
                        stats["partial_null_cells"] += 1
                    res.append(round(sum(nn), 6) if nn else None)
                elif kind == "asis":
                    nn = [x for x in col if x is not None]
                    if nn:
                        spread = max(nn) - min(nn)
                        stats["asis_max_spread"] = max(stats["asis_max_spread"], spread)
                        if spread > 1e-6:
                            stats["asis_unequal_rows"].append((n, row["label"], i))
                        res.append(sum(nn) / len(nn))
                    else:
                        res.append(None)
                else:
                    res.append(None)  # weighted kinds filled below
            out_rows.append({"section": row["section"], "label": row["label"], "values": res, "_kind": kind})
        tables[n] = out_rows

    # ---- weighted kinds (need other aggregated/regional rows as weights) ----
    for n, rows in tables.items():
        for k, row in enumerate(rows):
            kind = row["_kind"]
            if kind not in ("int_m2", "int_hh", "ghgint", "ddi_heat", "ddi_cool", "perhh", "thermal_hh", "thermal_m2"):
                continue
            vs = [rows_of(r, n)[k]["values"] for r in REGIONS]
            for i in range(NY):
                if kind in ("int_m2", "int_hh"):
                    ws = [den_row(rows_of(r, n), "m2" if kind == "int_m2" else "hh") for r in REGIONS]
                elif kind == "ghgint":
                    ws = [total_energy_row(rows_of(r, n)) or total_energy_row(rows_of(r, 8)) for r in REGIONS]
                elif kind == "ddi_heat":
                    ws = [heat_pj[r] for r in REGIONS]
                elif kind == "ddi_cool":
                    ws = [cool_pj[r] for r in REGIONS]
                elif kind == "perhh":
                    ws = [hh[r] for r in REGIONS]
                else:  # thermal: weight by that type x vintage stock (hh) or floor space (m2)
                    tkey = next(TYPE_BY_NAME[nm] for nm in TYPE_BY_NAME if nm in row["section"])
                    # row index within section = vintage index
                    sec_rows = [x for x in rows if x["section"] == row["section"]]
                    vi = sec_rows.index(row)
                    fld = "stock_k" if kind == "thermal_hh" else "floor_m2_M"
                    ws = [arch[r][tkey][fld][vi] for r in REGIONS]
                row["values"][i] = wmean(vs, ws, i)
    for rows in tables.values():
        for row in rows:
            row.pop("_kind")
            row["values"] = [None if v is None else round(v, 6) for v in row["values"]]

    # ---- Table objects for reuse of the regional derived-series functions ----
    titles = reg["on"]["meta"]["titles"]
    tabs = {n: R.Table(n, titles[str(n)], tables[n]) for n in tables}

    # grid: implied average = sum(elec x factor) / sum(elec); flag interpolated share
    elec = {r: next(x["values"] for x in rows_of(r, 1) if x["section"] and x["section"].startswith("Energy Use by Energy Source")
                    and x["label"] == "Electricity") for r in REGIONS}
    grid = []
    for i, y in enumerate(YEARS):
        num = den = interp = 0.0
        for r in REGIONS:
            g = reg[r]["derived"]["grid"][i]
            e = elec[r][i] or 0
            num += e * g["g_per_kwh"]
            den += e
            if g["source"] != "published":
                interp += e
        share = interp / den if den else 0
        grid.append({"year": y, "g_per_kwh": round(num / den, 1),
                     "source": "published" if share == 0 else "interpolated",
                     "interp_share": round(share, 3)})

    # ghg_by_type: sum of regions (each already uses its own grid and gas factor)
    ghg = {}
    for key, *_ in R.TYPES:
        ghg[key] = {}
        for fuel in ("Electricity", "Natural Gas", "Heating Oil", "Other", "Wood"):
            ghg[key][fuel] = [round(sum(reg[r]["derived"]["ghg_by_type"][key][fuel][i] for r in REGIONS), 4)
                              for i in range(NY)]

    derived = {"grid": grid, "ghg_by_type": ghg,
               "appliance_uec": R.appliance_uec(tabs),
               "heating_adj": R.heating_adj(tabs),
               "archetype": R.archetype(tabs)}

    # ---- checks ----
    checks = R.run_checks(tabs)

    def add(name, a, b, tol):
        d = max(abs((x or 0) - (y or 0)) for x, y in zip(a, b))
        checks.append({"check": name, "max_abs_diff": round(d, 4), "ok": d <= tol})

    # recomputed intensities == aggregated intensity rows (T1)
    t1 = tabs[1]
    en, fl, hhs = t1.find(None, "Total Energy Use"), t1.find("Activity", "Total Floor Space"), t1.find("Activity", "Total Households")
    add("T1 GJ/m2 == PJ / Mm2", t1.find("Activity", "Energy Intensity (GJ/m2)"), [e / f for e, f in zip(en, fl)], 0.001)
    add("T1 GJ/household == PJ / households", t1.find("Activity", "Energy Intensity (GJ/household)"),
        [e * 1000 / h for e, h in zip(en, hhs)], 0.01)
    # the sums vs NRCan's own Canada release
    ca = json.loads((JSON_DIR / "res_ca.json").read_text(encoding="utf-8"))["records"]
    cmp_rows = []
    nr_tot = {x["year"]: x["energy_PJ"] for x in ca if set(x) == {"year", "energy_PJ", "ghg_Mt"}}
    ours = dict(zip(YEARS, en))
    diffs = [abs(ours[y] - nr_tot[y]) / nr_tot[y] * 100 for y in YEARS if y in nr_tot]
    cmp_rows.append(("total energy", max(diffs)))
    checks.append({"check": "Canada total energy vs NRCan Canada release (max % diff)",
                   "max_abs_diff": round(max(diffs), 3), "ok": max(diffs) <= 1.0})
    # by energy source
    by_src = {}
    for x in ca:
        if "energy_source" in x and "end_use" not in x and "building_type" not in x:
            by_src.setdefault(x["energy_source"], {})[x["year"]] = x["energy_PJ"]
    name_map = {"electricity": "Electricity", "natural_gas": "Natural Gas", "heating_oil": "Heating Oil",
                "other": "Other", "wood": "Wood"}
    for k, nm in name_map.items():
        if k in by_src:
            row = t1.find("Energy Use by Energy Source", nm)
            dd = [abs(row[i] - by_src[k][y]) / by_src[k][y] * 100 for i, y in enumerate(YEARS)
                  if y in by_src[k] and by_src[k][y]]
            checks.append({"check": f"Canada {nm} PJ vs NRCan Canada release (max % diff)",
                           "max_abs_diff": round(max(dd), 3), "ok": max(dd) <= 1.0})

    meta = dict(reg["on"]["meta"])
    meta.update({
        "region": "ca",
        "aggregated_from": REGIONS,
        "sources": {
            "tables": "Sum of the 11 regional NRCan CEUD 2023 residential files (10 provinces + Territories); NRCan's separate Canada release used only as a cross-check",
            "grid": "ECCC NIR 1990-2024, Annex 7, per region; Canada line = residential-electricity-weighted average",
            "fuel_factors": "ECCC Emission factors and reference values (natural gas per region; national oil)",
        },
        "grid_published_years": sorted({y for r in REGIONS for y in reg[r]["meta"]["grid_published_years"]}),
        "gas_kg_per_GJ_by_region": {r: reg[r]["meta"]["factors_kg_per_GJ"]["Natural Gas"] for r in REGIONS},
        "aggregation_stats": {
            "partial_null_cells": stats["partial_null_cells"],
            "label_variants": len(stats["label_variants"]),
            "asis_max_spread": round(stats["asis_max_spread"], 6),
            "asis_unequal_rows": len(stats["asis_unequal_rows"]),
        },
    })
    # implied national gas factor (kg/GJ) for display
    gas_pj = tabs[1].find("Energy Use by Energy Source", "Natural Gas")
    gas_mt = ghg[next(iter(ghg))]["Natural Gas"]
    meta["factors_kg_per_GJ"] = dict(reg["on"]["meta"]["factors_kg_per_GJ"])
    tot_gas_mt = [sum(ghg[k]["Natural Gas"][i] for k in ghg) for i in range(NY)]
    meta["factors_kg_per_GJ"]["Natural Gas"] = round(tot_gas_mt[-1] * 1000 / gas_pj[-1], 3)

    out = {"meta": meta,
           "tables": {str(n): {"title": titles[str(n)], "rows": tables[n]} for n in tables},
           "derived": derived, "checks": checks}
    OUT.write_text(json.dumps(out, separators=(",", ":"), ensure_ascii=False), encoding="utf-8")
    bad = [c for c in checks if not c["ok"]]
    print(f"wrote {OUT} ({OUT.stat().st_size/1024:.0f} KB); {len(checks)-len(bad)}/{len(checks)} checks OK")
    print("stats:", meta["aggregation_stats"])
    for c in checks:
        print(("  ok  " if c["ok"] else "  BAD ") + c["check"], c["max_abs_diff"])
    if stats["asis_unequal_rows"]:
        print("as-is rows that differ between regions:", stats["asis_unequal_rows"][:10])


if __name__ == "__main__":
    main()
