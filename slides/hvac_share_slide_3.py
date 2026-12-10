"""Slide mock: HVAC permit span as share of build time for 3 building types, Calgary 2019-2024.
Input: ../construction_json/calgary_project_timelines.json (summary['2019-2024']). Output: hvac_share_slide_3.png. Scratch."""
import json
import matplotlib; matplotlib.use("Agg")
from matplotlib.patches import FancyBboxPatch
import matplotlib.pyplot as plt
S = json.load(open("../construction_json/calgary_project_timelines.json"))["summary"]["2019-2024"]
rows = [("Larger residential\n(3+ units)", "Residential 3+ units (MURB)", False),
        ("Houses\n(1 unit)", "Residential 1 unit/none", True),
        ("Non-residential", "Non-residential", False)]
ink, org, light, grey = "#1e293b", "#c2410c", "#e9a98b", "#e2e8f0"
fig = plt.figure(figsize=(13.33, 7.5), dpi=150); ax = fig.add_axes([0,0,1,1]); ax.set_xlim(0,13.33); ax.set_ylim(0,7.5); ax.axis("off")
ax.text(0.7, 6.8, "The HVAC permit stays open for roughly half of construction", fontsize=24, fontweight="bold", color=ink, va="center")
ax.text(0.7, 6.25, "HVAC permit span as a share of building-permit-to-completion time, Calgary, 2019–2024", fontsize=15, color="#475569", va="center")
x0, w, h = 3.7, 6.6, 0.8
for i, (lab, key, thin) in enumerate(rows):
    m = S[key]; sh = m["HVAC_span_share_of_build_pct_median"]; y = 4.55 - i*1.25
    ax.text(0.7, y+h/2, lab, fontsize=16, fontweight="bold", color=ink, va="center")
    ax.add_patch(FancyBboxPatch((x0,y),w,h,boxstyle="round,pad=0,rounding_size=0.08",fc=grey,ec="none"))
    ax.add_patch(FancyBboxPatch((x0,y),w*sh/100,h,boxstyle="round,pad=0,rounding_size=0.08",fc=light if thin else org,ec="none"))
    ax.text(x0+w*sh/100-0.15, y+h/2, f"{int(sh+0.5)}%", fontsize=22, fontweight="bold", color="white" if not thin else ink, ha="right", va="center")
    note = f"{m['all_four_trades_closed']:,} of {m['buildings']:,} buildings" + ("  ·  small sample" if thin else "")
    ax.text(x0+w+0.2, y+h/2, note, fontsize=11, color="#b45309" if thin else "#475569", va="center", wrap=True)
ax.text(x0, 1.55, "Bar = 100% of the build, from building permit issued to completion.", fontsize=12, color="#475569")
ax.plot([0.7,12.6],[1.2,1.2],color=grey,lw=1)
ax.text(0.7, 0.88, "Share = each building's own HVAC-span / build-time ratio, then the median. Only buildings whose HVAC, plumbing, electrical and gas permits all closed are counted.", fontsize=10.5, color="#475569")
ax.text(0.7, 0.58, "Houses: that is 0.7% of houses, a selected group; read as 'roughly half to two-thirds'. Source: City of Calgary Open Data, permits matched by address.", fontsize=10.5, color="#475569")
plt.savefig("hvac_share_slide_3.png")
