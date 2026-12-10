"""Slide: barriers to district (thermal energy network) scaling in Canada.
Source: Building Decarbonization Alliance + Dunsky Energy + Climate Advisors, 'Thermal Energy Networks in Canada' (2025 white paper),
as summarised in districtenergy.html section 03. Findings are the report's analysis, not primary documents.
Output: district_energy_barriers_slide.png. Scratch."""
import textwrap
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
ink, mute, grey, org = "#1e293b", "#475569", "#e2e8f0", "#c2410c"
fig = plt.figure(figsize=(13.33, 7.5), dpi=150); ax = fig.add_axes([0,0,1,1]); ax.set_xlim(0,13.33); ax.set_ylim(0,7.5); ax.axis("off")

def WT(x, y, s, n, **k):
    ax.text(x, y, chr(10).join(textwrap.wrap(s, n)), va="top", linespacing=1.35, **k)

ax.text(0.7, 6.8, "What holds district energy back is mostly not technology", fontsize=24, fontweight="bold", color=ink, va="center")
ax.text(0.7, 6.25, "Four barriers identified by industry analysts (Building Decarbonization Alliance and Dunsky, 2025)", fontsize=15, color=mute, va="center")
items = [
 ("1", "Uneven financing", "A gas utility recovers pipe costs through rates spread over a huge customer base. A new thermal network must recover its capital from the few customers it serves."),
 ("2", "Rules not in place", "As of May 2025 only the BC Utilities Commission has a regulatory framework for thermal utilities. The national model code counts network heat pumps at a COP of 1.0."),
 ("3", "Nobody in charge", "No designated entity champions and coordinates a project, so one actor ends up as both developer and advocate."),
 ("4", "Limited capacity", "Municipalities hold most of the tools but have small budgets and little thermal expertise. No systematic local waste-heat mapping, so opportunities go unseen."),
]
cw, ch, gx, gy, x0, y0 = 5.85, 1.7, 0.3, 0.25, 0.7, 2.2
for i, (n, head, body) in enumerate(items):
    r, c = divmod(i, 2); x = x0 + c*(cw+gx); y = y0 + (1-r)*(ch+gy)
    ax.add_patch(FancyBboxPatch((x, y), cw, ch, boxstyle="round,pad=0,rounding_size=0.1", fc="#f8fafc", ec=grey, lw=1.5))
    ax.text(x+0.3, y+ch-0.45, n, fontsize=26, fontweight="bold", color=org, va="center")
    ax.text(x+0.85, y+ch-0.45, head, fontsize=18, fontweight="bold", color=ink, va="center")
    ax.text(x+0.3, y+ch-0.85, "\n".join(textwrap.wrap(body, 62)), fontsize=12.5, color=mute, va="top", linespacing=1.4)
WT(0.7, 1.98, "Policy context: the federal consumer carbon price was repealed in April 2025, and Alberta and Ontario have moved to limit municipal standards above the provincial code.", 135, fontsize=11.5, color=ink)
ax.plot([0.7,12.6],[1.45,1.45],color=grey,lw=1)
WT(0.7, 1.2, "These are the report's findings, not a measurement. The same paper says networks are 'not inherently low carbon' and may not always cut energy costs versus today's fossil heating.", 145, fontsize=10.5, color=mute)
WT(0.7, 0.55, "Source: Building Decarbonization Alliance and Dunsky Energy + Climate Advisors, 'Thermal Energy Networks in Canada' (2025), as summarised on our District Energy page, section 03.", 145, fontsize=10.5, color=mute)
plt.savefig("district_energy_barriers_slide.png")
