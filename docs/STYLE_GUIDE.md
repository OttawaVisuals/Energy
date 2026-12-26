# Style guide: icons, share images and page chrome

## Colours and artwork

- Palette: navy `#0B2545`, teal `#009D9D`, amber `#E8A124`, on white.
- Tool artwork is in `assets/icons/`, with small web versions (512×216) in `assets/icons/web/`.
- Artwork is conceptual. Shapes in it never encode real values.
- Construction Length, Cost of Peak, New Heat Pumps and Homes per Power Plant have no artwork of their own. Their
  share image shows the tab icon enlarged.

## Tab icons and share images

- Every page has a simple SVG tab icon and a 32 px PNG in `assets/favicons/`.
- Every page has a 1200×630 share image, `assets/og/<page>-v2.png`.

```text
python Python/build_brand_assets.py path/to/preview-sheet.jpg
python Python/build_brand_assets.py --only quiz,coldcall path/to/preview-sheet.jpg
```

The script also updates the Open Graph, Twitter and favicon tags in the pages. It needs
Pillow, Node.js and Sharp; set `NODE_EXE` and `NODE_PATH` if they are not on the usual paths.
Sharing sites can keep an old image for a while after a change.

## Shared page layer

- `assets/site-theme.css`: header, view switch, and light, dark and colour-blind themes.
- `assets/visual-polish.css` and `.js`: title artwork, legends, tooltips, download buttons,
  keyboard focus and scrolling tables. Loaded after each page's own styles.
- `Python/build_visual_polish.py` rebuilds the small web artwork and its markup.
- Chart colours belong to each tool.

## Rules for layouts

- No page scrolls sideways at 320 px or wider. Wide tables and diagrams scroll inside their own box.
- On phones, charts are drawn at screen width with fewer axis labels, not shrunk.
- Two charts sit side by side only when each stays readable.

## Geothermal map

The map's HTML is generated and ignored on `main`. Put any header or tag change in
`Geothermal/scripts/map_template.html` as well, or the next map build will drop it.
