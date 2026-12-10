#!/usr/bin/env python3
"""build_ers_vs_neep.py - ERS-installed heat pumps vs the NEEP ccASHP list.

QUESTION
    Of the heat pumps NEEP lists, which ones show up in the EnerGuide (ERS)
    retrofit data, and how does what is really installed compare with what is
    listed? Joined on the AHRI certified reference number.

INPUTS
    1. NEEP ccASHP export (.xlsx), sheet "HP Report" (argument; default is the
       July 2026 export in HeatPump/data/raw/neep/). Parsed with the loader in
       Python/neep_review.py, so headers are matched by name.
    2. ../data/interim/hp_units_joined.csv   ERS side, one row per AHRI unit:
         k AHRI number | w ERS appearances | cm capacity maintenance
         cop COP @ 5F  | c47 rated capacity @47F (BTU/h)
       REPRODUCIBILITY GAP (METHODOLOGY.md): this file is rebuilt by
       build_hp_units_joined.py but was not re-verified for this script.
    3. ../data/interim/hp_buckets.csv        brand / model labels (optional)

OUTPUT   (default folder: C:/Energy/private/ers_vs_neep, git-excluded)
    ers_vs_neep.html        self-contained SVG scatter + count tables (no CDN)
    ers_vs_neep_summary.json  every count quoted on the page
    ers_not_in_neep.csv     ERS units whose AHRI number is not in the NEEP list
    neep_never_in_ers.csv   Active NEEP certificates with no ERS appearance

METHOD (two sentences)
    Grey dots = distinct performance points of Active NEEP certificates (many
    certificates share one point: same outdoor unit, different indoor coils).
    Coloured bubbles = ERS-installed units, area proportional to appearances.

HONESTY RAILS
    - A point needs cm, COP @5F and capacity @47F; rows without are COUNTED as
      dropped, never silently removed.
    - cm on the NEEP side is the NEEP "capacity maintenance rated 5F" column if
      present, else rated capacity @5F / @47F. Units (kW vs BTU/h; percent vs
      fraction) are auto-detected and printed - check them.
    - ERS counts are appearances in retrofit records, not units sold.
    - A NEEP certificate can be Active or Archived: both are matched, the
      scatter background is Active only.

LICENCE - READ BEFORE SHARING
    NEEP: "NOT for commercial use... confirm permission at ccASHP@NEEP.org".
    Outputs contain NEEP rows: keep INTERNAL, do not commit, do not publish.

USAGE
    python build_ers_vs_neep.py
    python build_ers_vs_neep.py "C:\\path\\neep_export.xlsx" --out some_folder
"""
import argparse
import html
import json
import sys
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "Python"))
from neep_review import ahri_key, find_col, load_sheet, num  # noqa: E402

INTERIM = HERE.parent / "data" / "interim"
DEFAULT_XLSX = HERE.parent / "data" / "raw" / "neep" / "neep_air_source_heat_pump_2026-07-10.xlsx"
DEFAULT_OUT = HERE.parent.parent / "private" / "ers_vs_neep"

KW_TO_BTUH = 3412.14
CAP_BANDS = [("<18k", 0, 18000), ("18-24k", 18000, 24000), ("24-30k", 24000, 30000),
             ("30-36k", 30000, 36000), ("36-48k", 36000, 48000), (">=48k", 48000, 10**9)]
COP_BANDS = [("<=1.80 (NEEP floor)", -1, 1.8000001), ("1.80-2.20", 1.8000001, 2.2),
             ("2.20-2.60", 2.2, 2.6), (">2.60", 2.6, 99)]
X_MIN, X_MAX, Y_MIN, Y_MAX = 0.15, 1.35, 0.5, 3.5
W, H = 1000, 640
PL, PR, PT, PB = 70, 20, 20, 56


def band_idx(v, bands):
    for i, (_l, lo, hi) in enumerate(bands):
        if lo <= v < hi:
            return i
    return len(bands) - 1


def load_neep(xlsx):
    df = load_sheet(xlsx, "HP Report")
    c = {
        "status": find_col(df, "status"), "brand": find_col(df, "brand name"),
        "ahri": find_col(df, "ahri certified reference number", exclude=("old",)),
        "out": find_col(df, "outdoor unit model"),
        "cap47": find_col(df, "rated capacity 47"), "cap5": find_col(df, "rated capacity 5"),
        "cop5": find_col(df, "cop rated 5"),
        "cm5": find_col(df, "capacity maintenance", "rated 5"),
    }
    miss = [k for k in ("status", "ahri", "cap47", "cop5") if not c[k]]
    if miss:
        sys.exit(f"NEEP columns not found: {miss}\nSeen: {list(df.columns)}")
    n = pd.DataFrame({
        "ahri": ahri_key(df[c["ahri"]]),
        "status": df[c["status"]].fillna("").astype(str).str.strip().str.lower(),
        "brand": df[c["brand"]].fillna("").astype(str).str.strip() if c["brand"] else "",
        "model": df[c["out"]].fillna("").astype(str).str.strip() if c["out"] else "",
        "cap47": num(df[c["cap47"]]), "cop5": num(df[c["cop5"]]),
    })
    cap5 = num(df[c["cap5"]]) if c["cap5"] else pd.Series(np.nan, index=df.index)
    cm = num(df[c["cm5"]]) if c["cm5"] else pd.Series(np.nan, index=df.index)
    units = []
    if n["cap47"].median() < 200:        # kW, not BTU/h
        n["cap47"] *= KW_TO_BTUH
        cap5 = cap5 * KW_TO_BTUH
        units.append("capacity read as kW -> BTU/h")
    if cm.notna().any() and cm.median() > 3:   # percent, not fraction
        cm = cm / 100
        units.append("capacity maintenance read as percent -> fraction")
    cm_src = "NEEP capacity-maintenance column" if cm.notna().any() else "cap@5F / cap@47F"
    n["cm"] = cm.where(cm.notna(), cap5 / n["cap47"])
    print("  NEEP units check:", units or "capacity in BTU/h, maintenance as fraction",
          "| cm source:", cm_src)
    print(f"  NEEP median cap47 {n['cap47'].median():,.0f} BTU/h, cm {n['cm'].median():.2f}, "
          f"cop5 {n['cop5'].median():.2f}")
    return n, cm_src, units


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("xlsx", nargs="?", type=Path, default=DEFAULT_XLSX)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)

    print(f"Reading {a.xlsx} (large file, can take a few minutes)...")
    neep, cm_src, unit_notes = load_neep(a.xlsx)
    ers = pd.read_csv(INTERIM / "hp_units_joined.csv")
    ers["ahri"] = ers["k"].astype(str).str.replace(r"\.0$", "", regex=True)
    try:
        b = pd.read_csv(INTERIM / "hp_buckets.csv")[["k", "brand", "model"]].drop_duplicates("k")
        ers = ers.merge(b, on="k", how="left")
    except Exception:
        ers["brand"], ers["model"] = None, None

    # ---- join ------------------------------------------------------------
    neep_ids = set(neep["ahri"]) - {""}
    # The July 2026 export labels every row "Live"; newer exports use "Active"
    # (and "Archived"). Both mean currently listed.
    active = neep[neep["status"].isin(["active", "live"])]
    active_ids = set(active["ahri"]) - {""}
    ers["in_neep"] = ers["ahri"].isin(neep_ids)
    ers["in_active"] = ers["ahri"].isin(active_ids)
    app_total = int(ers["w"].sum())

    s = {
        "generated": str(date.today()), "neep_file": a.xlsx.name, "cm_source": cm_src,
        "unit_notes": unit_notes,
        "neep_status_values": {str(k): int(v) for k, v in neep["status"].value_counts().items()},
        "neep_certificates": int(len(neep)), "neep_active": int(len(active)),
        "neep_active_distinct_ahri": len(active_ids),
        "ers_units": int(len(ers)), "ers_appearances": app_total,
        "ers_units_in_neep": int(ers["in_neep"].sum()),
        "ers_app_in_neep": int(ers.loc[ers["in_neep"], "w"].sum()),
        "ers_units_in_neep_active": int(ers["in_active"].sum()),
        "ers_app_in_neep_active": int(ers.loc[ers["in_active"], "w"].sum()),
    }
    s["ers_app_in_neep_pct"] = round(100 * s["ers_app_in_neep"] / app_total, 1)
    s["ers_app_in_neep_active_pct"] = round(100 * s["ers_app_in_neep_active"] / app_total, 1)
    seen = set(ers.loc[ers["w"] > 0, "ahri"])
    never = active[~active["ahri"].isin(seen)]
    s["neep_active_seen_in_ers"] = int(active["ahri"].isin(seen).sum())
    s["neep_active_never_in_ers"] = int(len(never))
    s["neep_active_seen_pct"] = round(100 * s["neep_active_seen_in_ers"] / max(len(active), 1), 1)

    ers[~ers["in_neep"]].sort_values("w", ascending=False)[
        ["k", "w", "brand", "model", "cm", "cop", "c47"]].to_csv(
        a.out / "ers_not_in_neep.csv", index=False, encoding="utf-8-sig")
    never[["ahri", "brand", "model", "cap47", "cm", "cop5"]].to_csv(
        a.out / "neep_never_in_ers.csv", index=False, encoding="utf-8-sig")

    # ---- plottable sets (gate counted, not silent) ------------------------
    need = ["cm", "cop5", "cap47"]
    act_ok = active.dropna(subset=need)
    s["neep_active_plot_dropped"] = int(len(active) - len(act_ok))
    bg = (act_ok.assign(cm=act_ok["cm"].round(2), cop5=act_ok["cop5"].round(2),
                        cap47=act_ok["cap47"].round(-2))
          .groupby(["cm", "cop5", "cap47"]).size().reset_index(name="n"))
    s["neep_active_distinct_points"] = int(len(bg))

    e_ok = ers.dropna(subset=["cm", "cop", "c47"])
    s["ers_plot_dropped_units"] = int(len(ers) - len(e_ok))
    s["ers_plot_dropped_app"] = int(ers["w"].sum() - e_ok["w"].sum())

    # ---- comparison tables: share of listed vs share of installed ----------
    def share_table(bands, neep_vals, ers_vals):
        nb = neep_vals.apply(lambda v: band_idx(v, bands))
        eb = ers_vals.apply(lambda v: band_idx(v, bands))
        rows = []
        for i, (lab, _lo, _hi) in enumerate(bands):
            nn = int((nb == i).sum())
            ew = int(e_ok.loc[eb[eb == i].index, "w"].sum())
            rows.append({"band": lab, "listed_certs": nn,
                         "listed_pct": round(100 * nn / max(len(nb), 1), 1),
                         "ers_app": ew,
                         "ers_pct": round(100 * ew / max(int(e_ok["w"].sum()), 1), 1)})
        return rows

    s["by_capacity"] = share_table(CAP_BANDS, act_ok["cap47"], e_ok["c47"])
    s["by_cop5"] = share_table(COP_BANDS, act_ok["cop5"], e_ok["cop"])
    (a.out / "ers_vs_neep_summary.json").write_text(json.dumps(s, indent=2), encoding="utf-8")

    # ---- SVG scatter --------------------------------------------------------
    pw, ph = W - PL - PR, H - PT - PB

    def sx(v):
        return PL + (min(max(v, X_MIN), X_MAX) - X_MIN) / (X_MAX - X_MIN) * pw

    def sy(v):
        return PT + (1 - (min(max(v, Y_MIN), Y_MAX) - Y_MIN) / (Y_MAX - Y_MIN)) * ph

    svg = [f'<svg viewBox="0 0 {W} {H}" width="100%" role="img" '
           f'aria-label="ERS-installed vs NEEP-listed heat pumps">']
    for v in np.arange(0.2, 1.31, 0.1):
        svg.append(f'<line x1="{sx(v):.1f}" x2="{sx(v):.1f}" y1="{PT}" y2="{PT+ph}" class="g"/>'
                   f'<text x="{sx(v):.1f}" y="{H-36}" class="t" text-anchor="middle">{v:.1f}</text>')
    for v in np.arange(0.5, 3.51, 0.5):
        svg.append(f'<line x1="{PL}" x2="{PL+pw}" y1="{sy(v):.1f}" y2="{sy(v):.1f}" class="g"/>'
                   f'<text x="{PL-8}" y="{sy(v)+4:.1f}" class="t" text-anchor="end">{v:.1f}</text>')
    svg.append(f'<text x="{PL+pw/2}" y="{H-8}" class="t" text-anchor="middle">'
               f'Capacity maintenance (capacity at 5 F / rated at 47 F)</text>')
    svg.append(f'<text transform="translate(16,{PT+ph/2}) rotate(-90)" class="t" '
               f'text-anchor="middle">COP at 5 F</text>')
    for r in bg.itertuples():
        svg.append(f'<circle cx="{sx(r.cm):.1f}" cy="{sy(r.cop5):.1f}" r="2.2" class="bg">'
                   f'<title>NEEP Active: {r.n} certificate(s), COP5 {r.cop5}, cm {r.cm}, '
                   f'{int(r.cap47):,} BTU/h</title></circle>')
    max_w = max(e_ok["w"].max(), 1)
    for r in e_ok.sort_values("w", ascending=False).itertuples():
        rad = 2.5 + 30 * np.sqrt(r.w / max_w)
        name = " ".join(str(x) for x in (r.brand, r.model) if isinstance(x, str)) or f"AHRI {r.k}"
        cls = "ers" if r.in_active else ("ersx" if r.in_neep else "ers0")
        svg.append(f'<circle cx="{sx(r.cm):.1f}" cy="{sy(r.cop):.1f}" r="{rad:.1f}" class="{cls}">'
                   f'<title>{html.escape(name)} | ERS appearances {int(r.w):,} | COP5 {r.cop:.2f} '
                   f'| cm {r.cm:.2f} | {int(r.c47):,} BTU/h | '
                   f'{"in NEEP Active" if r.in_active else ("in NEEP (archived)" if r.in_neep else "NOT in NEEP")}'
                   f'</title></circle>')
    svg.append("</svg>")

    def table(rows, head):
        t = [f"<table><tr><th>{head}</th><th>Listed certificates</th><th>% of listed</th>"
             f"<th>ERS appearances</th><th>% of installed</th></tr>"]
        for r in rows:
            t.append(f"<tr><td>{html.escape(r['band'])}</td><td>{r['listed_certs']:,}</td>"
                     f"<td>{r['listed_pct']}%</td><td>{r['ers_app']:,}</td><td>{r['ers_pct']}%</td></tr>")
        return "".join(t) + "</table>"

    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ERS installed vs NEEP listed</title>
<style>
:root{{--bg:#fff;--fg:#1c1f24;--mut:#667;--grid:#e3e6ea;--bgdot:#b7bcc4;--ers:#d1495b;--ersx:#e8a33c;--ers0:#222}}
@media(prefers-color-scheme:dark){{:root{{--bg:#15181c;--fg:#e8eaed;--mut:#9aa;--grid:#2a2f36;--bgdot:#566;--ers:#ff6b7d;--ersx:#f0b45a;--ers0:#fff}}}}
body{{background:var(--bg);color:var(--fg);font:15px/1.5 system-ui,sans-serif;max-width:1040px;margin:0 auto;padding:16px}}
.g{{stroke:var(--grid)}} .t{{fill:var(--mut);font-size:12px}}
.bg{{fill:var(--bgdot);opacity:.55}} .ers{{fill:var(--ers);fill-opacity:.55;stroke:var(--ers)}}
.ersx{{fill:var(--ersx);fill-opacity:.55;stroke:var(--ersx)}} .ers0{{fill:none;stroke:var(--ers0);stroke-width:2}}
table{{border-collapse:collapse;margin:8px 0 20px;width:100%}} td,th{{border-bottom:1px solid var(--grid);padding:4px 8px;text-align:right}}
td:first-child,th:first-child{{text-align:left}} .warn{{border-left:4px solid var(--ersx);padding:6px 12px;color:var(--mut)}}
</style></head><body>
<h1>ERS-installed heat pumps vs the NEEP list</h1>
<p class="warn"><b>Internal.</b> Contains NEEP rows (NEEP: not for commercial use; permission via ccASHP@NEEP.org). Do not publish. Built {s['generated']} from {html.escape(s['neep_file'])}.</p>
<h2>Join result</h2>
<ul>
<li>ERS: {s['ers_units']:,} AHRI units, {s['ers_appearances']:,} appearances (appearances, not units sold).</li>
<li><b>{s['ers_app_in_neep_pct']}%</b> of ERS appearances ({s['ers_units_in_neep']:,} units) match a NEEP certificate; <b>{s['ers_app_in_neep_active_pct']}%</b> match an Active one.</li>
<li>NEEP Active: {s['neep_active']:,} certificates; <b>{s['neep_active_seen_pct']}%</b> ({s['neep_active_seen_in_ers']:,}) appear in ERS, {s['neep_active_never_in_ers']:,} never do.</li>
</ul>
<h2>Where they sit</h2>
<p>Grey = distinct performance points of NEEP Active listings ({s['neep_active_distinct_points']:,} points). Red = ERS units in NEEP Active, orange = in NEEP archived only, black ring = not in NEEP. Area = ERS appearances. Hover for details.</p>
{''.join(svg)}
<p class="warn">Dropped from the plot (missing cm, COP at 5 F or capacity): {s['neep_active_plot_dropped']:,} NEEP Active certificates; {s['ers_plot_dropped_units']:,} ERS units ({s['ers_plot_dropped_app']:,} appearances). NEEP cm source: {html.escape(cm_src)}. ERS COP and cm come from AHRI-linked fields, NEEP from its own columns; differences are not reconciled here.</p>
<h2>Listed vs installed, by capacity at 47 F (BTU/h)</h2>{table(s['by_capacity'], 'Band')}
<h2>Listed vs installed, by COP at 5 F</h2>{table(s['by_cop5'], 'Band')}
<h2>Limits</h2>
<ul><li>Certificates are not models: many share one outdoor unit, so "% of listed" over-weights models sold with many indoor coils.</li>
<li>ERS appearances reflect retrofit records, not market sales, and only AHRI-numbered units.</li>
<li>Join is by AHRI number only; no fuzzy matching.</li></ul>
</body></html>"""
    (a.out / "ers_vs_neep.html").write_text(page, encoding="utf-8")

    print(json.dumps({k: v for k, v in s.items() if not isinstance(v, list)}, indent=1))
    print(f"\nWrote {a.out}")


if __name__ == "__main__":
    main()
