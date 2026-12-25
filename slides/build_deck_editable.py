"""Build the district energy deck as a fully editable PowerPoint (native text boxes, tables and charts; one map picture on the border-crossings slide).
Inputs: numbers copied from the slide scripts in this folder (sources in each script's docstring) and build_time_data.json
(annual CMHC averages written from ../construction_json/ctime/ca.json). The design-process slides (3b, 3c, 4b) take their numbers
and quotes from ../docs/DESIGN_PROCESS_SOURCES.md. Output: district_energy_deck_editable.pptx. Scratch."""
import json
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.dml import MSO_LINE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_MARKER_STYLE, XL_LABEL_POSITION
from pptx.oxml.ns import qn
from lxml import etree

INK, MUTE, GREY, ORG, BLUE, WHITE, CARD = (RGBColor.from_string(h) for h in
    ("1E293B", "475569", "E2E8F0", "C2410C", "1D4ED8", "FFFFFF", "F8FAFC"))
FONT = "Calibri"
prs = Presentation(); prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)

def text(slide, x, y, w, h, s, size=14, bold=False, color=INK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, name=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name: tb.name = name
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    lines = s if isinstance(s, list) else [s]
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = ln
        r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color; r.font.name = FONT
    return tb

def header(slide, title, sub):
    text(slide, 0.7, 0.45, 11.9, 0.8, title, 32, True, INK, anchor=MSO_ANCHOR.MIDDLE, name="Title")
    text(slide, 0.7, 1.3, 11.9, 0.5, sub, 16, False, MUTE, anchor=MSO_ANCHOR.MIDDLE, name="Subtitle")

def footer(slide, notes_line, source_line):
    ln = slide.shapes.add_connector(1, Inches(0.7), Inches(6.45), Inches(12.6), Inches(6.45))
    ln.line.color.rgb = GREY; ln.line.width = Pt(1)
    text(slide, 0.7, 6.52, 11.9, 0.5, notes_line, 11, False, MUTE, name="Footnote")
    text(slide, 0.7, 7.0, 11.9, 0.4, source_line, 11, False, MUTE, name="Source")

def card(slide, x, y, w, h):
    sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.adjustments[0] = 0.04
    sh.fill.solid(); sh.fill.fore_color.rgb = CARD
    sh.line.color.rgb = GREY; sh.line.width = Pt(1.5); sh.shadow.inherit = False
    return sh

def box(slide, x, y, w, h, s="", fill=None, line=None, dash=False, size=12, color=INK, bold=False,
        shape=MSO_SHAPE.ROUNDED_RECTANGLE, name=None, align=PP_ALIGN.CENTER):
    """Filled or outlined shape with centred text (used for the design-stage and Gantt slides)."""
    sh = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if name: sh.name = name
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE: sh.adjustments[0] = 0.18
    if shape in (MSO_SHAPE.CHEVRON, MSO_SHAPE.PENTAGON): sh.adjustments[0] = 0.3
    sh.shadow.inherit = False
    if fill: sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor.from_string(fill)
    else: sh.fill.background()
    if line:
        sh.line.color.rgb = RGBColor.from_string(line); sh.line.width = Pt(1.5)
        if dash: sh.line.dash_style = MSO_LINE.DASH
    else: sh.line.fill.background()
    tf = sh.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.04); tf.margin_top = tf.margin_bottom = 0
    for i, ln in enumerate(s if isinstance(s, list) else [s]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = ln
        r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color if isinstance(color, RGBColor) else RGBColor.from_string(color); r.font.name = FONT
    return sh

def new_slide(notes):
    s = prs.slides.add_slide(prs.slide_layouts[6]); s.notes_slide.notes_text_frame.text = notes; return s

# ---- 1. Space heating by fuel ------------------------------------------------
PJ = {2000: {"Natural gas": 482.0+452.0, "Electricity": 188.5+60.8, "Oil": 118.0+49.8+16.8, "Wood": 90.2, "Other + district steam": 11.3+23.4+0.3},
      2023: {"Natural gas": 424.4+509.6, "Electricity": 272.3+92.0, "Oil": 37.3+13.5+0.0, "Wood": 67.4, "Other + district steam": 13.4+21.3+0.7}}
FCOL = {"Natural gas": "C2410C", "Electricity": "1D4ED8", "Oil": "64748B", "Wood": "15803D", "Other + district steam": "7C3AED"}
s = new_slide("Space heating by fuel, residential + commercial/institutional, 2000 vs 2023. Source: NRCan CEUD 2023 tables res 7 and com 37 (oee.nrcan.gc.ca). Combined shares are our sums of the two tables. District steam is 0.7 PJ in 2023.")
header(s, "Gas still supplies about two-thirds of building heat in Canada",
       "Space heating energy by fuel, residential + commercial/institutional buildings, 2000 and 2023 (share of total)")
cd = CategoryChartData(); cd.categories = [f"2023 ({sum(PJ[2023].values()):,.0f} PJ)", f"2000 ({sum(PJ[2000].values()):,.0f} PJ)"]
for k in PJ[2000]:
    cd.add_series(k, [round(PJ[2023][k]/sum(PJ[2023].values())*100, 1), round(PJ[2000][k]/sum(PJ[2000].values())*100, 1)])
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_STACKED, Inches(0.7), Inches(2.0), Inches(11.9), Inches(3.0), cd); gf.name = "Heating fuel chart"
ch = gf.chart; ch.font.name = FONT; ch.font.size = Pt(14); ch.font.color.rgb = MUTE
ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(14)
pl = ch.plots[0]; pl.gap_width = 45; pl.overlap = 100
ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False; ch.value_axis.maximum_scale = 100; ch.value_axis.minimum_scale = 0
ch.category_axis.tick_labels.font.size = Pt(16); ch.category_axis.tick_labels.font.bold = True; ch.category_axis.format.line.color.rgb = GREY
for ser in pl.series:
    ser.format.fill.solid(); ser.format.fill.fore_color.rgb = RGBColor.from_string(FCOL[ser.name])
    if ser.name in ("Natural gas", "Electricity", "Oil"):
        dl = ser.data_labels; dl.show_value = True; dl.number_format = '0"%"'; dl.number_format_is_linked = False
        dl.font.size = Pt(18); dl.font.bold = True; dl.font.color.rgb = WHITE; dl.position = XL_LABEL_POSITION.CENTER
text(s, 0.7, 5.15, 11.9, 1.0,
     ["Gas is flat in absolute terms (934 PJ in both years). Electricity gained by replacing oil: 249 to 364 PJ, while oil fell from 185 to 51 PJ."], 16, False, INK, name="Takeaway")
footer(s, "Space heating only (not water heating, lighting or appliances). Unlabelled segments: wood 6% to 5%, other + district steam 2% in both years; district steam alone is 0.7 PJ in 2023.",
       "Source: NRCan Comprehensive Energy Use Database (CEUD), Canada, residential Table 7 and commercial/institutional Table 37. Combined totals and shares are our sums of the two tables.")

# ---- 1b. Border gas crossings (map picture + native text and chart) ----------------
BG = json.load(open("border_gas_crossings.json", encoding="utf-8")); BY = BG["latest_complete_year"]
bh = {d: {r["year"]: r["PJ"] for r in BG["sites"] if r["site"].startswith("Baileyville") and r["direction"] == d} for d in ("import", "export")}
s = new_slide("DRAFT, internal only: the pipeline line layer is a third-party ArcGIS copy of CER's generalized pipeline system and its licence is unconfirmed (ask CER before sharing outside the team). "
              "Volumes: CER Pipeline Throughput and Capacity Data (OGL-Canada), daily values summed by calendar year, 2025 is the latest complete year (data run to 2026-09-30). Net = exports minus imports at the border key point. "
              "Brunswick Pipeline is excluded so its gas is not double counted with M&NP: our assumption, CER does not state it. NGTL has no border key point. Vector and some other crossings have no CER volume file. "
              "Cross-check: StatCan table 25-10-0086-01 (2025, our sums of 12 months) gives New Brunswick imports from the US of 61 PJ, matching CER at Baileyville (60.7 PJ); Ontario imports from the US are 1,051 PJ, far more than the 288 PJ at Niagara, because Vector, Great Lakes and other crossings have no CER volume file. Border counts are not gas of US origin: Ontario also exports 245 PJ and passes 423 PJ to Quebec. Flow at Baileyville is not proof that it is all Maritimes supply. Map picture made by border_gas_map_slide.py; the chart is native and editable.")
header(s, "Most crossings export gas; the Maritimes crossing now brings it in",
       f"Net natural gas flow across the Canada-US border by pipeline crossing, {BY} (petajoules, PJ)")
s.shapes.add_picture("border_gas_map_only.png", Inches(0.5), Inches(2.0), width=Inches(8.4)).name = "Border crossings map"
text(s, 9.15, 1.95, 3.6, 0.55, "Maritimes crossing (Baileyville ME / St. Stephen NB), PJ per year", 13, True, INK, name="Chart title")
yrs = sorted(bh["import"]); cd = CategoryChartData(); cd.categories = [str(y) for y in yrs]
cd.add_series("Into Canada", [bh["import"][y] for y in yrs]); cd.add_series("Out of Canada", [bh["export"][y] for y in yrs])
gf = s.shapes.add_chart(XL_CHART_TYPE.LINE, Inches(9.05), Inches(2.5), Inches(3.7), Inches(2.3), cd); gf.name = "Maritimes crossing history"
ch = gf.chart; ch.font.name = FONT; ch.font.size = Pt(11); ch.font.color.rgb = MUTE
ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(11)
ch.value_axis.has_major_gridlines = False; ch.value_axis.format.line.color.rgb = GREY; ch.category_axis.format.line.color.rgb = GREY
ch.category_axis.tick_labels.font.size = Pt(10); ch.value_axis.tick_labels.font.size = Pt(10)
for ser, col in zip(ch.plots[0].series, (BLUE, ORG)):
    ser.format.line.color.rgb = col; ser.format.line.width = Pt(2.5); ser.smooth = False; ser.marker.style = XL_MARKER_STYLE.NONE
text(s, 9.15, 4.9, 3.6, 1.5,
     f"Imports here rose from {bh['import'][2006]:.1f} PJ in 2006 to {bh['import'][BY]:.0f} PJ in {BY}; exports fell from {bh['export'][2006]:.0f} PJ to {bh['export'][BY]:.1f} PJ. "
     "StatCan reports the same 61 PJ for New Brunswick. Niagara is the largest net import shown; Ontario's US imports total 1,051 PJ (StatCan), but several crossings have no CER data.", 12, False, INK, name="Takeaway")
footer(s, "Measured: CER daily flows at each border key point, summed by year; net = exports minus imports. Brunswick Pipeline left out to avoid double counting with M&NP (our assumption). Lines are CER-generalized, Canada-only, not to scale.",
       "Source: Canada Energy Regulator, Pipeline Throughput and Capacity Data (OGL-Canada), data to 2026-09-30; CER pipeline lines (licence unconfirmed); Natural Earth outlines.")

# ---- 2. Countries ------------------------------------------------------------
s = new_slide("Each country's own metric, not directly comparable. Canada: CEEDC District Energy Report 2023 (3.1% of building heat energy covers apartment/commercial/institutional only, which CEEDC says understates; 1.4% of floor area; 3,222+ buildings, reported by 92 of 238 systems). Denmark and Sweden: RAP, DBDH, Stockholm Environment Institute, as on our District Energy page (checked 2026-09-04).")
header(s, "A few percent in Canada, most homes in Denmark",
       "Each country's own published measure. The yardsticks differ, so read across with care.")
cards = [("Canada", ORG, [("3.1%", "of building heat energy*"), ("1.4%", "of building floor area"), ("3,222+", "buildings connected**")]),
         ("Denmark", BLUE, [("~70%", "of households connected"), ("2 in 3", "Danish homes")]),
         ("Sweden", BLUE, [(">50%", "of all building heat"), ("~90%", "of multi-family heat demand")])]
cw, gap = 3.8, 0.3
for i, (name, col, kp) in enumerate(cards):
    x = 0.7 + i*(cw+gap); card(s, x, 2.0, cw, 4.2)
    text(s, x+0.3, 2.15, cw-0.6, 0.5, name, 22, True, INK, name=f"{name} name")
    for j, (v, k) in enumerate(kp):
        y = 2.75 + j*1.15
        text(s, x+0.3, y, cw-0.6, 0.6, v, 36 if j == 0 else 28, True, col, name=f"{name} value {j+1}")
        text(s, x+0.3, y+0.58, cw-0.6, 0.4, k, 14, False, MUTE, name=f"{name} label {j+1}")
footer(s, "* Canada: apartment, commercial and institutional buildings only (no houses); CEEDC says this understates district energy, since non-respondents are excluded.  ** At least: only 92 of 238 systems reported a building count; floor area from 135 of 238. 2023 survey response rate was 21%, with older values carried forward.",
       "Sources: CEEDC District Energy Report 2023 (Canada; share of heat from NRCan CEUD 2023); Regulatory Assistance Project and DBDH (Denmark); Stockholm Environment Institute (Sweden).")

# ---- 3. Construction time ----------------------------------------------------
D = json.load(open("build_time_data.json"))
s = new_slide("CMHC Starts and Completions Survey via HMIP, Census Metropolitan Areas only. Single-detached 4.4 to 9.2 months (2.1x); all home types 6.8 to 18.8 months (2.8x). 1992-93 not published, shown as a gap. The data show the trend only; nothing here shows district energy shortens construction.")
header(s, "New homes take at least twice as long to build as in the 1990s",
       "Average months from construction start to completion, Canada's large cities, 1990 to 2025")
cd = CategoryChartData(); cd.categories = [str(y) for y in D["years"]]
cd.add_series("All home types", D["all"]); cd.add_series("Single-detached", D["single"])
gf = s.shapes.add_chart(XL_CHART_TYPE.LINE, Inches(0.7), Inches(1.9), Inches(11.9), Inches(4.4), cd); gf.name = "Construction time chart"
ch = gf.chart; ch.font.name = FONT; ch.font.size = Pt(13); ch.font.color.rgb = MUTE
ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(14)
for ser, col in zip(ch.plots[0].series, ("475569", "C2410C")):
    ser.smooth = False; ser.format.line.color.rgb = RGBColor.from_string(col); ser.format.line.width = Pt(3.5)
    ser.marker.style = XL_MARKER_STYLE.NONE
    for idx in (D["years"].index(1994), len(D["years"])-1):
        v = (D["all"] if ser.name == "All home types" else D["single"])[idx]
        pt = ser.points[idx]; pt.data_label.has_text_frame = True; pt.data_label.text_frame.text = f"{v:.1f}"
        pt.data_label.position = XL_LABEL_POSITION.ABOVE if ser.name == "All home types" else XL_LABEL_POSITION.BELOW
        r = pt.data_label.text_frame.paragraphs[0].runs[0]; r.font.size = Pt(16); r.font.bold = True; r.font.color.rgb = RGBColor.from_string(col)
va = ch.value_axis; va.minimum_scale = 0; va.maximum_scale = 22; va.major_unit = 5
va.major_gridlines.format.line.color.rgb = GREY; va.format.line.fill.background()
va.has_title = True; va.axis_title.text_frame.text = "Months"; va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(13)
ca = ch.category_axis; ca.format.line.color.rgb = GREY
cat = ca._element
skip = etree.SubElement(cat, qn("c:tickLblSkip")); skip.set("val", "5")
mskip = etree.SubElement(cat, qn("c:tickMarkSkip")); mskip.set("val", "5")
nm = cat.find(qn("c:noMultiLvlLbl"))
if nm is not None:
    cat.remove(skip); cat.remove(mskip); nm.addprevious(skip); nm.addprevious(mskip)
footer(s, "Annual average of monthly values, Census Metropolitan Areas only (not small towns or rural areas). Full years only; 1992 and 1993 are not published, so they appear as a gap. Single-detached: 4.4 to 9.2 months (2.1 times); all home types: 6.8 to 18.8 months (2.8 times).",
       "Source: CMHC Starts and Completions Survey, via the CMHC Housing Market Information Portal.")

# ---- 3b. Design stages (standard sequence + who is documented) ----------------
# Sources and caveats: ../docs/DESIGN_PROCESS_SOURCES.md sections 2 and 4.
s = new_slide("Sequence of stages: Calgary design standard 2.4 (2023, Alberta design professions' seven-phase process), OAA Canadian Handbook of Practice 2.3.1 (2009), RIBA Plan of Work 2020 for the project-start stage (our alignment, not an official crosswalk). Who joins when: UBC Buildings 2024 (two integrated-delivery social housing projects), OAA bid guidance (2 to 6 weeks). Equal widths show order only. No source found for how and who decides to develop a site.")
header(s, "Before anyone builds: the design stages, in order",
       "A standard sequence. Equal widths show order, not duration. Dashed = no source found, or absent in the case studied.")
PH = ["Project start", "Pre-design", "Schematic design", "Design development", "Contract documents", "Tender", "Construction"]
CAP = ["Site, zoning, market, budget", "Brief, program, cost check", "Layout and massing chosen", "Systems and details developed",
       "Full drawings and specifications", "Bids and contract award", "Build, then handover"]
X0, CW = 2.75, (12.6 - 2.75) / 7
for i, (p, c) in enumerate(zip(PH, CAP)):
    if i == 0: box(s, X0 + i*CW, 1.95, CW - 0.02, 0.8, p, None, "475569", True, 11, "475569", True, MSO_SHAPE.PENTAGON, f"Stage {i+1}")
    else: box(s, X0 + i*CW, 1.95, CW - 0.02, 0.8, p, "334155" if i < 5 else ("64748B" if i == 5 else "15803D"), None, False, 11, WHITE, True, MSO_SHAPE.PENTAGON, f"Stage {i+1}")
    text(s, X0 + i*CW + 0.12, 2.82, CW - 0.3, 0.6, c, 11, False, MUTE, PP_ALIGN.CENTER, name=f"Stage {i+1} caption")
def span(c0, c1): return X0 + c0*CW + 0.02, (c1 - c0 + 1)*CW - 0.06
ROWS_W = [("Developer / owner", [(0, 1, "No source found", None, "475569", True, "475569"), (2, 5, "Approves each phase (OAA)", "E2E8F0", None, False, INK)]),
          ("Architect", [(1, 6, "Leads design, pre-design to construction (OAA)", "1D4ED8", None, False, WHITE)]),
          ("Engineers", [(1, 1, "Not yet", None, "C2410C", True, "C2410C"), (2, 3, "Join at schematic (2 projects)", "C2410C", None, False, WHITE)]),
          ("Energy modeller", [(1, 3, "From the conceptual stage (UBC)", "7C3AED", None, False, WHITE)]),
          ("Bidders", [(5, 5, "2 to 6 weeks", "64748B", None, False, WHITE)])]
for r, (lab, bars) in enumerate(ROWS_W):
    y = 3.6 + r*0.5
    text(s, 0.7, y, 1.95, 0.4, lab, 13, True, INK, anchor=MSO_ANCHOR.MIDDLE, name=f"Row label {r+1}")
    for (c0, c1, t, fill, line, dash, tc) in bars:
        x, w = span(c0, c1); box(s, x, y, w, 0.4, t, fill, line, dash, 11, tc, False, name=f"{lab} bar")
footer(s, "Stage alignment is ours (RIBA 0-1 'define and brief' placed at project start). The engineers' bar rests on two integrated-delivery housing projects and may start later on conventional ones; nothing measured shows that. Engineers' role after design development not checked.",
       "Sources: Calgary design standard 2.4 (2023); OAA Handbook of Practice 2.3.1; RIBA Plan of Work 2020; UBC, Buildings (2024); OAA bid guidance. Details: docs/DESIGN_PROCESS_SOURCES.md.")

# ---- 3c. How long design takes (two published schedules) ------------------------
s = new_slide("University of Guelph 'Life of a Project' schedule (medium complexity, consultants involved, construction value $0.6M to $2.5M): durations are the template's working days; start weeks read off its Gantt chart (about +/-1 week); phases overlap. Pre-design to construction documents spans about 40 weeks. Vermont Dept. of Buildings and General Services example design schedules, Jan 2022: small 24, medium 45, large 65 months. Both are planning templates for institutional buildings, not measured projects and not housing. CMHC's 3 to 5 years for design and development of housing is a statement in a 2025 CMHC Housing Observer article with no stated method.")
header(s, "How long design takes: two schedules, none for housing",
       "Planning templates for institutional buildings. Nobody publishes measured design times for Canadian housing.")
GX, GS = 2.6, 5.3 / 104          # chart left edge (in), inches per week
GANTT = [("Inception", 0, 10.4, "94A3B8"), ("Initiation", 9.8, 11, "94A3B8"), ("Pre-design", 20.7, 10, "1D4ED8"), ("Schematic design", 30.7, 12, "1D4ED8"),
         ("Design development", 36.9, 9, "1D4ED8"), ("Construction docs", 45.7, 15, "1D4ED8"), ("Contractor selection", 45.7, 6, "64748B"),
         ("Tender", 55.6, 10.6, "64748B"), ("Construction", 66, 36, "15803D")]
text(s, 0.7, 1.9, 7.3, 0.3, "University of Guelph, medium project ($0.6M to $2.5M), weeks from request", 13, True, INK, name="Gantt title")
bx0, bx1 = GX + 20.7*GS, GX + 60.7*GS
br = s.shapes.add_connector(1, Inches(bx0), Inches(2.45), Inches(bx1), Inches(2.45)); br.line.color.rgb = BLUE; br.line.width = Pt(2.25)
text(s, bx0, 2.18, bx1 - bx0, 0.25, "Design: about 40 weeks", 12, True, BLUE, PP_ALIGN.CENTER, name="Design bracket")
for i, (lab, st, wk, col) in enumerate(GANTT):
    y = 2.6 + i*0.38
    text(s, 0.7, y, 1.85, 0.3, lab, 12, False, INK, anchor=MSO_ANCHOR.MIDDLE, name=f"Gantt label {i+1}")
    box(s, GX + st*GS, y + 0.02, wk*GS, 0.26, "", col, None, False, 10, WHITE, name=f"Gantt bar {i+1}")
    if st + wk > 90:   # last bar runs up to the right-hand panel: label inside it
        text(s, GX + st*GS, y, wk*GS, 0.3, f"{round(wk)} wks", 11, True, WHITE, PP_ALIGN.CENTER, MSO_ANCHOR.MIDDLE, name=f"Gantt duration {i+1}")
    else:
        text(s, GX + (st + wk)*GS + 0.06, y, 0.9, 0.3, f"{round(wk)} wks", 11, False, MUTE, anchor=MSO_ANCHOR.MIDDLE, name=f"Gantt duration {i+1}")
for wk in (0, 26, 52, 78, 104):
    text(s, GX + wk*GS - 0.4, 6.05, 0.8, 0.25, str(wk), 11, False, MUTE, PP_ALIGN.CENTER, name=f"Gantt axis {wk}")
# Vermont panel (right)
VX, VS = 9.55, 3.05 / 65       # bar left edge (in), inches per month
text(s, 8.4, 1.9, 4.2, 0.3, "Vermont state buildings (US), months", 13, True, INK, name="Vermont title")
VT = {"Small": [6, 5, 5, 6, 2], "Medium": [10, 9, 9, 14, 3], "Large": [14, 15, 12, 20, 4]}
VC = ["94A3B8", "1D4ED8", "3B82F6", "60A5FA", "64748B"]
for r, (lab, seg) in enumerate(VT.items()):
    y = 2.35 + r*0.55; x = VX
    text(s, 8.4, y, 1.1, 0.4, f"{lab}, {sum(seg)}", 12, False, INK, anchor=MSO_ANCHOR.MIDDLE, name=f"Vermont label {lab}")
    for m, c in zip(seg, VC):
        box(s, x, y, m*VS - 0.02, 0.4, str(m) if m*VS >= 0.2 else "", c, None, False, 10, WHITE, True, MSO_SHAPE.RECTANGLE, name=f"Vermont {lab} segment")
        x += m*VS
text(s, 8.4, 4.05, 4.2, 0.6, "Gray: programming. Blues: schematic design, design development, construction documents. Slate: bid and award.", 11, False, MUTE, name="Vermont legend")
cm = card(s, 8.4, 4.8, 4.2, 1.3); cm.name = "CMHC card"
text(s, 8.6, 4.92, 3.8, 1.1, ["CMHC says design and development of housing takes 3 to 5 years.", "A 2025 statement with no stated method, so it is quoted, not charted."], 13, False, INK, name="CMHC text")
footer(s, "Guelph: durations are the template's working days; start weeks read off its Gantt chart (about 1 week). Phases overlap. Both schedules are planning templates for institutional buildings, not measured projects and not housing, and they disagree: about 9 months of design (Guelph) against 16 to 47 months of schematic design through construction documents (Vermont).",
       "Sources: University of Guelph 'Life of a Project' schedule; Vermont Dept. of Buildings and General Services example schedules (Jan 2022); CMHC Housing Observer (2025). Details: docs/DESIGN_PROCESS_SOURCES.md.")

# ---- 4. Federal priorities ---------------------------------------------------
ROWS = [("More homes", "Build Canada Homes launched Sept 2025 with $13 billion, part of a national effort to double housing construction. First: 4,000 factory-built homes on six federal sites."),
        ("Less construction time", "Factory-built, modular and mass-timber methods, with the 'potential to cut building timelines by up to 50%' (government estimate). Industry call for input on these methods, Feb 2026."),
        ("Supply chain", "Buy Canadian: federal contracts over $25 million prioritise Canadian steel and lumber. Steel import quotas tightened; rail freight for both to be cut 50% from spring 2026."),
        ("GHG emissions", "2035 target: 45 to 50% below 2005 levels. All new federal buildings to be net-zero, unless a life-cycle cost analysis points to net-zero-ready (Greening Government Strategy)."),
        ("Canadian jobs", "Build Canada Homes and Buy Canadian aim to build domestic supply chains and high-paying careers. Doubling the grid needs 130,000+ skilled workers by 2050."),
        ("Energy security", "Electricity strategy release (May 2026): 'supplying and controlling our own energy' is central to the mission, with electricity named the clear solution to energy security."),
        ("Electricity", "National Electricity Strategy (May 2026, in consultation): double grid capacity by 2050; natural gas stays in the mix. Retrofits for up to 1 million households (heat pumps).")]
s = new_slide("Announcements, not results. Sources: PM releases 2025-09-14 (Build Canada Homes), 2025-11-26 (steel and lumber), 2026-05-14 (National Electricity Strategy); BCH RFI 2026-02-04; ECCC 2035 target page; Greening Government Strategy. None mention district energy; the link is an argument to make in the talk.")
header(s, "What Ottawa is prioritizing for buildings and electricity",
       "Federal announcements, 2025 to 2026. None of the releases reviewed mentions district energy.")
tb = s.shapes.add_table(len(ROWS), 2, Inches(0.7), Inches(1.9), Inches(11.9), Inches(4.4)); tb.name = "Federal priorities table"
tbl = tb.table; tbl.columns[0].width = Inches(2.9); tbl.columns[1].width = Inches(9.0)
tblPr = tbl._tbl.tblPr; tblPr.set("firstRow", "0"); tblPr.set("bandRow", "0")
for i, (lab, txt) in enumerate(ROWS):
    tbl.rows[i].height = Inches(4.4/len(ROWS))
    for j, val in enumerate((lab, txt)):
        c = tbl.cell(i, j); c.fill.solid(); c.fill.fore_color.rgb = WHITE if i % 2 == 0 else CARD
        c.margin_left = Inches(0.1); c.margin_right = Inches(0.1); c.margin_top = Inches(0.03); c.margin_bottom = Inches(0.03)
        c.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = c.text_frame.paragraphs[0]; r = p.add_run(); r.text = val; r.font.name = FONT
        r.font.size = Pt(16) if j == 0 else Pt(13); r.font.bold = (j == 0); r.font.color.rgb = ORG if j == 0 else INK
footer(s, "These are announcements and stated goals, not results. Figures and the 50% timeline estimate are the government's own. No row says district energy would help; that link is for the talk to argue.",
       "Sources: Prime Minister's Office releases (2025-09-14, 2025-11-26, 2026-05-14); Build Canada Homes (Feb 2026); Environment and Climate Change Canada (2035 target); Treasury Board Secretariat (Greening Government Strategy).")

# ---- 4b. Why district energy is rarely on the drawing board --------------------
# Quotes are short and verbatim; everything else is paraphrase. Sources: ../docs/DESIGN_PROCESS_SOURCES.md sections 4 and 5.
QS = [("Industry guide, 2013", "Gas or electric is the default",
       ["Housing developers focus on building design. Gas forced air or electric baseboard are “the default options”; where district energy is not already in place it “requires a greater degree of upfront evaluation”."],
       "IDEA, Community Energy: Planning, Development and Delivery, Canadian edition (King and Bradford, 2013), p. 23"),
      ("Workshop comment, 2021", "Consider it before the drawings",
       ["One participant said district energy needs to be considered “pre-design”, before detailed architectural and mechanical designs are developed. Another said to flag it to developers early, with education for consultants, builders and trades."],
       "Hamilton Community Energy and Emissions Plan, stakeholder workshop summary, 1 Feb 2021"),
      ("Practitioner and research, 2007 and 2024", "Engineers usually come after the layout",
       ["The architect sets the layout, then the HVAC engineer designs a system to fit, with little chance to cut loads (HPAC, 2007). On two Vancouver-area housing projects, building form was chosen before any energy model existed (UBC, 2024)."],
       "HPAC Engineering (McDonell, 2007); Buildings, UBC study (2024)")]
s = new_slide("IDEA Canadian edition of Community Energy: Planning, Development and Delivery (2013), printed p. 23, section on district-energy-ready buildings. Hamilton workshop: comments are unattributed, from a 16-person stakeholder workshop. HPAC is one practitioner's opinion piece; the UBC study covers two integrated-delivery projects with high energy goals and does not measure conventional practice. The HPAC and UBC points concern energy-efficient design in general, not district energy specifically. No source measures how often district energy is considered too late.")
header(s, "District energy is rarely on the drawing board",
       "What industry guides and workshops say about when it has to enter the design")
cw, gap = 3.8, 0.3
for i, (kick, head, body, src) in enumerate(QS):
    x = 0.7 + i*(cw + gap); card(s, x, 1.95, cw, 3.55)
    text(s, x+0.3, 2.1, cw-0.6, 0.3, kick, 12, True, ORG, name=f"Quote {i+1} kicker")
    text(s, x+0.3, 2.45, cw-0.6, 0.85, head, 20, True, INK, name=f"Quote {i+1} heading")
    text(s, x+0.3, 3.3, cw-0.6, 1.5, body, 13, False, INK, name=f"Quote {i+1} text")
    text(s, x+0.3, 4.85, cw-0.6, 0.6, src, 10.5, False, MUTE, name=f"Quote {i+1} source")
text(s, 0.7, 5.65, 11.9, 0.6, "None of these counts how often district energy is considered too late. The point rests on guides, a workshop and two case studies, not a measurement.", 16, False, INK, name="Takeaway")
footer(s, "The IDEA guide is 13 years old and written by district energy advocates for planners. The Hamilton comment is one unattributed view. HPAC and UBC concern energy-efficient design in general, and UBC's two projects were integrated-delivery cases.",
       "Sources: IDEA (2013); City of Hamilton workshop summary (2021); HPAC Engineering (2007); UBC, Buildings (2024). Details: docs/DESIGN_PROCESS_SOURCES.md sections 4 and 5.")

# ---- 5. Barriers -------------------------------------------------------------
ITEMS = [("1", "Uneven financing", "A gas utility recovers pipe costs through rates spread over a huge customer base. A new thermal network must recover its capital from the few customers it serves."),
         ("2", "Rules not in place", "As of May 2025 only the BC Utilities Commission has a regulatory framework for thermal utilities. The national model code counts network heat pumps at a COP of 1.0."),
         ("3", "Nobody in charge", "No designated entity champions and coordinates a project, so one actor ends up as both developer and advocate."),
         ("4", "Limited capacity", "Municipalities hold most of the tools but have small budgets and little thermal expertise. No systematic local waste-heat mapping, so opportunities go unseen.")]
s = new_slide("Building Decarbonization Alliance and Dunsky 'Thermal Energy Networks in Canada' (2025), as summarised on our District Energy page section 03. These are the report's findings, not measurements.")
header(s, "What holds district energy back is mostly not technology",
       "Four barriers identified by industry analysts (Building Decarbonization Alliance and Dunsky, 2025)")
cw, ch_h = 5.85, 1.85
for i, (n, head, body) in enumerate(ITEMS):
    r, c = divmod(i, 2); x = 0.7 + c*(cw+0.2); y = 1.95 + r*(ch_h+0.2)
    card(s, x, y, cw, ch_h)
    text(s, x+0.3, y+0.18, 0.6, 0.55, n, 30, True, ORG, name=f"Barrier {n} number")
    text(s, x+0.95, y+0.2, cw-1.2, 0.5, head, 20, True, INK, name=f"Barrier {n} heading")
    text(s, x+0.3, y+0.85, cw-0.6, 0.95, body, 14, False, MUTE, name=f"Barrier {n} text")
footer(s, "Policy context: the federal consumer carbon price was repealed in April 2025, and Alberta and Ontario have moved to limit municipal standards above the provincial code. These are the report's findings, not a measurement; the same paper says networks are 'not inherently low carbon'.",
       "Source: Building Decarbonization Alliance and Dunsky Energy + Climate Advisors, 'Thermal Energy Networks in Canada' (2025), as summarised on our District Energy page, section 03.")

# ---- New slides: title, priorities -> district energy, placeholders for slides built elsewhere, closing --------------
def placeholder(title, sub, what, notes):
    sl = new_slide(notes); header(sl, title, sub)
    box(sl, 0.7, 2.2, 11.9, 3.6, what, fill=None, line="94A3B8", dash=True, size=20, color=MUTE, name="Placeholder")
    return sl

# Title slide (placeholders in square brackets to be replaced)
sl = new_slide("Title slide. Replace the bracketed text.")
text(sl, 0.9, 2.3, 11.5, 1.6, "District energy: how it could meet federal priorities for buildings", 40, True, INK, anchor=MSO_ANCHOR.MIDDLE, name="Title")
text(sl, 0.9, 4.0, 11.5, 0.6, "Where it fits, what holds it back, and a program to help", 22, False, MUTE, name="Subtitle")
text(sl, 0.9, 5.4, 11.5, 0.8, ["[Presenter name, organization]", "[Event or audience, date]"], 16, False, MUTE, name="Byline")

# Priorities -> district energy: OUR argument, with an honest evidence column
sl = new_slide("This slide is our argument, not a federal statement: none of the federal releases reviewed mentions district energy (see the federal priorities slide). "
               "Evidence column points to slides in this deck; 'none found' means we searched and found nothing, so do not claim it. Rows 3 and 4 are hypotheses to support or drop before presenting.")
header(sl, "Where district energy could answer a federal priority", "Our argument, not federal statements. The right column says what this deck can and cannot back up.")
rows = [("GHG emissions", "Moves building heat off gas without retrofitting each building, and can draw on biomass or waste heat.", "Gas is two-thirds of building heat; biomass CHP slide"),
        ("Energy security", "Cuts reliance on gas that now enters the Maritimes from the US; uses local fuel.", "Border crossings map; biomass CHP slide"),
        ("Electricity", "Hypothesis: heat pumps and thermal storage on a network could ease winter peaks.", "None in this deck yet"),
        ("Canadian jobs", "Hypothesis: local plant, fuel and network work stays in the community.", "Biomass CHP local-economy study"),
        ("Faster building", "No evidence found that district energy shortens construction.", "None found: the build-time slide is housing in general")]
hx = [0.7, 3.2, 8.9]; hw = [2.3, 5.5, 3.7]
for x_, w_, t_ in zip(hx, hw, ("Federal priority", "How district energy could respond (our argument)", "What this deck can show")):
    text(sl, x_, 2.0, w_, 0.4, t_, 14, True, MUTE, name="Column head")
for i, (a_, b_, c_) in enumerate(rows):
    y_ = 2.5 + i * 0.76
    ln = sl.shapes.add_connector(1, Inches(0.7), Inches(y_ - 0.06), Inches(12.6), Inches(y_ - 0.06)); ln.line.color.rgb = GREY; ln.line.width = Pt(1)
    text(sl, hx[0], y_, hw[0], 0.65, a_, 16, True, ORG, name="Priority")
    text(sl, hx[1], y_, hw[1], 0.65, b_, 14, False, INK, name="Response")
    text(sl, hx[2], y_, hw[2], 0.65, c_, 13, False, MUTE, name="Evidence")
footer(sl, "Priorities come from the federal announcements slide. Rows marked hypothesis, and the 'none found' row, are not supported by this deck.",
       "Source: federal announcements 2025 to 2026 (see that slide); responses are our argument.")

placeholder("[TochLight: biomass CHP, local economy and US gas reliance]", "Slide to be added from the other deck",
            "Slide to be added by Simon (TochLight study)", "Placeholder: Simon builds this slide. Check the study's reuse terms before embedding.")
placeholder("[FCM Green Municipal Fund: district energy projects]", "Slide to be added from the other deck",
            "Slide to be added by Simon (FCM GMF projects)", "Placeholder: Simon builds this slide. Check GMF data terms before embedding.")
placeholder("[Proposed program]", "Section to be written by Simon", "Program proposal (Simon)", "Placeholder: the program part is written by Simon.")
placeholder("[Closing: the ask]", "One slide, one request", "Closing ask (Simon)", "Placeholder: the closing request. One sentence, then contact details.")

# ---- Final order (found by title prefix, so a missing or renamed slide fails loudly) -------------
ORDER = ["District energy: how it could", "Gas still supplies", "Most crossings export", "What Ottawa is prioritizing", "Where district energy could answer",
         "[TochLight", "A few percent in Canada", "[FCM Green", "What holds district energy back", "District energy is rarely",
         "Before anyone builds", "How long design takes", "New homes take", "[Proposed program]", "[Closing"]
def title_of(sl):
    return next(sh.text_frame.text for sh in sl.shapes if sh.name == "Title")
by = {}
for sl in prs.slides:
    t = title_of(sl); hits = [k for k in ORDER if t.startswith(k)]
    assert len(hits) == 1, (t, hits); by[hits[0]] = sl
assert set(by) == set(ORDER), set(ORDER) - set(by)
lst = prs.slides._sldIdLst; ids = {id(sl): el for sl, el in zip(prs.slides, list(lst))}
els = [ids[id(by[k])] for k in ORDER]
for el in list(lst): lst.remove(el)
for el in els: lst.append(el)
prs.save("district_energy_deck_editable.pptx"); print("saved", len(prs.slides))
