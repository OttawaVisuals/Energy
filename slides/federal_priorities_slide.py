"""Slide: federal priorities and announcements touching buildings and electricity (list only; no district energy fit claimed).
Sources (read as search results, not primary pages opened in full; verify before presenting):
  Build Canada Homes launch, PM release 2025-09-14: pm.gc.ca/en/news/news-releases/2025/09/14/prime-minister-carney-launches-build-canada-homes
  BCH modern methods of construction RFI, 2026-02: canada.ca/en/housing-infrastructure-communities/news/2026/02/build-canada-homes-launches-request-for-information-on-modern-methods-of-construction.html
  Steel and lumber measures, PM release 2025-11-26: pm.gc.ca/en/news/news-releases/2025/11/26/prime-minister-carney-announces-new-measures-protect-and-transform
  Canada's 2035 target: canada.ca/en/services/environment/weather/climatechange/climate-plan/2035-emissions-reduction-target.html
  Greening Government Strategy: canada.ca/en/treasury-board-secretariat/services/innovation/greening-government/strategy.htm
  National Electricity Strategy, PM release 2026-05-14: pm.gc.ca/en/news/news-releases/2026/05/14/prime-minister-carney-announces-forthcoming-national-electricity
Output: federal_priorities_slide.png. Scratch."""
import textwrap
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
ink, mute, grey, org = "#1e293b", "#475569", "#e2e8f0", "#c2410c"
fig = plt.figure(figsize=(13.33, 7.5), dpi=150); ax = fig.add_axes([0,0,1,1]); ax.set_xlim(0,13.33); ax.set_ylim(0,7.5); ax.axis("off")
def WT(x, y, s, n, **k): ax.text(x, y, chr(10).join(textwrap.wrap(s, n)), va="top", linespacing=1.35, **k)
ax.text(0.7, 6.8, "What Ottawa is prioritizing for buildings and electricity", fontsize=24, fontweight="bold", color=ink, va="center")
ax.text(0.7, 6.25, "Federal announcements, 2025 to 2026. None of the releases reviewed mentions district energy.", fontsize=15, color=mute, va="center")
rows = [
 ("More homes", "Build Canada Homes launched Sept 2025 with $13 billion, part of a national effort to double housing construction. First: 4,000 factory-built homes on six federal sites."),
 ("Less construction time", "Factory-built, modular and mass-timber methods, with the 'potential to cut building timelines by up to 50%' (government estimate). Industry call for input on these methods, Feb 2026."),
 ("Supply chain", "Buy Canadian: federal contracts over $25 million prioritise Canadian steel and lumber. Steel import quotas tightened; rail freight for both to be cut 50% from spring 2026."),
 ("GHG emissions", "2035 target: 45 to 50% below 2005 levels. All new federal buildings to be net-zero, unless a life-cycle cost analysis points to net-zero-ready (Greening Government Strategy)."),
 ("Canadian jobs", "Build Canada Homes and Buy Canadian aim to build domestic supply chains and high-paying careers. Doubling the grid needs 130,000+ skilled workers by 2050."),
 ("Energy security", "Electricity strategy release (May 2026): 'supplying and controlling our own energy' is central to the mission, with electricity named the clear solution to energy security."),
 ("Electricity", "National Electricity Strategy (May 2026, in consultation): double grid capacity by 2050; natural gas stays in the mix. Retrofits for up to 1 million households (heat pumps)."),
]
y = 5.7; rh = 0.66
for i, (lab, txt) in enumerate(rows):
    yy = y - i*rh
    ax.plot([0.7, 12.6], [yy+0.12, yy+0.12], color=grey, lw=1)
    ax.text(0.7, yy-0.12, lab, fontsize=16, fontweight="bold", color=org, va="center")
    WT(3.7, yy, txt, 94, fontsize=12.5, color=ink)
ax.plot([0.7, 12.6], [1.2, 1.2], color=grey, lw=1)
WT(0.7, 1.12, "These are announcements and stated goals, not results. Figures and the 50% timeline estimate are the government's own. No row says district energy would help; that link is for the talk to argue.", 150, fontsize=10.5, color=mute)
WT(0.7, 0.62, "Sources: Prime Minister's Office releases (2025-09-14, 2025-11-26, 2026-05-14); Build Canada Homes (Feb 2026); Environment and Climate Change Canada (2035 target); Treasury Board Secretariat (Greening Government Strategy).", 150, fontsize=10.5, color=mute)
plt.savefig("federal_priorities_slide.png")
