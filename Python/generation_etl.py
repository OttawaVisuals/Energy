"""
generation_etl.py

Builds generation_json/generation.json for generation.html ("how many
all-electric homes can one power plant unit supply?").

Inputs (downloaded into Python/generation_cache/, --refresh re-downloads):
  * NRCan Canadian Wind Turbine Database (XLSX)        -> typical turbine size
  * NACEI Renewable Energy Power Plants, 1 MW or more  -> hydro station sizes (Aug 2017)
  * NRCan PV potential by municipality (CSV, kWh/kWp)  -> solar yield by province
  * StatCan 25-10-0022 (capacity) and 25-10-0015 (monthly generation)
                                                       -> capacity factors by province
  * Local fsa_json/ (EnerGuide retrofit pairs, built by ers_web_pipeline.py)
                                                       -> electricity use of all-electric
                                                          heat pump homes

Outputs: generation_json/generation.json
Method and limits: docs/GENERATION.md

Usage: python Python/generation_etl.py [--refresh]
Needs: openpyxl
"""
import calendar
import collections
import csv
import glob
import io
import json
import statistics
import sys
import urllib.request
import zipfile
from datetime import date
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "Python"))
from fsa_json_codec import decode  # noqa: E402

CACHE = ROOT / "Python" / "generation_cache"
OUT = ROOT / "generation_json" / "generation.json"

_FTP = "https://ftp.cartes.canada.ca/pub/nrcan_rncan/"
SOURCES = {
    "turbines.xlsx": _FTP + "Wind-energy_Energie-eolienne/wind_turbines_database/Wind_Turbine_Database_en.xlsx",
    "plants.xlsx": "https://ftp.maps.canada.ca/pub/nacei_cnaie/energy_infrastructure/PowerPlantsRenewGE1MW_NorthAmerica_201708.xlsx",
    "pv.csv": "https://ftp.maps.canada.ca/pub/nrcan_rncan/Solar-energy_Energie-solaire/photovoltaic_canada_photovoltaique/municip_potentiel-potential.csv",
    "25100022.zip": "https://www150.statcan.gc.ca/n1/tbl/csv/25100022-eng.zip",
    "25100015.zip": "https://www150.statcan.gc.ca/n1/tbl/csv/25100015-eng.zip",
}

# code, StatCan / NRCan name, fsa_json folder
PROVINCES = [
    ("BC", "British Columbia", "BC"), ("AB", "Alberta", "AB"),
    ("SK", "Saskatchewan", "SK"), ("MB", "Manitoba", "MB"),
    ("ON", "Ontario", "ON"), ("QC", "Quebec", "QC"),
    ("NB", "New Brunswick", "NB"), ("NS", "Nova Scotia", "NS"),
    ("PE", "Prince Edward Island", "PE"), ("NL", "Newfoundland and Labrador", "NF"),
]
CF_YEARS = (2023, 2024, 2025)
TURBINE_YEARS = 5  # median of turbines commissioned in the latest N years
GEN_TYPES = {
    "Wind power turbine": "wind",
    "Hydraulic turbine": "hydro",
    "Nuclear steam turbine": "nuclear",
}
CLASS_ALL = "Total all classes of electricity producer"


def fetch(refresh):
    CACHE.mkdir(parents=True, exist_ok=True)
    for name, url in SOURCES.items():
        path = CACHE / name
        if path.exists() and not refresh:
            continue
        print("downloading", url)
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (data pipeline)"})
        with urllib.request.urlopen(req, timeout=300) as r:
            path.write_bytes(r.read())


def sheet_rows(path):
    rows = openpyxl.load_workbook(path, read_only=True).active.iter_rows(values_only=True)
    head = next(rows)
    return [dict(zip(head, r)) for r in rows if r[0]]


def turbine_size():
    rows = sheet_rows(CACHE / "turbines.xlsx")
    dated = []
    for r in rows:
        year = str(r["Commissioning"])[:4]
        kw = r["Turbine Rated Capacity (kW)"]
        if year.isdigit() and isinstance(kw, (int, float)):
            dated.append((int(year), kw))
    last = max(y for y, _ in dated)
    recent = [kw for y, kw in dated if y > last - TURBINE_YEARS]
    return {
        "mw": statistics.median(recent) / 1000,
        "n": len(recent),
        "n_all": len(rows),
        "from": last - TURBINE_YEARS + 1,
        "to": last,
    }


def hydro_sizes():
    v = sorted(
        r["Hydroelectric (MW)"] for r in sheet_rows(CACHE / "plants.xlsx")
        if r["Country"] == "Canada" and (r["Hydroelectric (MW)"] or 0) > 0
    )
    n = len(v)
    return {"p25": v[n // 4], "median": statistics.median(v), "p75": v[3 * n // 4],
            "n": n, "vintage": "2017-08"}


def solar_yield():
    with open(CACHE / "pv.csv", encoding="latin-1", newline="") as f:
        rows = list(csv.reader(f))[4:]
    by = collections.defaultdict(list)
    for r in rows:
        if r[2].startswith("Annual"):
            by[r[0].split("/")[0]].append(float(r[4]))  # column 4: latitude tilt
    return {name: (statistics.median(v), len(v)) for name, v in by.items()}


def statcan(table):
    with zipfile.ZipFile(CACHE / f"{table}.zip") as z:
        with z.open(f"{table}.csv") as raw:
            for r in csv.DictReader(io.TextIOWrapper(raw, encoding="utf-8-sig", newline="")):
                if r["Class of electricity producer"] == CLASS_ALL:
                    yield r


def capacity_factors():
    """{(geo, tech): factor}, pooled over CF_YEARS; only where all years are complete."""
    cap, gen, months = {}, collections.defaultdict(float), collections.Counter()
    for table in ("25100022", "25100015"):
        for r in statcan(table):
            tech = GEN_TYPES.get(r["Type of electricity generation"])
            if not tech or not r["VALUE"]:
                continue
            key = (r["GEO"], tech, int(r["REF_DATE"][:4]))
            if table == "25100022":
                cap[key] = float(r["VALUE"]) / 1000  # kW -> MW
            else:
                gen[key] += float(r["VALUE"])        # MWh
                months[key] += 1
    out = {}
    for geo, tech in {(k[0], k[1]) for k in cap}:
        keys = [(geo, tech, y) for y in CF_YEARS]
        if all(cap.get(k) and months[k] == 12 for k in keys):
            possible = sum(cap[k] * (8784 if calendar.isleap(k[2]) else 8760) for k in keys)
            out[(geo, tech)] = sum(gen[k] for k in keys) / possible
    return out


def home_use():
    """Median post-retrofit electricity (MWh/yr) of all-electric heat pump homes."""
    values, qa = collections.defaultdict(list), collections.Counter()
    for path in glob.glob(str(ROOT / "fsa_json" / "*" / "*.json")):
        with open(path, encoding="utf-8") as f:
            raw = json.load(f)
        if not isinstance(raw, dict) or "rows" not in raw:
            continue
        data = decode(raw)
        folder = Path(path).parent.name
        ix = {c: i for i, c in enumerate(data["columns"])}
        other = [ix[f"Post_{x}"] for x in ("NaturalGas", "Oil", "Propane", "Wood")]
        for r in data["rows"]:
            qa["rows"] += 1
            elec = r[ix["Post_Electricity"]]
            if not r[ix["Post_HPType"]]:
                qa["no_heat_pump"] += 1
            elif elec is None or any(r[i] is None for i in other):
                qa["missing_fuel_value"] += 1
            elif any(r[i] > 0 for i in other):
                qa["uses_another_fuel"] += 1
            elif r[ix["Post_SolarPV"]] not in (None, "", 0, "0"):
                qa["has_solar_pv"] += 1
            elif elec <= 0:
                qa["zero_electricity"] += 1
            else:
                qa["kept"] += 1
                values[folder].append(elec / 1000)
    return {k: (statistics.median(v), len(v)) for k, v in values.items()}, dict(qa)


def main():
    fetch("--refresh" in sys.argv)
    cf, pv = capacity_factors(), solar_yield()
    homes, qa = home_use()
    provinces = []
    for code, name, folder in PROVINCES:
        factors = {}
        for tech in ("wind", "hydro", "nuclear"):
            geo = name
            if (geo, tech) not in cf:
                # No local fleet: borrow and say which.
                geo = "Ontario" if tech == "nuclear" else "Canada"
            factors[tech] = {"cf": round(cf[(geo, tech)], 4), "from": geo}
        factors["solar"] = {"cf": round(pv[name][0] / 8760, 4), "from": name,
                            "kwh_per_kwp": round(pv[name][0]), "n": pv[name][1]}
        provinces.append({
            "code": code, "name": name,
            "home_mwh": round(homes[folder][0], 2), "home_n": homes[folder][1],
            "factors": factors,
        })
    out = {
        "built": date.today().isoformat(),
        "cf_years": list(CF_YEARS),
        "turbine": turbine_size(),
        "hydro": hydro_sizes(),
        "home_qa": qa,
        "provinces": provinces,
    }
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1), encoding="utf-8")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
