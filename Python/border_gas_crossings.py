"""Canada-US natural gas pipeline crossings: annual volumes + pipeline lines for the district energy deck map.

Inputs (all downloaded into Python/border_gas_cache/, which is gitignored scratch):
  1. CER "Pipeline Throughput and Capacity Data" (Open Government Licence - Canada), daily natural gas
     files: TC Canadian Mainline, Foothills, Alliance, Westcoast, TQM, M&NP.
     https://open.canada.ca/data/en/dataset/dc343c43-a592-4a27-8ee7-c77df56afb34
     Fields used: Key Point, Latitude, Longitude, Trade Type, Throughput (GJ/d), Throughput (1000 m3/d).
  2. "Canadian Pipeline" polylines, credited to the Canada Energy Regulator, hosted on ArcGIS Online
     (item 4e036b4f61a142a49e402bd781087876). CER says the geometry is "generalized". LICENCE NOT STATED
     on the item: keep the deck internal until CER confirms. Only the named gas systems are kept.
  3. Natural Earth 1:50m admin-1 boundaries (public domain) for the province/state outlines.

Outputs:
  slides/border_gas_crossings.json   annual import/export per crossing site, with metadata and caveats
  slides/border_gas_crossings.csv    same, flat
  slides/border_gas_lines.geojson    gas pipeline lines used on the map (EPSG:4326)

Method (two sentences): each CER row is one calendar day, so annual GJ = sum of that year's daily GJ/d, and annual
m3 = sum of daily 1000 m3/d x 1000. Only calendar years with a row for every day are reported.

Choices and limits (also stated on the slide / in the deck notes):
  - Crossings are the CER "key points" that CER labels import or export. NGTL has no border key point.
  - Some key points share a crossing area and are grouped into one site (SITE_OF below).
  - Brunswick Pipeline (Saint John to the M&NP border point) is NOT added: its gas enters the M&NP system, so adding it
    to the Baileyville crossing risks double counting. CER does not say; this is our assumption.
  - Volumes are CER-reported flows at the key point, not customs records.
  - Vector Pipeline and some other crossings have no CER throughput file: they appear as lines only.
Run:  python Python/border_gas_crossings.py
"""
import calendar, io, json, time, urllib.parse, urllib.request, zipfile
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
CACHE = Path(__file__).resolve().parent / "border_gas_cache"
OUT = ROOT / "slides"
CACHE.mkdir(exist_ok=True)
CER = "https://www.cer-rec.gc.ca/open/energy/throughput-capacity/{}-throughput-and-capacity.csv"
FILES = ["tcpl-mainline", "foothills", "alliance", "westcoast", "tqm", "mnp"]
LINES = "https://services6.arcgis.com/tboeqGwETr5ppr5Q/arcgis/rest/services/Canadian_Pipeline/FeatureServer/0/query"
GAS_SYSTEMS = ["Alliance", "Brunswick", "Foothills", "MNP", "NGTL", "TCPL", "TQM", "Vector", "Westcoast"]
NE = "https://naciscdn.org/naturalearth/50m/cultural/ne_50m_admin_1_states_provinces.zip"
UA = {"User-Agent": "Mozilla/5.0 (research script)"}

# CER key point -> crossing site shown on the map
SITE_OF = {
    "Baileyville, Ma. / St. Stephen N.B.": "Baileyville ME / St. Stephen NB",
    "East Hereford": "East Hereford QC",
    "Other US Northeast": "Philipsburg QC",
    "Iroquois": "Iroquois ON",
    "Chippawa": "Niagara ON", "Niagara": "Niagara ON",
    "St Clair": "St. Clair ON",
    "Emerson I": "Emerson MB", "Emerson II": "Emerson MB",
    "Border": "Alliance border SK",
    "Monchy": "Monchy SK",
    "Kingsgate": "Kingsgate BC",
    "Huntingdon Export": "Huntingdon BC",
}


def fetch(url, dest, tries=4):
    if dest.exists() and dest.stat().st_size > 0:
        return dest
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                dest.write_bytes(r.read())
            return dest
        except Exception as e:  # CER intermittently refuses connections; retry
            print("  retry", i + 1, url[-60:], e)
            time.sleep(5)
    raise SystemExit("could not fetch " + url)


def annual(df):
    """Daily rows -> annual totals per key point and trade type; keep only years with every day present."""
    df = df[df["Trade Type"].isin(["import", "export"])].copy()
    df["Date"] = pd.to_datetime(df["Date"])
    df["Year"] = df["Date"].dt.year
    g = df.groupby(["Key Point", "Trade Type", "Year"]).agg(
        days=("Date", "nunique"), gj=("Throughput (GJ/d)", "sum"), km3=("Throughput (1000 m3/d)", "sum"),
        lat=("Latitude", "first"), lon=("Longitude", "first"), pipeline=("Pipeline", "first")).reset_index()
    g["days_in_year"] = g["Year"].map(lambda y: 366 if calendar.isleap(y) else 365)
    g["complete"] = g["days"] == g["days_in_year"]
    return g


def main():
    frames = []
    for f in FILES:
        p = fetch(CER.format(f), CACHE / (f + ".csv"))
        d = pd.read_csv(p, encoding="utf-8-sig")
        d["Pipeline"] = d["Pipeline"].str.strip()
        frames.append(annual(d))
    a = pd.concat(frames, ignore_index=True)
    a["site"] = a["Key Point"].map(SITE_OF)
    unmapped = a[a["site"].isna()]["Key Point"].unique().tolist()
    if unmapped:
        raise SystemExit("key points without a site: %s" % unmapped)

    dropped = a[~a["complete"]][["Key Point", "Trade Type", "Year", "days", "days_in_year"]]
    print("partial years excluded (never silently dropped):")
    print(dropped.to_string(index=False))
    a = a[a["complete"]]

    # site-level: sum key points sharing a site; location = mean of key point coordinates
    s = a.groupby(["site", "Trade Type", "Year"]).agg(gj=("gj", "sum"), m3=("km3", lambda x: x.sum() * 1000),
        lat=("lat", "mean"), lon=("lon", "mean"), key_points=("Key Point", lambda x: sorted(set(x))),
        pipelines=("pipeline", lambda x: sorted(set(x)))).reset_index()
    s["PJ"] = s["gj"] / 1e6
    s["million_m3"] = s["m3"] / 1e6
    latest = int(s["Year"].max())

    # pipeline lines (gas systems only)
    q = urllib.parse.urlencode({"where": "1=1", "outFields": "pinfo_id,name_en", "f": "geojson", "outSR": 4326})
    gj = json.loads(fetch(LINES + "?" + q, CACHE / "canadian_pipeline.geojson").read_text(encoding="utf-8"))
    named = [f for f in gj["features"] if f["properties"].get("pinfo_id")]
    unnamed = len(gj["features"]) - len(named)
    keep = [f for f in named if f["properties"]["pinfo_id"] in GAS_SYSTEMS]
    print("pipeline features: %d total, %d named, %d kept as gas, %d unnamed (not used)" %
          (len(gj["features"]), len(named), len(keep), unnamed))
    (OUT / "border_gas_lines.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": keep}), encoding="utf-8")

    fetch(NE, CACHE / "ne_50m_admin_1.zip")

    rows = s.sort_values(["site", "Trade Type", "Year"])
    out = {
        "generated": time.strftime("%Y-%m-%d"),
        "latest_complete_year": latest,
        "units": "PJ and million m3 per calendar year; sums of CER daily values",
        "sources": {
            "volumes": "CER Pipeline Throughput and Capacity Data, natural gas (OGL-Canada)",
            "lines": "CER 'Canadian Pipeline' polylines via ArcGIS item 4e036b4f61a142a49e402bd781087876 (licence unconfirmed; geometry generalized)",
            "outlines": "Natural Earth 1:50m admin-1 (public domain)"},
        "caveats": [
            "CER-reported flows at key points, not customs records.",
            "Brunswick Pipeline excluded to avoid double counting with M&NP (assumption, CER does not state it).",
            "NGTL has no border key point; Vector and some other crossings have no CER throughput file.",
            "Pipeline lines are CER-generalized and Canada-only; routes in the US are not shown.",
            "St. Clair stopped reporting after 2017-10-31, so it has no complete recent year."],
        "partial_years_excluded": dropped.to_dict("records"),
        "sites": [{"site": r.site, "direction": r._2, "year": int(r.Year), "PJ": round(r.PJ, 2), "million_m3": round(r.million_m3, 1),
                   "lat": round(r.lat, 4), "lon": round(r.lon, 4), "key_points": r.key_points, "pipelines": r.pipelines}
                  for r in rows.rename(columns={"Trade Type": "_2"}).itertuples()],
    }
    (OUT / "border_gas_crossings.json").write_text(json.dumps(out, indent=1, default=str), encoding="utf-8")
    flat = rows.drop(columns=["key_points", "pipelines", "gj", "m3"]).round(3)
    flat.to_csv(OUT / "border_gas_crossings.csv", index=False)

    print("\nLatest complete year:", latest)
    t = s[s["Year"] == latest].pivot_table(index="site", columns="Trade Type", values="PJ", aggfunc="sum").fillna(0).round(1)
    t["net_export"] = (t.get("export", 0) - t.get("import", 0)).round(1)
    print(t.sort_values("net_export", ascending=False).to_string())
    print("\nBaileyville history (PJ):")
    print(s[s["site"].str.startswith("Baileyville")].pivot_table(index="Year", columns="Trade Type", values="PJ").round(1).to_string())


if __name__ == "__main__":
    main()
