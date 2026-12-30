"""
rates_etl.py

Builds the energy prices used by the Heat Pump Explorer, the Retrofit Explorer
and The Cold Call: one price per fuel and province or territory.

Inputs
- energy_price_inputs.json: prices read by hand from official pages, each with
  its link, the date it was checked and the date to look again (electricity,
  monthly gas charges, Alberta and New Brunswick gas, propane, wood).
- StatCan 25-10-0086: residential natural gas sales in dollars, m³ and
  customers, by province. Price = dollars / m³ over the latest 12 months.
- StatCan 18-10-0001: monthly heating oil price by city.

Outputs
- prices_json/<province>.json and prices_json/meta.json, for the Heat Pump
  Explorer and The Cold Call. Refreshed monthly by rates-refresh.yml.
- with --retrofits: utility_rates_reference.json/.csv, for the Retrofit
  Explorer. Run precompute_province_stats.py afterwards: the page's stored
  results use the same prices, so the two must change together.

Method
- Electricity: the Canada Energy Regulator's average price at 1,000 kWh a month.
  It includes delivery and fixed charges.
- Ontario electricity: time-of-use prices plus Hydro Ottawa's per-kWh delivery
  charges. The daily charge is separate and the rebate is not applied. Pages that
  need one price use the average at TOU_SPLIT.
- Gas: the StatCan average less the utility's monthly charge:
  average $/m³ - 12 x monthly charge / average m³ a year per customer.
  The monthly charge is kept separate. Today's charge is used for all 12 months.
- Alberta and New Brunswick gas: published delivery and supply rates (supply is the
  mean of the latest 12 months). StatCan's averages there are far below the
  published rates and the reason is not known.
- Heating oil: mean of the province's reporting cities, or of all reporting
  cities where a province has none.

Checks (any failure stops the run, so a bad pull is never published)
- every price is inside its PLAUSIBLE range
- Ontario's all-in bill is within 10% of the Canada Energy Regulator's figure
A hand-entered price past its review date prints a warning, does not stop the
run, and is listed in meta.json.

Usage:
    pip install requests pandas
    python rates_etl.py                # uses cached downloads if present
    python rates_etl.py --refresh      # downloads the StatCan tables again
    python rates_etl.py --retrofits    # also writes the Retrofit Explorer's file
"""

import argparse
import io
import json
import os
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

import requests
import pandas as pd

# =============================================================================
# CONFIG
# =============================================================================

REPO_ROOT = Path(__file__).resolve().parent.parent
CACHE_DIR = REPO_ROOT / "Python" / "rates_cache"
OUTPUT_DIR = REPO_ROOT / "prices_json"
INPUTS = REPO_ROOT / "Python" / "energy_price_inputs.json"
RETROFIT_JSON = REPO_ROOT / "utility_rates_reference.json"
RETROFIT_CSV = REPO_ROOT / "utility_rates_reference.csv"

WDS = "https://www150.statcan.gc.ca/t1/wds/rest"
OIL_PID = 18100001  # Monthly average retail prices, gasoline & fuel oil, by city
GAS_PID = 25100086  # Natural gas supply and disposition, monthly, by province
OIL_URL = "https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=1810000101"
GAS_URL = "https://www150.statcan.gc.ca/t1/tbl1/en/tv.action?pid=2510008601"

GJ_PER_M3 = 0.03798        # 10.55 kWh/m3 HHV — matches heatpump.html's engine
DAYS_PER_MONTH = 365 / 12
TOU_SPLIT = {"off": 0.63, "mid": 0.18, "on": 0.19}  # typical Ontario household
ONTARIO_CHECK_TOLERANCE = 0.10

PROVINCES = {
    "BC": "British Columbia", "AB": "Alberta", "SK": "Saskatchewan", "MB": "Manitoba",
    "ON": "Ontario", "QC": "Quebec", "NB": "New Brunswick", "NS": "Nova Scotia",
    "PE": "Prince Edward Island", "NL": "Newfoundland and Labrador",
    "YT": "Yukon", "NT": "Northwest Territories", "NU": "Nunavut",
}
# Provinces priced from StatCan gas sales. Alberta: see the docstring. The
# Northwest Territories have fewer than 600 gas customers and are left out.
GAS_PROVINCES = ("BC", "SK", "MB", "ON", "QC", "NS")

# Plausible ranges, set wider than any 2024-2026 price seen in these sources.
PLAUSIBLE = {
    "electricity": (0.06, 0.45),   # $/kWh
    "natural_gas": (0.15, 1.60),   # $/m³
    "heating_oil": (1.00, 3.50),   # $/L
    "propane": (0.50, 2.50),       # $/L
    "heating_wood": (0.03, 0.15),  # $/kWh
}

# --- OEB price-plan calendars (hardcoded). Rules are evaluated in order; first match wins; otherwise
# default_period. Holidays are treated as weekends by consumers that track
# them; treating them as weekdays instead shifts annual cost by well under 1%.
WINTER = [11, 12, 1, 2, 3, 4]
SUMMER = [5, 6, 7, 8, 9, 10]
TOU_CALENDAR = {
    "rules": [
        {"period": "on",  "months": WINTER, "days": "weekday", "hours": [7, 8, 9, 10, 17, 18]},
        {"period": "mid", "months": WINTER, "days": "weekday", "hours": [11, 12, 13, 14, 15, 16]},
        {"period": "on",  "months": SUMMER, "days": "weekday", "hours": [11, 12, 13, 14, 15, 16]},
        {"period": "mid", "months": SUMMER, "days": "weekday", "hours": [7, 8, 9, 10, 17, 18]},
    ],
    "default_period": "off",
}
ULO_CALENDAR = {
    "rules": [
        {"period": "ulo", "days": "all",     "hours": [23, 0, 1, 2, 3, 4, 5, 6]},
        {"period": "on",  "days": "weekday", "hours": [16, 17, 18, 19, 20]},
        {"period": "mid", "days": "weekday", "hours": [7, 8, 9, 10, 11, 12, 13, 14, 15, 21, 22]},
    ],
    "default_period": "off",
}

TODAY = datetime.now(timezone.utc).strftime("%Y-%m-%d")


# =============================================================================
# Fetch + cache
# =============================================================================

def fetch_statcan_table(pid, usecols, refresh=False):
    """One StatCan table as a full CSV, via the WDS zip endpoint."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    zip_path = CACHE_DIR / f"{pid}.zip"
    if refresh or not zip_path.exists() or zip_path.stat().st_size == 0:
        r = requests.get(f"{WDS}/getFullTableDownloadCSV/{pid}/en", timeout=60)
        r.raise_for_status()
        meta = r.json()
        if meta.get("status") != "SUCCESS":
            raise RuntimeError(f"getFullTableDownloadCSV {pid}: {meta.get('status')}")
        z = requests.get(meta["object"], timeout=300)
        z.raise_for_status()
        zip_path.write_bytes(z.content)
    zf = zipfile.ZipFile(zip_path)
    name = next(n for n in zf.namelist()
                if n.lower().endswith(".csv") and "metadata" not in n.lower())
    with zf.open(name) as f:
        return pd.read_csv(io.TextIOWrapper(f, encoding="utf-8"), usecols=usecols)


# =============================================================================
# Electricity
# =============================================================================

def cer_electricity(code, src):
    return {
        "utility": "Canada Energy Regulator, province average",
        "effective_date": src["rates_as_of"],
        "source_url": src["url"],
        "fixed_monthly_cad": 0.0,
        "volumetric_adders_cad_per_kwh": 0.0,
        "plans": {"flat": {"type": "flat", "price_cad_per_kwh": round(src["cents_per_kwh"][code] / 100, 4)}},
        "default_plan": "flat",
        "average_cad_per_kwh": round(src["cents_per_kwh"][code] / 100, 4),
        "all_in": True,
        "notes": ["Average price at 1,000 kWh a month, with delivery and fixed charges. "
                  "It assumes the cheapest plan available."],
    }


def ontario_electricity(src):
    tou = src["cad_per_kwh"]["tou"]
    average = sum(TOU_SPLIT[k] * tou[k] for k in TOU_SPLIT)
    adders = sum(src["delivery_cad_per_kwh"].values()) + src["line_loss_share_of_electricity"] * average
    return {
        "utility": "Hydro Ottawa",
        "effective_date": src["effective"],
        "source_url": src["url"],
        "fixed_monthly_cad": round(sum(src["fixed_cad_per_day"].values()) * DAYS_PER_MONTH, 2),
        "volumetric_adders_cad_per_kwh": round(adders, 5),
        "plans": {
            "tou": {"type": "tou", "prices_cad_per_kwh": tou, "calendar": TOU_CALENDAR},
            "ulo": {"type": "tou", "prices_cad_per_kwh": src["cad_per_kwh"]["ulo"], "calendar": ULO_CALENDAR},
        },
        "default_plan": "tou",
        "average_cad_per_kwh": round(average + round(adders, 5), 4),
        "all_in": False,
        "notes": [f"The {src['rebate_share']:.1%} Ontario Electricity Rebate is not applied, "
                  "so electricity costs are a little high."],
    }


def check_ontario(e, src, cer):
    """All-in Ontario price at 1,000 kWh, after the rebate, against the CER's."""
    ours = (e["average_cad_per_kwh"] + e["fixed_monthly_cad"] / 1000) * (1 - src["rebate_share"])
    theirs = cer["cents_per_kwh"]["ON"] / 100
    gap = ours / theirs - 1
    print(f"Ontario all-in at 1,000 kWh: ours {100*ours:.2f}¢, CER {100*theirs:.2f}¢, gap {gap:+.1%}")
    if abs(gap) > ONTARIO_CHECK_TOLERANCE:
        raise RuntimeError("Ontario electricity is too far from the CER's figure")
    return {"ours_cad_per_kwh": round(ours, 4), "cer_cad_per_kwh": theirs, "gap": round(gap, 3)}


# =============================================================================
# Natural gas
# =============================================================================

def statcan_gas(df):
    """{code: {average, use, months}} over each province's latest 12 months."""
    df = df[df["Supply and disposition"] == "Residential consumption"].dropna(subset=["VALUE"])
    scale = df["SCALAR_FACTOR"].str.strip().map({"units": 1, "thousands": 1000})
    if scale.isna().any():
        raise RuntimeError("25-10-0086: unexpected scalar factor")
    wide = df.assign(v=df["VALUE"] * scale).pivot(
        index=["GEO", "REF_DATE"], columns="Unit of measure", values="v")
    latest = wide.index.get_level_values("REF_DATE").max()
    out = {}
    for code in GAS_PROVINCES:
        w = wide.loc[PROVINCES[code]][["Canadian dollars", "Cubic metres", "Customers"]].dropna()
        w = w.sort_index().tail(12)
        span = pd.period_range(end=latest, periods=12, freq="M").astype(str).tolist()
        if list(w.index) != span:
            raise RuntimeError(f"25-10-0086: {code} does not have the 12 months to {latest}")
        out[code] = {"average": w["Canadian dollars"].sum() / w["Cubic metres"].sum(),
                     "use": w["Cubic metres"].sum() / w["Customers"].mean(),
                     "months": f"{w.index[0]} to {w.index[-1]}"}
    return out


def gas_entry(utility, effective, url, price, fixed, notes, fixed_url=None):
    """price: $/m³ without the monthly charge. fixed: $ a month."""
    return {"utility": utility, "effective_date": effective, "source_url": url,
            "fixed_monthly_cad": round(fixed, 2), "fixed_source_url": fixed_url or url,
            "marginal_cad_per_m3": round(price, 4), "notes": notes}


def statcan_gas_entry(name, stats, charge):
    """StatCan's average price less the utility's monthly charge."""
    fixed = charge.get("cad_per_month") or charge["cad_per_day"] * DAYS_PER_MONTH
    price = stats["average"] - 12 * fixed / stats["use"]
    return gas_entry(
        f"Statistics Canada, {name} average", stats["months"], GAS_URL, price, fixed,
        [f"What homes paid over 12 months, less {charge['utility']}'s monthly charge."], charge["url"])


def supply_mean(src):
    """Mean supply price over the latest 12 months entered, $/GJ, and the months."""
    supply = src["supply_cad_per_gj_by_month"]
    months = sorted(supply)[-12:]
    if len(months) < 12:
        raise RuntimeError(f"{src['name']}: fewer than 12 months of supply prices entered")
    return sum(supply[m] for m in months) / 12, f"Gas supply is the mean from {months[0]} to {months[-1]}."


def alberta_gas(src):
    supply, note = supply_mean(src)
    zones = [src["north"], src["south"]]
    delivery = sum(sum(z["cad_per_gj"].values()) for z in zones) / 2
    fixed = sum(z["fixed_cad_per_day"] for z in zones) / 2 * DAYS_PER_MONTH
    return gas_entry("ATCO Gas plus the default supply rate", src["effective"], src["url"],
                     (delivery + supply) * GJ_PER_M3, fixed,
                     [note + " City franchise fees are not included."])


def new_brunswick_gas(src):
    supply, note = supply_mean(src)
    return gas_entry("Liberty Utilities", src["effective"], src["url"],
                     (src["delivery_cad_per_gj"] + supply) * GJ_PER_M3, src["fixed_cad_per_month"], [note])


# =============================================================================
# Heating oil
# =============================================================================

def heating_oil(df):
    """{code: entry}: mean of the province's cities in the latest month."""
    oil = df[df["Type of fuel"].str.lower().str.contains("household heating fuel", na=False)]
    oil = oil.dropna(subset=["VALUE"])
    if oil.empty:
        raise RuntimeError("18-10-0001: no household heating fuel rows")
    month = oil["REF_DATE"].max()
    now = oil[oil["REF_DATE"] == month]
    out = {}
    for code, name in PROVINCES.items():
        rows = now[now["GEO"].str.contains(f", {name}", regex=False)]
        label = f"mean of {len(rows)} {name} cities" if len(rows) > 1 else name
        if rows.empty:
            rows, label = now, f"mean of all {len(now)} reporting cities"
        out[code] = {"cad_per_litre": round(rows["VALUE"].mean() / 100, 3), "ref_month": month,
                     "geo_used": label, "source": "StatCan 18-10-0001, household heating fuel"}
    return out


# =============================================================================
# Main
# =============================================================================

def check_ranges(provinces):
    bad = []
    for code, p in provinces.items():
        values = {"electricity": p["electricity"]["average_cad_per_kwh"],
                  "heating_oil": p["heating_oil"]["cad_per_litre"],
                  "propane": p["propane"]["cad_per_litre"],
                  "heating_wood": p["heating_wood"]["cad_per_kwh"]}
        if p["natural_gas"]:
            values["natural_gas"] = p["natural_gas"]["marginal_cad_per_m3"]
        for fuel, v in values.items():
            lo, hi = PLAUSIBLE[fuel]
            if not lo <= v <= hi:
                bad.append(f"{code} {fuel} {v} (expected {lo} to {hi})")
    if bad:
        raise RuntimeError("price out of range: " + "; ".join(bad))


def overdue(inputs):
    """Hand-entered prices whose review date has passed."""
    out = [{"input": k, "review_after": v["review_after"], "url": v["url"]}
           for k, v in inputs.items() if isinstance(v, dict) and v["review_after"] < TODAY]
    for o in out:
        print(f"WARNING: {o['input']} was due for a check after {o['review_after']}: {o['url']}")
        if os.environ.get("GITHUB_ACTIONS"):
            print(f"::warning::Energy price {o['input']} is due for a check: {o['url']}")
    return out


def write_retrofits(provinces, meta):
    """The Retrofit Explorer's table: one number per fuel and province."""
    out = {"generated": TODAY, "source": meta["sources"], "units": {
        "electricity": "cents_per_kwh", "natural_gas": "dollars_per_m3", "heating_oil": "cad_per_litre",
        "propane": "cad_per_litre", "heating_wood": "cad_per_kwh"}, "provinces": {}}
    lines = ["province,elec_cents_per_kwh,gas_dollars_per_m3,heating_oil_cad_per_litre,"
             "propane_cad_per_litre,heating_wood_cad_per_kwh"]
    for code in sorted(provinces):
        p = provinces[code]
        e, g = p["electricity"], p["natural_gas"]
        cents = round(100 * e["average_cad_per_kwh"], 2)
        entry = {"electricity": {"cents_per_kwh": cents, "source": e["utility"],
                                 "source_url": e["source_url"], "effective_date": e["effective_date"]}}
        if g:
            entry["natural_gas"] = {"dollars_per_m3": g["marginal_cad_per_m3"], "source": g["utility"],
                                    "source_url": g["source_url"], "effective_date": g["effective_date"]}
        for fuel in ("heating_oil", "propane", "heating_wood"):
            entry[fuel] = p[fuel]
        out["provinces"][code] = entry
        lines.append(f"{code},{cents},{g['marginal_cad_per_m3'] if g else ''},{p['heating_oil']['cad_per_litre']},"
                     f"{p['propane']['cad_per_litre']},{p['heating_wood']['cad_per_kwh']}")
    RETROFIT_JSON.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    RETROFIT_CSV.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {RETROFIT_JSON.name} and .csv — now run precompute_province_stats.py")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--refresh", action="store_true", help="download the StatCan tables again")
    ap.add_argument("--retrofits", action="store_true", help="also write the Retrofit Explorer's file")
    args = ap.parse_args()

    inputs = json.loads(INPUTS.read_text(encoding="utf-8"))
    cer, ont = inputs["electricity_cer"], inputs["electricity_ontario"]
    oil = heating_oil(fetch_statcan_table(OIL_PID, ["REF_DATE", "GEO", "Type of fuel", "VALUE"], args.refresh))
    gas = statcan_gas(fetch_statcan_table(GAS_PID, [
        "REF_DATE", "GEO", "Supply and disposition", "Unit of measure", "SCALAR_FACTOR", "VALUE"], args.refresh))

    provinces = {}
    for code, name in PROVINCES.items():
        elec = ontario_electricity(ont) if code == "ON" else cer_electricity(code, cer)
        if code == "AB":
            ng = alberta_gas(inputs["gas_alberta"])
        elif code == "NB":
            ng = new_brunswick_gas(inputs["gas_new_brunswick"])
        elif code in GAS_PROVINCES:
            ng = statcan_gas_entry(name, gas[code], inputs["gas_fixed_charges"]["provinces"][code])
        else:
            ng = None
        provinces[code] = {
            "province": code.lower(), "name": name, "electricity": elec, "natural_gas": ng,
            "heating_oil": oil[code],
            "propane": {"cad_per_litre": inputs["propane"]["cad_per_litre"],
                        "effective_date": inputs["propane"]["effective"]},
            "heating_wood": {"cad_per_kwh": inputs["heating_wood"]["cad_per_kwh"],
                             "effective_date": inputs["heating_wood"]["effective"]},
            "generated": TODAY,
        }

    check_ranges(provinces)
    ontario_check = check_ontario(provinces["ON"]["electricity"], ont, cer)
    late = overdue(inputs)

    print(f"\n{'':4s}{'elec $/kWh':>11s}{'gas $/m³':>10s}{'oil $/L':>9s}")
    for code, p in provinces.items():
        g = p["natural_gas"]
        print(f"{code:4s}{p['electricity']['average_cad_per_kwh']:11.4f}"
              f"{(format(g['marginal_cad_per_m3'], '.4f') if g else '-'):>10s}{p['heating_oil']['cad_per_litre']:9.3f}")

    meta = {
        "generated": TODAY,
        "sources": {
            **{k: {f: v[f] for f in ("name", "url", "checked", "review_after")}
               for k, v in inputs.items() if isinstance(v, dict)},
            "natural_gas": {"name": "Statistics Canada 25-10-0086, residential natural gas sales", "url": GAS_URL},
            "heating_oil": {"name": "Statistics Canada 18-10-0001, household heating fuel", "url": OIL_URL},
        },
        "units": {"electricity": "CAD/kWh", "natural_gas": "CAD/m³", "heating_oil": "CAD/L",
                  "propane": "CAD/L", "heating_wood": "CAD/kWh"},
        "tou_split": TOU_SPLIT,
        "ontario_check": ontario_check,
        "overdue": late,
        "not_included": "sales taxes on electricity and gas, the Ontario Electricity Rebate, Alberta gas franchise fees, monthly charges (listed separately)",
    }
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    for code, p in provinces.items():
        (OUTPUT_DIR / f"{code.lower()}.json").write_text(
            json.dumps(p, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (OUTPUT_DIR / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nwrote {len(provinces)} province files and meta.json to {OUTPUT_DIR.name}/")
    if args.retrofits:
        write_retrofits(provinces, meta)


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\nERROR: {e}", file=sys.stderr)
        sys.exit(1)
