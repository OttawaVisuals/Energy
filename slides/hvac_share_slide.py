"""Slide mock: HVAC permit span as a share of build time, Calgary 3+ unit residential, 2019-2024.
Input: ../construction_json/calgary_project_timelines.json (summary['2019-2024']). Output: hvac_share_slide.png. Scratch."""
import json
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
m = json.load(open("../construction_json/calgary_project_timelines.json"))["summary"]["2019-2024"]["Residential 3+ units (MURB)"]
span, build, share, n, tot = m["HVAC_span_median"], m["build_days_median"], m["HVAC_span_share_of_build_pct_median"], m["all_four_trades_closed"], m["buildings"]
print(span, build, share, n, tot)
fig = plt.figure(figsize=(13.33, 7.5), dpi=150); ax = fig.add_axes([0,0,1,1]); ax.set_xlim(0,13.33); ax.set_ylim(0,7.5); ax.axis("off")
ink, org, grey = "#1e293b", "#c2410c", "#cbd5e1"
ax.text(0.7, 6.65, "The HVAC permit stays open for nearly half of construction", fontsize=27, fontweight="bold", color=ink, va="center")
ax.text(0.7, 6.05, "Larger residential buildings (3+ units), Calgary, 2019–2024", fontsize=15, color="#475569", va="center")
ax.text(0.7, 3.9, "~45%", fontsize=84, fontweight="bold", color=org, va="center")
ax.text(0.75, 2.75, "of build time", fontsize=18, color=ink, va="center")
x0, w, y, h = 5.2, 7.4, 3.6, 0.95
ax.add_patch(FancyBboxPatch((x0,y),w,h,boxstyle="round,pad=0,rounding_size=0.08",fc=grey,ec="none"))
ax.add_patch(FancyBboxPatch((x0,y),w*share/100,h,boxstyle="round,pad=0,rounding_size=0.08",fc=org,ec="none"))
ax.text(x0+w*share/100/2, y+h/2, "HVAC permit open\nabout 45% of build", color="white", fontsize=16, fontweight="bold", ha="center", va="center")
ax.text(x0+w*(share/100+1)/2, y+h/2, "rest of build", color="#475569", fontsize=15, ha="center", va="center")
ax.annotate("", xy=(x0,y-0.3), xytext=(x0+w,y-0.3), arrowprops=dict(arrowstyle="<->", color=ink, lw=1.5))
ax.text(x0+w/2, y-0.65, "Building permit issued to completion (100% of build time)", fontsize=15, ha="center", color=ink)
ax.text(x0, y+h+0.45, "Typical building (median share across buildings)", fontsize=13, color="#475569")
ax.plot([0.7,12.6],[1.55,1.55],color=grey,lw=1)
ax.text(0.7, 1.2, f"Based on {n:,} of {tot:,} buildings whose HVAC, plumbing, electrical and gas permits all closed. Typical building: {span}-day HVAC span, {build}-day build.", fontsize=11, color="#475569")
ax.text(0.7, 0.92, "Share = each building's own HVAC-span / build-time ratio, then the median; it stayed between 36% and 50% in every year.", fontsize=11, color="#475569")
ax.text(0.7, 0.65, "Source: City of Calgary Open Data (building and trade permits), matched by address. Closing dates are administrative.", fontsize=11, color="#475569")
plt.savefig("hvac_share_slide.png")
