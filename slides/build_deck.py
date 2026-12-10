"""Assemble the district energy slide PNGs into one 16:9 PowerPoint deck (one full-bleed image per slide, source notes in speaker notes).
Inputs: the five *_slide.png / build_time_canada.png files in this folder. Output: district_energy_deck.pptx. Scratch."""
from pptx import Presentation
from pptx.util import Inches
SLIDES = [
 ("heating_fuel_slide.png", "Space heating by fuel, residential + commercial/institutional, 2000 vs 2023. Source: NRCan CEUD 2023 tables res 7 and com 37; combined shares are our sums. District steam is 0.7 PJ in 2023."),
 ("district_energy_countries_slide.png", "Each country's own metric, not directly comparable. Canada: CEEDC District Energy Report 2023 (3.1% of building heat energy for apartment/commercial/institutional only, which CEEDC says understates; 1.4% of floor area; 3,222+ buildings, reported by 92 of 238 systems). Denmark and Sweden: RAP, DBDH, Stockholm Environment Institute, as on our District Energy page (checked 2026-09-04)."),
 ("build_time_canada.png", "CMHC Starts and Completions Survey via HMIP, Census Metropolitan Areas only. Single-detached 4.4 to 9.2 months (2.1x); all home types 6.8 to 18.8 months (2.8x). 1992-93 not published. The data show the trend only; nothing here shows district energy shortens construction."),
 ("federal_priorities_slide.png", "Announcements, not results. Sources: PM releases 2025-09-14 (Build Canada Homes), 2025-11-26 (steel and lumber), 2026-05-14 (National Electricity Strategy); BCH RFI 2026-02-04; ECCC 2035 target page; Greening Government Strategy. None mention district energy; the link is an argument to make in the talk."),
 ("district_energy_barriers_slide.png", "Building Decarbonization Alliance and Dunsky 'Thermal Energy Networks in Canada' (2025), as summarised on our District Energy page section 03. These are the report's findings, not measurements."),
]
prs = Presentation(); prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
for png, note in SLIDES:
    s = prs.slides.add_slide(prs.slide_layouts[6])
    pic = s.shapes.add_picture(png, 0, 0, width=prs.slide_width, height=prs.slide_height)
    pic._element.nvPicPr.cNvPr.set("descr", note.split(".")[0])
    s.notes_slide.notes_text_frame.text = note
prs.save("district_energy_deck.pptx"); print("saved", len(SLIDES))
