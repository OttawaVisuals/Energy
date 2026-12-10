"""Slide: district energy penetration, Canada vs Denmark vs Sweden, each on its own published yardstick (not directly comparable).
Canada: CEEDC District Energy Report 2023 (districtenergy/curated/report_2023.json headline): share_of_building_thermal_energy_pct 3.1
  (apartment, commercial, institutional only; report says it understates), share_of_national_building_stock_pct 1.4 (floor area, 441.6M of 31.8B ft2),
  buildings_served 3,222 (92 of 238 systems reported a count; floor area reported by 135 of 238).
Denmark / Sweden: as shown on districtenergy.html section 04 (RAP / DBDH for Denmark; Stockholm Environment Institute for Sweden), checked 2026-09-04.
Output: district_energy_countries_slide.png. Scratch."""
import textwrap
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
ink, mute, grey, org, blue = "#1e293b", "#475569", "#e2e8f0", "#c2410c", "#1d4ed8"
fig = plt.figure(figsize=(13.33, 7.5), dpi=150); ax = fig.add_axes([0,0,1,1]); ax.set_xlim(0,13.33); ax.set_ylim(0,7.5); ax.axis("off")

def WT(x, y, s, n, **k):
    ax.text(x, y, chr(10).join(textwrap.wrap(s, n)), va="top", linespacing=1.35, **k)

ax.text(0.7, 6.8, "District energy: a few percent in Canada, most homes in Denmark", fontsize=23, fontweight="bold", color=ink, va="center")
ax.text(0.7, 6.25, "Each country's own published measure. The yardsticks differ, so read across with care.", fontsize=15, color=mute, va="center")
cards = [
 ("Canada", org, [("3.1%", "of building heat energy*"), ("1.4%", "of building floor area"), ("3,222+", "buildings connected**")]),
 ("Denmark", blue, [("~70%", "of households connected"), ("2 in 3", "Danish homes")]),
 ("Sweden", blue, [(">50%", "of all building heat"), ("~90%", "of multi-family heat demand")]),
]
cw, gap, x0, y0, ch = 3.8, 0.3, 0.7, 1.85, 3.85
for i, (name, c, kp) in enumerate(cards):
    x = x0 + i*(cw+gap)
    ax.add_patch(FancyBboxPatch((x, y0), cw, ch, boxstyle="round,pad=0,rounding_size=0.1", fc="#f8fafc", ec=grey, lw=1.5))
    ax.add_patch(FancyBboxPatch((x, y0+ch-0.1), cw, 0.1, boxstyle="square,pad=0", fc=c, ec="none"))
    ax.text(x+0.3, y0+ch-0.45, name, fontsize=20, fontweight="bold", color=ink, va="center")
    for j, (v, k) in enumerate(kp):
        yy = y0+ch-1.35 - j*0.95
        ax.text(x+0.3, yy, v, fontsize=34 if j == 0 else 24, fontweight="bold", color=c, va="center")
        ax.text(x+0.3, yy-0.45 if j == 0 else yy-0.38, k, fontsize=13, color=mute, va="center")
ax.plot([0.7,12.6],[1.55,1.55],color=grey,lw=1)
WT(0.7, 1.45, "* Canada: apartment, commercial and institutional buildings only (no houses); CEEDC says this understates district energy, since non-respondents are excluded.", 145, fontsize=10.5, color=mute)
WT(0.7, 0.98, "** At least: only 92 of 238 systems reported a building count; floor area from 135 of 238. 2023 survey response rate was 21%, with older values carried forward.", 145, fontsize=10.5, color=mute)
WT(0.7, 0.51, "Sources: CEEDC District Energy Report 2023 (Canada; share of heat from NRCan CEUD 2023); Regulatory Assistance Project and DBDH (Denmark); Stockholm Environment Institute (Sweden).", 145, fontsize=10.5, color=mute)
plt.savefig("district_energy_countries_slide.png")
