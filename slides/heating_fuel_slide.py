"""Slide: Canadian space heating by fuel, residential + commercial/institutional combined, 2000 vs 2023.
Input: NRCan CEUD 2023, Canada, Table 7 (residential) and Table 37 (commercial/institutional), Space Heating Energy Use by Energy Source (PJ):
  oee.nrcan.gc.ca/corporate/statistics/neud/dpa/showTable.cfm?type=CP&sector=res&juris=ca&year=2023&rn=7&page=0
  oee.nrcan.gc.ca/corporate/statistics/neud/dpa/showTable.cfm?type=CP&sector=com&juris=ca&year=2023&rn=37&page=0
Combining: oil = heating oil + light fuel oil/kerosene + heavy fuel oil; other = 'Other' + commercial steam. Sums are ours, not NRCan's.
Output: heating_fuel_slide.png. Scratch."""
import textwrap
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
PJ = {  # (res, com) per fuel
    2000: {"Natural gas": 482.0+452.0, "Electricity": 188.5+60.8, "Oil": 118.0+49.8+16.8, "Wood": 90.2, "Other + steam": 11.3+23.4+0.3},
    2023: {"Natural gas": 424.4+509.6, "Electricity": 272.3+92.0, "Oil": 37.3+13.5+0.0, "Wood": 67.4, "Other + steam": 13.4+21.3+0.7},
}
col = {"Natural gas": "#c2410c", "Electricity": "#1d4ed8", "Oil": "#64748b", "Wood": "#15803d", "Other + steam": "#7c3aed"}
ink, mute, grey = "#1e293b", "#475569", "#e2e8f0"
fig = plt.figure(figsize=(13.33, 7.5), dpi=150); ax = fig.add_axes([0,0,1,1]); ax.set_xlim(0,13.33); ax.set_ylim(0,7.5); ax.axis("off")

def WT(x, y, s, n, **k):
    ax.text(x, y, chr(10).join(textwrap.wrap(s, n)), va="top", linespacing=1.35, **k)

ax.text(0.7, 6.8, "Gas still supplies about two-thirds of building heat in Canada", fontsize=24, fontweight="bold", color=ink, va="center")
ax.text(0.7, 6.25, "Space heating energy by fuel, residential + commercial/institutional buildings, 2000 and 2023", fontsize=15, color=mute, va="center")
x0, w, h = 2.2, 10.4, 1.05
for i, y_ in enumerate([2000, 2023]):
    y = 4.35 - i*1.75; tot = sum(PJ[y_].values()); x = x0
    ax.text(0.7, y+h/2+0.12, str(y_), fontsize=22, fontweight="bold", color=ink, va="center")
    ax.text(0.7, y+h/2-0.28, f"{tot:,.0f} PJ", fontsize=12, color=mute, va="center")
    for k, v in PJ[y_].items():
        wd = w*v/tot
        ax.add_patch(Rectangle((x, y), wd-0.03, h, fc=col[k], ec="none"))
        pct = v/tot*100
        if pct >= 8:
            ax.text(x+wd/2, y+h/2, f"{pct:.0f}%", fontsize=18, fontweight="bold", color="white", ha="center", va="center")
        x += wd
# legend
lx = x0
for k in PJ[2000]:
    ax.add_patch(Rectangle((lx, 2.2), 0.2, 0.2, fc=col[k], ec="none")); ax.text(lx+0.3, 2.3, k, fontsize=12.5, color=ink, va="center"); lx += 0.9 + 0.12*len(k)
WT(x0, 1.95, "Gas is flat in absolute terms (934 PJ in both years). Electricity gained by replacing oil: 249 to 364 PJ, while oil fell from 185 to 51 PJ.", 105, fontsize=13, color=ink)
ax.plot([0.7,12.6],[1.3,1.3],color=grey,lw=1)
WT(0.7, 1.22, "Space heating only (not water heating, lighting or appliances). Segments under 8% are unlabelled: wood 6% to 5%, other + district steam 2% in both years; district steam alone is 0.7 PJ in 2023.", 145, fontsize=10.5, color=mute)
WT(0.7, 0.55, "Source: NRCan Comprehensive Energy Use Database (CEUD), Canada, residential Table 7 and commercial/institutional Table 37. Combined totals and shares are our sums of the two tables.", 145, fontsize=10.5, color=mute)
plt.savefig("heating_fuel_slide.png")
