"""Build the district energy deck as a fully editable PowerPoint (native text boxes, tables and charts; no pictures).
Inputs: numbers copied from the slide scripts in this folder (sources in each script's docstring) and build_time_data.json
(annual CMHC averages written from ../construction_json/ctime/ca.json). Output: district_energy_deck_editable.pptx. Scratch."""
import json
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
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

prs.save("district_energy_deck_editable.pptx"); print("saved", len(prs.slides))
