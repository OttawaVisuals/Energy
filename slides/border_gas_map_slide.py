"""Slide: Canada-US natural gas pipeline crossings, net flow in 2025, with the Maritimes crossing history.
Inputs (made by Python/border_gas_crossings.py): border_gas_crossings.json, border_gas_lines.geojson,
  Python/border_gas_cache/ne_50m_admin_1.zip (Natural Earth outlines, public domain).
Volumes: CER Pipeline Throughput and Capacity Data (OGL-Canada), sums of daily values. Lines: CER-generalized polylines
(third-party copy, licence unconfirmed: internal draft only). Net = exports minus imports at the crossing.
Output: border_gas_map_slide.png. Scratch."""
import json, textwrap
from pathlib import Path
import geopandas as gpd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pyproj import Transformer

HERE = Path(__file__).resolve().parent
D = json.loads((HERE / "border_gas_crossings.json").read_text(encoding="utf-8"))
YEAR = D["latest_complete_year"]
lines = gpd.read_file(HERE / "border_gas_lines.geojson").set_crs(4326).to_crs(3347)
ne = gpd.read_file("zip://" + str(HERE.parent / "Python/border_gas_cache/ne_50m_admin_1.zip")).to_crs(3347)
ca, us = ne[ne["admin"] == "Canada"], ne[ne["admin"] == "United States of America"]
to_xy = Transformer.from_crs(4326, 3347, always_xy=True).transform

# net PJ per site in the latest complete year (positive = exported from Canada)
site = {}
for r in D["sites"]:
    if r["year"] != YEAR: continue
    s = site.setdefault(r["site"], {"lat": r["lat"], "lon": r["lon"], "export": 0.0, "import": 0.0})
    s[r["direction"]] += r["PJ"]
for s in site.values(): s["net"] = s["export"] - s["import"]
hist = {d: {r["year"]: r["PJ"] for r in D["sites"] if r["site"].startswith("Baileyville") and r["direction"] == d} for d in ("export", "import")}

ink, mute, grey = "#1e293b", "#475569", "#e2e8f0"
EXP, IMP = "#c2410c", "#1d4ed8"
fig = plt.figure(figsize=(13.33, 7.5), dpi=150)
bg = fig.add_axes([0, 0, 1, 1]); bg.set_xlim(0, 13.33); bg.set_ylim(0, 7.5); bg.axis("off")
def WT(x, y, s, n, **k): bg.text(x, y, chr(10).join(textwrap.wrap(s, n)), va="top", linespacing=1.35, **k)

bg.text(0.7, 7.0, "Most crossings export gas; the Maritimes crossing now brings it in", fontsize=22, fontweight="bold", color=ink, va="center")
bg.text(0.7, 6.5, f"Net natural gas flow across the Canada-US border by pipeline crossing, {YEAR} (petajoules, PJ)", fontsize=15, color=mute, va="center")

# ---- map ----
pts = [to_xy(lo, la) for lo in range(-128, -56, 2) for la in (40.5, 55.5)]
x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts); y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
mp = fig.add_axes([0.03, 0.17, 0.67, 0.62]); mp.set_xlim(x0, x1); mp.set_ylim(y0, y1); mp.set_aspect("equal"); mp.axis("off")
ca.plot(ax=mp, fc="#ffffff", ec="#94a3b8", lw=0.5); us.plot(ax=mp, fc="#f1f5f9", ec="#cbd5e1", lw=0.5)
mp.set_facecolor("none")
lines[lines["pinfo_id"] != "MNP"].plot(ax=mp, color="#64748b", lw=0.9, zorder=3)
lines[lines["pinfo_id"] == "MNP"].plot(ax=mp, color=IMP, lw=1.6, zorder=3)
# bubble area proportional to |net|; label offsets chosen by hand (lon, lat of text)
LAB = {"Kingsgate BC": (-119.5, 44.3, "center"), "Huntingdon BC": (-124.0, 47.6, "right"), "Monchy SK": (-108.5, 44.8, "center"),
       "Alliance border SK": (-101.5, 53.8, "center"), "Emerson MB": (-95.5, 52.0, "left"),
       "Niagara ON": (-84.0, 41.8, "center"), "Iroquois ON": (-78.5, 47.2, "right"), "Philipsburg QC": (-73.5, 49.7, "center"),
       "East Hereford QC": (-66.5, 49.6, "left"), "Baileyville ME / St. Stephen NB": (-62.0, 42.3, "center")}
for name, s in site.items():
    x, y = to_xy(s["lon"], s["lat"]); c = EXP if s["net"] >= 0 else IMP
    mp.scatter([x], [y], s=abs(s["net"]) * 1.6 + 6, color=c, alpha=0.78, ec="white", lw=0.8, zorder=5)
    lx, ly, ha = LAB[name]; tx, ty = to_xy(lx, ly)
    short = name.replace(" / St. Stephen NB", " / St. Stephen NB")
    verb = "net export" if s["net"] >= 0 else "net import"
    mp.annotate(f"{short}\n{abs(s['net']):,.0f} PJ {verb}", (x, y), (tx, ty), fontsize=9.5, color=ink, ha=ha, va="center", zorder=6,
                fontweight="bold" if "Baileyville" in name else "normal", linespacing=1.25,
                arrowprops=dict(arrowstyle="-", color="#94a3b8", lw=0.7, shrinkA=2, shrinkB=3))
# legend
lg = fig.add_axes([0.04, 0.17, 0.2, 0.09]); lg.axis("off"); lg.set_xlim(0, 1); lg.set_ylim(0, 1)
lg.scatter([0.04], [0.8], s=60, color=EXP, alpha=0.78); lg.text(0.1, 0.8, "net exporter", fontsize=10, color=ink, va="center")
lg.scatter([0.04], [0.45], s=60, color=IMP, alpha=0.78); lg.text(0.1, 0.45, "net importer", fontsize=10, color=ink, va="center")
lg.plot([0.0, 0.08], [0.1, 0.1], color=IMP, lw=1.6); lg.text(0.1, 0.1, "M&NP pipeline (to the Maritimes)", fontsize=10, color=ink, va="center")

# ---- inset: Baileyville history ----
ch = fig.add_axes([0.75, 0.50, 0.22, 0.24])
yrs = sorted(hist["import"])
ch.plot(yrs, [hist["import"][y] for y in yrs], color=IMP, lw=2.2); ch.plot(yrs, [hist["export"][y] for y in yrs], color=EXP, lw=2.2)
for sp in ("top", "right"): ch.spines[sp].set_visible(False)
for sp in ("left", "bottom"): ch.spines[sp].set_color("#94a3b8")
ch.tick_params(labelsize=9, colors=mute); ch.set_xticks([2006, 2012, 2018, 2025]); ch.set_ylim(0, 145)
ch.text(2025.3, hist["import"][YEAR], "in", color=IMP, fontsize=10, fontweight="bold", va="center")
ch.text(2025.3, 8, "out", color=EXP, fontsize=10, fontweight="bold", va="center")
ch.text(2010.5, 122, "Out of Canada", color=EXP, fontsize=10, fontweight="bold", va="center")
ch.set_xlim(2006, 2027)
bg.text(0.745 * 13.33, 0.745 * 7.5 + 0.1, "Maritimes crossing (Baileyville ME /\nSt. Stephen NB), PJ per year", fontsize=11, color=ink, fontweight="bold", va="bottom", linespacing=1.3)
imp0, imp1 = hist["import"][2006], hist["import"][YEAR]
# cross-check, StatCan table 25-10-0086-01 (natural gas supply and disposition, monthly), 2025, 12 months, our sums: New Brunswick imports from the US 61 PJ, Ontario 1,051 PJ
WT(0.745 * 13.33, 3.4, f"Imports here rose from {imp0:,.1f} PJ in 2006 to {imp1:,.0f} PJ in {YEAR}; exports fell from {hist['export'][2006]:,.0f} PJ to {hist['export'][YEAR]:,.1f} PJ. StatCan reports the same 61 PJ for New Brunswick. Niagara is the largest net import shown; Ontario's US imports total 1,051 PJ (StatCan), but several crossings have no CER data.", 40, fontsize=10.5, color=ink)

bg.plot([0.7, 12.6], [1.2, 1.2], color=grey, lw=1)
WT(0.7, 1.12, "Measured: CER-reported daily flows at each border key point, summed by calendar year (1 PJ = 1,000,000 GJ). Net = exports minus imports. Crossings sharing an area are combined. Brunswick Pipeline is left out so its gas is not counted twice with M&NP (our assumption). "
   "Pipeline lines are CER-generalized, Canada-only and not to scale; some crossings (for example Vector) have no CER volume file and show as lines only.", 165, fontsize=9, color=mute)
WT(0.7, 0.5, "Source: Canada Energy Regulator, Pipeline Throughput and Capacity Data (Open Government Licence - Canada), data to 2026-09-30; CER pipeline system lines; Natural Earth outlines.", 165, fontsize=9, color=mute)
plt.savefig(HERE / "border_gas_map_slide.png")
# map-only picture for the editable deck (title, chart and notes are native there)
from matplotlib.transforms import Bbox
fig.canvas.draw()
bb = Bbox.union([mp.get_position(), lg.get_position()]).transformed(fig.transFigure + fig.dpi_scale_trans.inverted())
plt.savefig(HERE / "border_gas_map_only.png", bbox_inches=bb, transparent=True)
print("saved", bb.width, bb.height)
