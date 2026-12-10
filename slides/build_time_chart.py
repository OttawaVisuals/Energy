"""Slide chart: Canada average length of construction, 1990-2025 (CMHC SCSS via HMIP, CMAs only), styled to match the other district-energy slides.
Input: ../construction_json/ctime/ca.json. Output: build_time_canada.png. Scratch, not a pipeline deliverable."""
import json, collections, textwrap
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
s = json.load(open("../construction_json/ctime/ca.json"))["series"]
def annual(k):
    by = collections.defaultdict(list)
    for i, x in enumerate(s[k]["values"]):
        if x is not None: by[int(s[k]["start"][:4]) + i // 12].append(x)
    return {y: sum(a)/len(a) for y, a in by.items() if len(a) >= 12}
sg, al = annual("loc_dt_single"), annual("loc_dt_all")
ink, mute, grey, org, slate = "#1e293b", "#475569", "#e2e8f0", "#c2410c", "#475569"
fig = plt.figure(figsize=(13.33, 7.5), dpi=150)
bg = fig.add_axes([0,0,1,1]); bg.set_xlim(0,13.33); bg.set_ylim(0,7.5); bg.axis("off")
def WT(x, y, t, n, **k): bg.text(x, y, chr(10).join(textwrap.wrap(t, n)), va="top", linespacing=1.35, **k)
bg.text(0.7, 6.8, "New homes take at least twice as long to build as in the 1990s", fontsize=24, fontweight="bold", color=ink, va="center")
bg.text(0.7, 6.25, "Average months from construction start to completion, Canada's large cities, 1990 to 2025", fontsize=15, color=mute, va="center")
ax = fig.add_axes([0.075, 0.22, 0.86, 0.5])
yrs = list(range(1990, 2026)); nan = float("nan")
ax.plot(yrs, [sg.get(y, nan) for y in yrs], color=org, lw=3.5)
ax.plot(yrs, [al.get(y, nan) for y in yrs], color=slate, lw=3.5)
for d, c, dy, lab in ((sg, org, -26, "Single-detached"), (al, slate, 14, "All home types")):
    y0, y1 = 1994, max(d)
    for y in (y0, y1):
        ax.annotate(f"{d[y]:.1f}", (y, d[y]), textcoords="offset points", xytext=(0, dy), ha="center", color=c, fontsize=16, fontweight="bold")
    ax.text(2003 if lab == "Single-detached" else 1996, d[2003] - 1.2 if lab == "Single-detached" else 9.8, lab, color=c, fontsize=14, fontweight="bold")
ax.set_ylim(0, 23); ax.set_xlim(1989, 2026.5)
ax.set_ylabel("Months", fontsize=13, color=mute)
ax.tick_params(colors=mute, labelsize=12)
for sp in ("top", "right"): ax.spines[sp].set_visible(False)
for sp in ("left", "bottom"): ax.spines[sp].set_color(grey)
ax.grid(axis="y", color=grey, lw=1)
bg.plot([0.7, 12.6], [1.3, 1.3], color=grey, lw=1)
WT(0.7, 1.22, "Annual average of monthly values, Census Metropolitan Areas only (not small towns or rural areas). Full years only; 1992 and 1993 are not published, so they appear as a gap. Single-detached: 4.4 to 9.2 months (2.1 times); all home types: 6.8 to 18.8 months (2.8 times).", 145, fontsize=10.5, color=mute)
WT(0.7, 0.62, "Source: CMHC Starts and Completions Survey, via the CMHC Housing Market Information Portal.", 145, fontsize=10.5, color=mute)
plt.savefig("build_time_canada.png")
