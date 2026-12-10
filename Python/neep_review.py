#!/usr/bin/env python3
"""neep_review.py - internal review of the NEEP ccASHP product list.

PURPOSE
    1. What heat pumps are listed, and how do they perform (HP Report tab)?
    2. Which listings are duplicates? Three categories, defined below.

INPUT
    The NEEP ccASHP Product List export (.xlsx), sheet "HP Report" by default.
    Columns are found by HEADER NAME (not position), so a newer export that
    adds or reorders columns still works. Footnote marks and extra whitespace
    in headers are ignored.

OUTPUT  (folder: --out, default "<xlsx folder>/neep_review_out")
    neep_review.xlsx            THE PRESENTATION FILE: KPIs, performance
                                   distributions + COP5F scatter (duplicates
                                   collapsed to one entry per group), duplicates,
                                   and a manual "source manufacturer" sheet
    neep_review.html            one self-contained internal summary page
    hp_report_clean.csv         the parsed sheet with normalised column names
    brand_summary.csv           per-brand counts and performance medians
    dupA_repeated_ahri.csv      A: rows sharing an AHRI number, with verdict
    dupB_open_rebadging.csv     B: rows of models sold under 2+ brands, with verdict
    dupB_groups.csv             B: one line per model (verdict, brands)
    dupC_hidden_rebadging.csv   C: units with identical performance, different
                                   brands AND model numbers
    dupC_groups.csv             C: one line per identical-performance group

THE UNIT, AND WHY
    One row = one AHRI certificate = one matched system (outdoor + indoor
    coil/furnace). A July 2026 export had ~180,000 certificates for ~7,700
    outdoor models, and model strings contain wildcards (e.g. N5H9V24*K*AAA*),
    so a naive "same model, different AHRI number" test flags nearly every row.
    The checks below are built to avoid that.

PERFORMANCE FINGERPRINT
    Rated capacity and COP at 47F, 17F, 5F (when given), max capacity at 47F
    and 17F, and the lowest cataloged temperature, rounded to 2 decimals.
    A row needs at least 6 of those values filled in to get a fingerprint;
    rows without one are reported as "no data", never silently dropped.

DUPLICATE CATEGORIES
    A. REPEATED AHRI NUMBER. The same AHRI number on 2+ rows. Verdict:
         consistent   same fingerprint on every row (harmless repeat)
         conflicting  different numbers under one certificate (data error)
         incomplete   some rows have a fingerprint and some do not
         no data      none have one
    B. OPEN REBADGING. The same outdoor model + indoor model strings under 2+
       brand names (the shared model number is visible). Verdict compares the
       performance across the brands:
         confirmed    every brand has the identical set of performance values
         partial      some brands share values, not all
         mismatch     same model number, no performance values in common
         no data      fewer than 2 brands have a fingerprint
    C. HIDDEN REBADGING. Different brands AND different model numbers AND
       different AHRI numbers, yet the identical fingerprint. Model numbers
       already counted in B are excluded. Each group is flagged cross_owner
       when the brands also have different brand owners (parent companies);
       same-owner groups are usually brand variants, not hidden sourcing.
       Ductless and ducted are labelled separately: ducted performance depends
       on the indoor coil, so ductless matches are the strongest evidence.
       Identical fingerprints are a CANDIDATE signal (shared OEM factory),
       not proof.

SOURCE MANUFACTURER (case by case, per duplicate group - NOT per brand)
    A brand can build some models and rebadge others, and resellers may sell
    several factories' products. So each B model and each C group is judged
    on its own. ASSUMPTION: the companies in ANCHORS (Midea, Gree, Daikin,
    Mitsubishi) are real manufacturers, matched on brand name OR brand owner.
      anchored          exactly one anchor in the group -> it is the source
      multiple anchors  2+ anchors -> flagged, left for a manual decision
      unanchored        none -> unknown, left for a manual decision
    The workbook sheet "Source by group" holds the rule result plus a manual
    override column; "Duplicates" rolls up by final source with formulas.
    The data cannot confirm who built what: the rule is an assumption.

LICENCE - READ BEFORE SHARING
    The NEEP export says: "NOT for commercial use... confirm permission at
    ccASHP@NEEP.org". Outputs contain NEEP rows. Keep them INTERNAL: do not
    commit them, do not publish them. Only aggregate counts may be quoted
    once permission is confirmed.

USAGE
    pip install pandas openpyxl
    python neep_review.py "C:\\path\\to\\neep_export.xlsx"
    python neep_review.py export.xlsx --out review --sheet "HP Report"

Authored 2026-11-30 (v2: three-category duplicate scheme). No network access.
"""
import argparse
import html
import re
import sys
from collections import Counter
from datetime import date
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd

BANNER_KEY = "date added to list"  # first header cell, used to find the header row
MIN_FP_VALUES = 6                  # numbers needed for a performance fingerprint

# Companies ASSUMED to be real manufacturers. Each is matched (whole word,
# case-insensitive) against BOTH the brand name and the brand owner of every
# brand in a duplicate group. Edit or extend freely, e.g. add "TOSOT" to Gree.
# Note: "MITSUBISHI" also matches Mitsubishi Heavy Industries; split the entry
# (e.g. "Mitsubishi Electric": ["MITSUBISHI ELECTRIC"]) if that matters.
ANCHORS = {
    "Midea": ["MIDEA"],
    "Gree": ["GREE"],
    "Daikin": ["DAIKIN"],
    "Mitsubishi": ["MITSUBISHI"],
}
ANCHOR_RX = {name: re.compile(r"\b(?:" + "|".join(p) + r")\b", re.I)
             for name, p in ANCHORS.items()}


def anchor_hits(brands, owners):
    """{anchor: [how it matched]} for one duplicate group."""
    hits = {}
    for name, rx in ANCHOR_RX.items():
        via = ([f"brand {b}" for b in brands if rx.search(b)]
               + [f"owner {o}" for o in owners if rx.search(o)])
        if via:
            hits[name] = via
    return hits


# ----------------------------------------------------------------- loading
def norm_header(s):
    """Lowercase, drop footnote marks and degree signs, collapse spaces."""
    s = str(s).replace("\u207a", "").replace("\u00b0", "")
    return re.sub(r"\s+", " ", s).strip().lower()


def load_sheet(path, sheet):
    from openpyxl import load_workbook

    wb = load_workbook(path, read_only=True, data_only=True)
    if sheet not in wb.sheetnames:
        sys.exit(f"Sheet '{sheet}' not found. Sheets: {wb.sheetnames}")
    ws = wb[sheet]
    header, rows = None, []
    for r in ws.iter_rows(values_only=True):
        if header is None:
            if r and r[0] is not None and norm_header(r[0]) == BANNER_KEY:
                header = [norm_header(c) if c is not None else "" for c in r]
            continue
        if r and any(c is not None for c in r):
            rows.append(r)
    if header is None:
        sys.exit("Header row ('Date Added to List') not found.")
    keep = [i for i, h in enumerate(header) if h]
    return pd.DataFrame([[r[i] if i < len(r) else None for i in keep] for r in rows],
                        columns=[header[i] for i in keep])


def find_col(df, *needles, exclude=()):
    """First column whose normalised name contains all needles and none of exclude."""
    for c in df.columns:
        if all(n in c for n in needles) and not any(x in c for x in exclude):
            return c
    return None


def num(s):
    return pd.to_numeric(s.astype(str).str.replace("%", "", regex=False)
                         .str.replace(",", "", regex=False), errors="coerce")


def key_text(s):
    return s.fillna("").astype(str).str.upper().str.replace(r"\s+", "", regex=True)


def ahri_key(s):
    """AHRI numbers arrive as int, float ('213316029.0') or text."""
    return s.fillna("").astype(str).str.strip().str.replace(r"\.0$", "", regex=True)


# ------------------------------------------------------------------ checks
def make_fingerprint(df, c):
    keys = ("cap47", "cop47", "cap17", "cop17", "max47", "max17", "cap5", "cop5", "lct")
    cols = [c[k] for k in keys if c.get(k)]
    fp = df[cols].apply(num)
    ok = fp.notna().sum(axis=1) >= MIN_FP_VALUES
    # fillna first: pandas 3 keeps NaN as NaN through astype(str), which breaks join
    key = fp.round(2).fillna(-1).astype(str).apply("|".join, axis=1)
    return key.where(ok, "")


def check_a(df):
    """Repeated AHRI number -> rows + verdict per AHRI number."""
    d = df[(df["_ahri"] != "") & df["_ahri"].duplicated(keep=False)].copy()

    def verdict(s):
        vals = set(s)
        if vals == {""}:
            return "no data"
        if "" in vals:
            return "incomplete"
        return "consistent" if len(vals) == 1 else "conflicting"

    v = d.groupby("_ahri")["_fp"].agg(verdict)
    d["_verdict"] = d["_ahri"].map(v)
    d = d.sort_values(["_verdict", "_ahri"])
    return d, v


def check_b(df, out_col, in_col):
    """Open rebadging: same outdoor+indoor model string under 2+ brands."""
    cand = df[df["_out_model"] != ""].copy()
    cand["_k"] = cand["_out_model"] + "|" + cand["_in_model"]
    nb = cand.groupby("_k")["_brand"].nunique()
    open_keys = set(nb[nb > 1].index)
    sub = cand[cand["_k"].isin(open_keys)].copy()
    groups = []
    for k, g in sub.groupby("_k"):
        sets = {b: {x for x in gg["_fp"] if x} for b, gg in g.groupby("_brand")}
        with_data = {b: s for b, s in sets.items() if s}
        if len(with_data) < 2:
            verdict = "no data"
        elif len({frozenset(s) for s in with_data.values()}) == 1:
            verdict = "confirmed"
        elif any(a & b for a, b in combinations(with_data.values(), 2)):
            verdict = "partial"
        else:
            verdict = "mismatch"
        groups.append({"_k": k, "outdoor_model": str(g[out_col].iloc[0]),
                       "indoor_model": str(g[in_col].iloc[0]) if in_col else "",
                       "_verdict": verdict,
                       "n_brands": len(sets), "n_owners": g["_owner"].nunique(),
                       "n_rows": len(g),
                       "brands": "; ".join(sorted(sets)), "_blist": sorted(sets),
                       "_olist": sorted(set(g["_owner"]))})
    gdf = pd.DataFrame(groups, columns=["_k", "outdoor_model", "indoor_model", "_verdict",
                                        "n_brands", "n_owners", "n_rows", "brands", "_blist",
                                        "_olist"])
    sub["_verdict"] = sub["_k"].map(gdf.set_index("_k")["_verdict"]) if len(gdf) else ""
    return sub.sort_values(["_verdict", "_k"]), gdf, open_keys


def check_c(df, open_keys):
    """Hidden rebadging: identical fingerprint, different brands AND model numbers."""
    d = df[(df["_fp"] != "") & (df["_out_model"] != "")].copy()
    d["_k"] = d["_out_model"] + "|" + d["_in_model"]
    d = d[~d["_k"].isin(open_keys)]
    # collapse certificates to one unit per brand + model pair + fingerprint
    units = d.drop_duplicates(["_brand", "_out_model", "_in_model", "_fp"]).copy()
    g = units.groupby("_fp")
    nb = g["_brand"].nunique()
    nm = g["_out_model"].nunique()
    flag = nb[(nb > 1) & (nm.reindex(nb.index) > 1)].index
    u = units[units["_fp"].isin(flag)].copy()
    if u.empty:
        return u, pd.DataFrame(columns=["group", "n_brands", "n_owners", "n_models",
                                        "class", "models", "brands", "_blist", "_olist",
                                        "cross_owner"])
    u["_group"] = u["_fp"].factorize()[0] + 1
    gg = u.groupby("_fp")
    gdf = pd.DataFrame({
        "group": gg["_group"].first(),
        "n_brands": gg["_brand"].nunique(),
        "n_owners": gg["_owner"].nunique(),
        "n_models": gg["_out_model"].nunique(),
        "class": gg["_ductless"].agg(lambda s: "ductless" if s.all()
                                     else ("ducted" if not s.any() else "mixed")),
        "models": gg["_out_model"].agg(lambda s: "; ".join(sorted(set(s))[:5])),
        "brands": gg["_brand"].agg(lambda s: "; ".join(sorted(set(s))[:8])),
        "_blist": gg["_brand"].agg(lambda s: sorted(set(s))),
        "_olist": gg["_owner"].agg(lambda s: sorted(set(s))),
    }).reset_index(drop=True)
    gdf["cross_owner"] = gdf["n_owners"] > 1
    u["_class"] = u["_group"].map(gdf.set_index("group")["class"])
    u["_cross_owner"] = u["_group"].map(gdf.set_index("group")["cross_owner"])
    return u.sort_values(["_group", "_brand"]), gdf


# ------------------------------------------------------------------ report
def pct(a, b):
    return f"{100 * a / b:.1f}%" if b else "n/a"


def describe(s):
    s = s.dropna()
    if s.empty:
        return {"n": 0}
    q = s.quantile([0.1, 0.5, 0.9])
    return {"n": int(s.size), "p10": q[0.1], "median": q[0.5], "p90": q[0.9]}


# --------------------------------------------------------------- workbook
_ILLEGAL = re.compile(r"[\000-\010\013\014\016-\037]")


def clean(v):
    """Make a value safe for an Excel cell."""
    if v is None or v is pd.NA:
        return None
    if isinstance(v, (np.bool_, bool)):
        return bool(v)
    if isinstance(v, np.integer):
        return int(v)
    if isinstance(v, (float, np.floating)):
        return None if np.isnan(v) or np.isinf(v) else float(v)
    if isinstance(v, str):
        v = _ILLEGAL.sub("", v)
        return " " + v if v.startswith("=") else v  # never let text become a formula
    return v


def metric_series(u, c):
    """Performance metrics (one Series each) for the collapsed unit table."""
    m = {}
    if c["hspf2_iv"]:
        m["HSPF2 (Region IV)"] = num(u[c["hspf2_iv"]])
    if c["seer2"]:
        m["SEER2"] = num(u[c["seer2"]])
    m["COP at 47F (rated)"] = num(u[c["cop47"]])
    m["COP at 17F (rated)"] = num(u[c["cop17"]])
    if c["cop5"]:
        m["COP at 5F (rated, optional field)"] = num(u[c["cop5"]])
    m["Capacity maintenance 17F/47F"] = num(u[c["cap17"]]) / num(u[c["cap47"]])
    if c["cap5"]:
        m["Capacity maintenance 5F/47F"] = num(u[c["cap5"]]) / num(u[c["cap47"]])
    if c["lct"]:
        m["Lowest cataloged temperature (F)"] = num(u[c["lct"]])
    return {k: v.replace([np.inf, -np.inf], np.nan) for k, v in m.items()}


def build_workbook(path, x):
    """Write the presentation workbook. x = dict of prepared tables/numbers."""
    from openpyxl import Workbook
    from openpyxl.chart import BarChart, Reference, ScatterChart, Series
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter

    df, uniq_all, uniq, c = x["df"], x["uniq_all"], x["uniq"], x["c"]
    b_groups, c_groups, c_units = x["b_groups"], x["c_groups"], x["c_units"]
    wb = Workbook()
    wb.remove(wb.active)
    HEAD = PatternFill("solid", fgColor="DDE6F0")
    INPUT = PatternFill("solid", fgColor="FFF2CC")
    WARN = PatternFill("solid", fgColor="FCE4D6")

    def put(ws, r, col, v, bold=False, fill=None, wrap=False):
        cell = ws.cell(row=r, column=col, value=clean(v))
        if bold:
            cell.font = Font(bold=True)
        if fill:
            cell.fill = fill
        if wrap:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
        return cell

    def title(ws, text, sub=None):
        put(ws, 1, 1, text).font = Font(bold=True, size=14)
        if sub:
            put(ws, 2, 1, sub).font = Font(italic=True, color="555555")

    def table(ws, d, r0, c0=1, filt=False):
        for j, name in enumerate(d.columns):
            put(ws, r0, c0 + j, name, bold=True, fill=HEAD)
        for i, row in enumerate(d.itertuples(index=False), start=1):
            for j, v in enumerate(row):
                put(ws, r0 + i, c0 + j, v)
        if filt and len(d):
            ws.auto_filter.ref = (f"{get_column_letter(c0)}{r0}:"
                                  f"{get_column_letter(c0 + len(d.columns) - 1)}{r0 + len(d)}")
        return r0 + len(d)

    def widths(ws, spec):
        for col, w in spec.items():
            ws.column_dimensions[col].width = w

    # ---------------- Read me
    ws = wb.create_sheet("Read me")
    title(ws, "NEEP ccASHP product list: review", f"Source file: {x['file']}. Generated {x['today']}.")
    put(ws, 4, 1, "INTERNAL. NEEP's download is 'NOT for commercial use'. Confirm permission with "
                  "ccASHP@NEEP.org before sharing beyond your team or publishing.", bold=True, fill=WARN)
    lines = [
        ("Unit", "One row = one AHRI certificate = one matched system (outdoor unit + indoor coil/furnace). "
                 "'Products' below means certificates. Distinct outdoor models are counted separately."),
        ("Performance numbers", "Certified AHRI ratings, not field performance. Capacity maintenance = rated capacity at "
                                "17F (or 5F) divided by rated capacity at 47F, computed here from the rated capacities."),
        ("Duplicate groups", "A = same AHRI number on 2+ rows. B = open rebadging: same outdoor+indoor model "
                             "number under 2+ brand names. C = hidden rebadging: different brands, model numbers and "
                             "AHRI numbers but identical performance (a candidate signal for shared OEM manufacture, "
                             "not proof). B takes priority over C, C over A, when a row fits several."),
        ("Performance sheets", "The distributions and the scatter use ONE entry per duplicate group (a group is "
                               "counted once, however many brands list it). Non-duplicate certificates count once each."),
        ("Distribution ranges", "Values are clipped to the 1st to 99th percentile range so outliers do not stretch the "
                                "axis; the clipped values fall in the first/last bar."),
        ("Source manufacturer", "Decided per duplicate group, not per brand (a brand can build some models and rebadge "
                                "others). Rule: if a group contains one of the assumed manufacturers (" +
                                ", ".join(ANCHORS) + ") by brand name or brand owner, that company is the source. "
                                "Several = flagged; none = unresolved. Fill the yellow override column on 'Source by group'; "
                                "the roll-up on 'Duplicates' recounts from it using formulas. The data cannot confirm "
                                "who built what: the rule is an assumption."),
        ("Limits", "Cannot tell: field performance, sales volume, or whether two listings are the same physical product. "
                   "Wildcards (*) in model numbers are compared as written. Some fields (COP at 5F) are optional in NEEP."),
    ]
    for i, (k, v) in enumerate(lines):
        put(ws, 6 + i, 1, k, bold=True)
        put(ws, 6 + i, 2, v, wrap=True)
    widths(ws, {"A": 22, "B": 120})

    # ---------------- KPIs
    ws = wb.create_sheet("KPIs")
    title(ws, "KPIs: the NEEP database", "Counts are on all rows unless noted; performance uses collapsed duplicate groups.")
    n_all = len(df)
    kp = [("Registered products (AHRI certificates, all statuses)", n_all, "")]
    for st, n in df["_status"].value_counts().items():
        kp.append((f"   status: {st}", int(n), ""))
    kp += [
        ("Distinct outdoor model strings", int(df["_out_model"].replace("", pd.NA).nunique()), "wildcards compared as written"),
        ("Distinct brand names", int(df["_brand"].replace("", pd.NA).nunique()), ""),
        ("Distinct brand owners (registrants)", int(df["_owner"].replace("", pd.NA).nunique()), ""),
    ]
    if c["series"]:
        kp.append(("Distinct series names", int(df[c["series"]].nunique()), ""))
    kp += [
        ("Entries after collapsing each duplicate group to one", len(uniq_all), "used for the performance sheets"),
        ("   of which Live", len(uniq), ""),
        ("   ductless", int(uniq["_ductless"].sum()), "'Non-Ducted' configurations"),
        ("   ducted", int((~uniq["_ductless"]).sum()), ""),
    ]
    if x["es_n"] is not None:
        kp.append(("ENERGY STAR certified (Live certificates)", x["es_n"], f"{pct(x['es_n'], x['n_live'])} of Live; NEEP's own flag, independent of Cold Climate (do not add)"))
    if x["escc_n"] is not None:
        kp.append(("ENERGY STAR Cold Climate (Live certificates)", x["escc_n"], f"{pct(x['escc_n'], x['n_live'])} of Live; NEEP's own flag, independent of ENERGY STAR (do not add)"))
    put(ws, 4, 1, "Item", bold=True, fill=HEAD); put(ws, 4, 2, "Value", bold=True, fill=HEAD)
    put(ws, 4, 3, "Note", bold=True, fill=HEAD)
    for i, (k, v, n) in enumerate(kp):
        put(ws, 5 + i, 1, k); put(ws, 5 + i, 2, v); put(ws, 5 + i, 3, n)
    r = 5 + len(kp) + 2
    put(ws, r, 1, "Performance KPIs (Live, one entry per duplicate group)", bold=True)
    ms = metric_series(uniq, c)
    rows = []
    duct = uniq["_ductless"]
    for name, s in ms.items():
        d = describe(s)
        rows.append({"Metric": name, "n": d.get("n", 0), "p10": d.get("p10"), "median": d.get("median"),
                     "p90": d.get("p90"),
                     "median ducted": s[~duct].median() if s[~duct].notna().any() else None,
                     "median ductless": s[duct].median() if s[duct].notna().any() else None})
    table(ws, pd.DataFrame(rows).round(3), r + 1)
    widths(ws, {"A": 58, "B": 14, "C": 44, "D": 12, "E": 12, "F": 14, "G": 16})

    # ---------------- Performance (distributions)
    ws = wb.create_sheet("Performance")
    title(ws, "Performance distributions", "Live; one entry per duplicate group; ducted vs ductless; "
                                           "clipped to the 1st-99th percentile range.")
    r = 4
    BINS = 20
    for name, s in ms.items():
        sv = s.dropna()
        if len(sv) < 10:
            continue
        lo, hi = sv.quantile(0.01), sv.quantile(0.99)
        if not hi > lo:
            continue
        edges = np.linspace(lo, hi, BINS + 1)
        cd = np.histogram(s[~duct].dropna().clip(lo, hi), bins=edges)[0]
        cl = np.histogram(s[duct].dropna().clip(lo, hi), bins=edges)[0]
        put(ws, r, 1, f"{name}  (n = {len(sv):,}; median {sv.median():.2f})", bold=True)
        tbl = pd.DataFrame({"Range": [f"{edges[i]:.2f} to {edges[i + 1]:.2f}" for i in range(BINS)],
                            "Ducted": cd, "Ductless": cl})
        table(ws, tbl, r + 1)
        ch = BarChart()
        ch.type = "col"; ch.grouping = "stacked"; ch.overlap = 100; ch.gapWidth = 10
        ch.title = name; ch.height = 7.5; ch.width = 17
        ch.add_data(Reference(ws, min_col=2, max_col=3, min_row=r + 1, max_row=r + 1 + BINS), titles_from_data=True)
        ch.set_categories(Reference(ws, min_col=1, min_row=r + 2, max_row=r + 1 + BINS))
        ch.x_axis.delete = False; ch.y_axis.delete = False
        ws.add_chart(ch, f"F{r}")
        r += BINS + 5
    widths(ws, {"A": 22, "B": 10, "C": 10})

    # ---------------- Scatter data + chart
    ws_s = wb.create_sheet("Scatter data")
    title(ws_s, "COP at 5F vs capacity maintenance 5F/47F",
          "Live; one entry per duplicate group; only certificates that report the optional 5F rating.")
    sc = None
    if c["cop5"] and c["cap5"]:
        t = pd.DataFrame({"class": np.where(duct, "Ductless", "Ducted"),
                          "brand": uniq["_brand"], "outdoor model": uniq[c["out_model"]],
                          "cap_maint_5_47": (num(uniq[c["cap5"]]) / num(uniq[c["cap47"]])).replace([np.inf, -np.inf], np.nan),
                          "cop5": num(uniq[c["cop5"]])})
        t = t.dropna(subset=["cap_maint_5_47", "cop5"])
        t = t[(t["cap_maint_5_47"] > 0) & (t["cop5"] > 0)]
        n_pts = len(t)
        t["cap_maint_5_47"] = t["cap_maint_5_47"].round(3)
        t["cop5"] = t["cop5"].round(2)
        t = t.drop_duplicates(["class", "cap_maint_5_47", "cop5"]).sort_values(["class", "brand"]).reset_index(drop=True)
        last = table(ws_s, t, 4, filt=True)
        put(ws_s, 3, 1, f"{n_pts:,} units report both values; {len(t):,} distinct points plotted "
                        f"(identical points are drawn once).")
        sc = ScatterChart()
        sc.title = "COP at 5F vs capacity maintenance 5F/47F"
        sc.x_axis.title = "Capacity maintenance (rated 5F / rated 47F)"
        sc.y_axis.title = "COP at 5F"
        sc.height = 11; sc.width = 20
        sc.x_axis.delete = False; sc.y_axis.delete = False
        for label in ("Ducted", "Ductless"):
            idx = t.index[t["class"] == label]
            if len(idx) == 0:
                continue
            r1, r2 = 5 + int(idx.min()), 5 + int(idx.max())
            xs = Reference(ws_s, min_col=4, min_row=r1, max_row=r2)
            ys = Reference(ws_s, min_col=5, min_row=r1, max_row=r2)
            se = Series(ys, xs, title=label)
            se.marker.symbol = "circle"; se.marker.size = 4
            se.graphicalProperties.line.noFill = True
            sc.series.append(se)
        widths(ws_s, {"A": 10, "B": 26, "C": 30, "D": 16, "E": 10})
        ws_p = wb["Performance"]
        ws_p.add_chart(sc, f"F{r}")
        put(ws_p, r - 1, 1, "Scatter: see sheet 'Scatter data' for the points", bold=True)
    else:
        put(ws_s, 4, 1, "COP 5F or rated 5F capacity column not found in this export.")

    # ---------------- Source manufacturer (manual)
    fp_of = (c_units.drop_duplicates("_group").set_index("_group")["_fp"]
             if len(c_units) else pd.Series(dtype=str))
    certs_c = df[df["_dupcat"] == "C"].groupby("_fp").size()
    grp = [("B", g_["outdoor_model"], g_["indoor_model"], g_["_blist"], g_["_olist"], int(g_["n_rows"]))
           for g_ in b_groups.to_dict("records")]
    for g_ in c_groups.to_dict("records"):
        fp_ = fp_of.get(g_["group"])
        grp.append(("C", f"C-{g_['group']}", g_["models"], g_["_blist"], g_["_olist"],
                    int(certs_c.get(fp_, 0)) if fp_ is not None else 0))
    src_rows = []
    for typ, key, other, bl, ol, cert in grp:
        h = anchor_hits(bl, ol)
        status = "unanchored" if not h else ("anchored" if len(h) == 1 else "multiple anchors")
        src_rows.append({
            "Type": typ, "Model / group": key, "Indoor model / models": other,
            "Brands": "; ".join(bl), "Owners": "; ".join(ol), "Certificates": cert,
            "Anchor matches": " + ".join(f"{n} ({'; '.join(v[:2])})" for n, v in sorted(h.items())),
            "Status": status, "Rule source": next(iter(h)) if len(h) == 1 else "",
            "_bl": bl, "_ol": ol})
    sdf = pd.DataFrame(src_rows)
    sdf["_o"] = sdf["Status"].map({"unanchored": 0, "multiple anchors": 1, "anchored": 2})
    sdf = sdf.sort_values(["_o", "Certificates"], ascending=[True, False]).reset_index(drop=True)

    ws_m = wb.create_sheet("Source by group")
    title(ws_m, "Source manufacturer, decided per duplicate group",
          "Rule: a group containing Midea, Gree, Daikin or Mitsubishi (brand name or owner) is sourced from it. "
          "Fill the yellow override for the rest; 'Final source' updates by formula.")
    hdr = ["Type", "Model / group", "Indoor model / models", "Brands", "Owners", "Certificates",
           "Anchor matches", "Status", "Rule source", "Manual override (fill in)", "Final source",
           "Notes (fill in)"]
    S0 = 5
    for j, h in enumerate(hdr):
        put(ws_m, S0, 1 + j, h, bold=True, fill=HEAD)
    show_cols = ["Type", "Model / group", "Indoor model / models", "Brands", "Owners", "Certificates",
                 "Anchor matches", "Status", "Rule source"]
    for i, rec in enumerate(sdf[show_cols].to_dict("records"), start=1):
        rr = S0 + i
        for j, k_ in enumerate(show_cols):
            put(ws_m, rr, 1 + j, rec[k_])
        put(ws_m, rr, 10, None, fill=INPUT)
        put(ws_m, rr, 11, f'=IF(J{rr}<>"",J{rr},IF(H{rr}="anchored",I{rr},"(unresolved)"))')
        put(ws_m, rr, 12, None, fill=INPUT)
    S1, S2 = S0 + 1, S0 + len(sdf)
    ws_m.auto_filter.ref = f"A{S0}:L{S2}"
    ws_m.freeze_panes = f"A{S0 + 1}"
    widths(ws_m, {"A": 7, "B": 30, "C": 30, "D": 50, "E": 40, "F": 13, "G": 50, "H": 18,
                  "I": 14, "J": 24, "K": 18, "L": 36})

    # brand profile: for each brand, who sources the groups it appears in (rule result)
    prof = {}
    for rec in sdf.to_dict("records"):
        label = rec["Rule source"] if rec["Status"] == "anchored" else rec["Status"]
        for b_ in rec["_bl"]:
            prof.setdefault(b_, Counter())[label] += 1
    omap = df[df["_brand"] != ""].groupby("_brand")["_owner"].first()
    prow2 = []
    for b_, cn in prof.items():
        own = [n for n, rx in ANCHOR_RX.items() if rx.search(b_) or rx.search(str(omap.get(b_, "")))]
        row_ = {"Brand": b_, "Owner": omap.get(b_, ""), "Is an anchor brand": ", ".join(own),
                "Groups": sum(cn.values())}
        for n in ANCHORS:
            row_[f"sourced from {n}"] = cn.get(n, 0)
        row_["multiple anchors"] = cn.get("multiple anchors", 0)
        row_["unanchored"] = cn.get("unanchored", 0)
        prow2.append(row_)
    ws_b = wb.create_sheet("Brand profile")
    title(ws_b, "Brand profile: who sources the groups each brand appears in",
          "From the rule result only (overrides not included). A brand with counts in several columns "
          "both builds and rebadges, or sources from several factories.")
    table(ws_b, pd.DataFrame(prow2).sort_values("Groups", ascending=False), 4, filt=True)
    widths(ws_b, {"A": 30, "B": 34, "C": 20})

    # ---------------- Duplicates
    ws = wb.create_sheet("Duplicates", 2)
    title(ws, "Duplicates", "A repeated AHRI number; B open rebadging (same model number); "
                            "C hidden rebadging (identical performance, different model numbers).")
    cat = df["_dupcat"].value_counts()
    nA, nB, nC = int(cat.get("A", 0)), int(cat.get("B", 0)), int(cat.get("C", 0))
    tot = nA + nB + nC
    nA_raw = int(((df["_ahri"] != "") & df["_ahri"].duplicated(keep=False)).sum())
    ent = pd.DataFrame([
        ["A. Repeated AHRI number", nA, nA_raw, len(x["a_verdict"]), "AHRI numbers"],
        ["B. Open rebadging", nB, nB, len(b_groups), "shared models"],
        ["C. Hidden rebadging", nC, nC, len(c_groups), "identical-performance groups"],
        ["Total (each entry counted once)", tot, "", "", ""],
    ], columns=["Category", "Entries (counted once)", "Entries (all matching)", "Groups", "Group unit"])
    ent["Share of all entries"] = ent["Entries (counted once)"].apply(lambda v: f"{100 * v / n_all:.1f}%")
    r = 4
    put(ws, r, 1, "1. How many entries are duplicates", bold=True)
    r = table(ws, ent, r + 1) + 1
    put(ws, r, 1, "An entry is counted in the first category it fits, in the order B, C, A. Repeated AHRI "
                  "numbers (A) mostly also sit in B or C, so few remain once counted.")
    put(ws, r + 1, 1, f"Entries after collapsing each group to one: {len(uniq_all):,} of {n_all:,}. "
                      "Most certificates are combinations of the same outdoor model with different indoor "
                      "coils or furnaces, so a high duplicate share is structural, not an error.")
    r += 3
    put(ws, r, 1, "2. Open rebadging (B): does the shared model number carry the same performance?", bold=True)
    vcb = b_groups["_verdict"].value_counts()
    bv = pd.DataFrame({"Verdict": ["confirmed", "partial", "mismatch", "no data"],
                       "Models": [int(vcb.get(k, 0)) for k in ("confirmed", "partial", "mismatch", "no data")],
                       "Meaning": ["identical performance in every brand", "some brands share values",
                                   "same model number, different performance (check these)", "too few values"]})
    r = table(ws, bv, r + 1) + 2
    put(ws, r, 1, "3. How many registrants use the same model (brand names per shared model / group)", bold=True)
    labels = ["2", "3", "4", "5-9", "10+"]
    edges_ = [1, 2, 3, 4, 9, 10_000]
    rb = pd.cut(b_groups["n_brands"], edges_, labels=labels).value_counts().reindex(labels).fillna(0).astype(int)
    rc = (pd.cut(c_groups["n_brands"], edges_, labels=labels).value_counts().reindex(labels).fillna(0).astype(int)
          if len(c_groups) else pd.Series(0, index=labels))
    rg = pd.DataFrame({"Brand names sharing it": labels, "B models": rb.values, "C groups": rc.values})
    r = table(ws, rg, r + 1) + 2
    put(ws, r, 1, "4. Models listed under the most brands (B)", bold=True)
    top = b_groups.sort_values(["n_brands", "n_rows"], ascending=False).head(25)[
        ["outdoor_model", "indoor_model", "_verdict", "n_brands", "n_owners", "n_rows", "brands"]]
    top.columns = ["Outdoor model", "Indoor model", "Verdict", "Brand names", "Owners", "Certificates", "Brands"]
    r = table(ws, top, r + 1) + 2
    put(ws, r, 1, "5. Brand pairs that most often share models (lead to the source manufacturer)", bold=True)
    pb, pc = Counter(), Counter()
    for lst in b_groups["_blist"]:
        pb.update(combinations(lst[:30], 2))
    for lst in c_groups["_blist"]:
        pc.update(combinations(lst[:30], 2))
    allp = set(pb) | set(pc)
    prow = sorted(([a, b, pb.get((a, b), 0), pc.get((a, b), 0), pb.get((a, b), 0) + pc.get((a, b), 0)]
                   for a, b in allp), key=lambda z: -z[4])[:40]
    pdf = pd.DataFrame(prow, columns=["Brand 1", "Brand 2", "B models together", "C groups together", "Total"])
    r = table(ws, pdf, r + 1) + 2
    put(ws, r, 1, "6. Roll-up by final source (formulas; follows the overrides on 'Source by group'; "
                  "type extra source names in the yellow cells)", bold=True)
    for j, h in enumerate(["Final source", "B groups", "C groups", "All groups", "Certificates"]):
        put(ws, r + 1, 1 + j, h, bold=True, fill=HEAD)
    rg_ = lambda col: f"'Source by group'!${col}${S1}:${col}${S2}"
    names = list(ANCHORS) + ["(unresolved)"] + [None] * 10
    for k, nm in enumerate(names):
        rr = r + 2 + k
        put(ws, rr, 1, nm, fill=INPUT if nm is None else None)
        put(ws, rr, 2, f'=IF($A{rr}="","",COUNTIFS({rg_("K")},$A{rr},{rg_("A")},"B"))')
        put(ws, rr, 3, f'=IF($A{rr}="","",COUNTIFS({rg_("K")},$A{rr},{rg_("A")},"C"))')
        put(ws, rr, 4, f'=IF($A{rr}="","",B{rr}+C{rr})')
        put(ws, rr, 5, f'=IF($A{rr}="","",SUMIF({rg_("K")},$A{rr},{rg_("F")}))')
    put(ws, r + 3 + len(names), 1, "(unresolved) = no anchor in the group, or several anchors, and no override yet.")
    widths(ws, {"A": 42, "B": 30, "C": 22, "D": 18, "E": 16, "F": 14, "G": 60})

    # ---------------- B mismatches, B groups, C groups, C ductless
    ws = wb.create_sheet("B mismatches")
    title(ws, "B: same model number, different performance",
          "Check these first: one of the listings is probably wrong, or the model string is too generic (wildcards).")
    mm = x["b_rows"][x["b_rows"]["_verdict"] == "mismatch"].drop_duplicates(["_k", "_brand", "_fp"])
    cols = [x_ for x_ in (c["out_model"], c["in_model"], c["brand"], c["owner"], c["duct"], c["ahri"],
                          c["cap47"], c["cop47"], c["cap17"], c["cop17"]) if x_]
    table(ws, mm.sort_values(["_k", "_brand"])[cols], 4, filt=True)
    widths(ws, {"A": 28, "B": 28, "C": 24, "D": 28})

    ws = wb.create_sheet("B groups")
    title(ws, "B: every model sold under 2+ brand names")
    bg = b_groups.drop(columns=["_k", "_blist", "_olist"]).sort_values(["n_brands", "n_rows"], ascending=False)
    table(ws, bg, 3, filt=True)
    widths(ws, {"A": 30, "B": 30, "C": 12, "H": 80})

    ws = wb.create_sheet("C groups")
    title(ws, "C: identical performance, different brands and model numbers",
          "Candidate signal for shared OEM manufacture, not proof. cross_owner = brands have different owners.")
    cg = c_groups.drop(columns=["_blist", "_olist"]).sort_values(["n_owners", "n_brands"], ascending=False)
    table(ws, cg, 4, filt=True)
    widths(ws, {"G": 40, "H": 60})

    ws = wb.create_sheet("C ductless")
    title(ws, "C: ductless groups (strongest evidence)",
          "Ductless performance does not depend on a matched indoor coil, so identical numbers are more telling.")
    cd = c_groups[c_groups["class"] == "ductless"].sort_values(["n_owners", "n_brands"], ascending=False)
    if len(cd):
        first = (c_units.sort_values(["_group", "_brand"]).groupby("_group")
                 .first()[[c["cap47"], c["cop47"], c["cap17"], c["cop17"]]].reset_index())
        cd = cd.merge(first, left_on="group", right_on="_group", how="left").drop(columns=["_group", "_blist", "_olist"])
        table(ws, cd, 4, filt=True)
    widths(ws, {"G": 40, "H": 60})

    for w in wb.worksheets:
        if w.title in ("B groups", "C groups", "C ductless", "B mismatches"):
            w.freeze_panes = "A5" if w.title != "B groups" else "A4"
    wb.save(path)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("xlsx", type=Path, help="NEEP ccASHP export (.xlsx)")
    ap.add_argument("--sheet", default="HP Report")
    ap.add_argument("--out", type=Path, default=None)
    a = ap.parse_args()
    out_dir = a.out or (a.xlsx.parent / "neep_review_out")
    out_dir.mkdir(parents=True, exist_ok=True)

    print(f"Reading {a.xlsx} (large file, can take a few minutes)...")
    df = load_sheet(a.xlsx, a.sheet)
    print(f"  {len(df):,} rows, {len(df.columns)} columns")

    # column lookup by header name -----------------------------------------
    c = {
        "status": find_col(df, "status"),
        "owner": find_col(df, "brand owner"),
        "brand": find_col(df, "brand name"),
        "series": find_col(df, "series name"),
        "duct": find_col(df, "ducting"),
        "ahri": find_col(df, "ahri certified reference number", exclude=("old",)),
        "out_model": find_col(df, "outdoor unit model"),
        "in_model": find_col(df, "indoor model"),
        "hspf2_iv": find_col(df, "hspf2", "region iv"),
        "seer2": find_col(df, "seer2"),
        "es": find_col(df, "energy star certified", exclude=("cold",)),
        "es_cc": find_col(df, "energy star cold climate"),
        "cm17": find_col(df, "capacity maintenance", "rated 17"),
        "cm5": find_col(df, "capacity maintenance", "rated 5"),
        "cap47": find_col(df, "rated capacity 47"),
        "cop47": find_col(df, "cop rated 47"),
        "max47": find_col(df, "max capacity 47"),
        "cap17": find_col(df, "rated capacity 17"),
        "cop17": find_col(df, "cop rated 17"),
        "max17": find_col(df, "max capacity 17"),
        "cap5": find_col(df, "rated capacity 5"),
        "cop5": find_col(df, "cop rated 5"),
        "lct": find_col(df, "lowest cataloged"),
    }
    must = ["status", "brand", "ahri", "out_model", "cap47", "cop47", "cap17", "cop17"]
    missing = [k for k in must if not c[k]]
    if missing:
        sys.exit(f"Required columns not found: {missing}\nHeaders seen: {list(df.columns)}")
    print("  columns not found (skipped):", [k for k, v in c.items() if not v] or "none")

    # helper keys ------------------------------------------------------------
    df["_status"] = df[c["status"]].fillna("").astype(str).str.strip().str.lower()
    df["_brand"] = df[c["brand"]].fillna("").astype(str).str.strip().str.upper()
    df["_owner"] = (df[c["owner"]].fillna("").astype(str).str.strip().str.upper()
                    if c["owner"] else df["_brand"])
    df["_ahri"] = ahri_key(df[c["ahri"]])
    df["_out_model"] = key_text(df[c["out_model"]])
    df["_in_model"] = key_text(df[c["in_model"]]) if c["in_model"] else ""
    df["_ductless"] = (df[c["duct"]].fillna("").astype(str).str.lower().str.contains("non-ducted")
                       if c["duct"] else False)
    df["_fp"] = make_fingerprint(df, c)
    n_nofp = int((df["_fp"] == "").sum())

    a_rows, a_verdict = check_a(df)
    b_rows, b_groups, open_keys = check_b(df, c["out_model"], c["in_model"])
    c_out = check_c(df, open_keys)
    c_units, c_groups = c_out

    # CSV outputs ---------------------------------------------------------------
    df.to_csv(out_dir / "hp_report_clean.csv", index=False, encoding="utf-8-sig")
    show = [x for x in (c["status"], c["owner"], c["brand"], c["series"], c["duct"],
                        c["ahri"], c["out_model"], c["in_model"],
                        c["cap47"], c["cop47"], c["cap17"], c["cop17"]) if x]

    def dump(d, name, extra):
        d[show + [x for x in extra if x in d.columns]].to_csv(
            out_dir / name, index=False, encoding="utf-8-sig")

    dump(a_rows, "dupA_repeated_ahri.csv", ["_verdict"])
    dump(b_rows, "dupB_open_rebadging.csv", ["_verdict"])
    b_groups.drop(columns=["_blist", "_olist"]).rename(columns={"_k": "outdoor|indoor key"}).to_csv(
        out_dir / "dupB_groups.csv", index=False, encoding="utf-8-sig")
    dump(c_units, "dupC_hidden_rebadging.csv", ["_group", "_class", "_cross_owner"])
    c_groups.drop(columns=["_blist", "_olist"]).to_csv(out_dir / "dupC_groups.csv", index=False,
                                                       encoding="utf-8-sig")

    # performance, Live rows only --------------------------------------------
    live = df[df["_status"] == "live"].copy()
    perf = {}
    for label, key in (("HSPF2 (Region IV)", "hspf2_iv"), ("SEER2", "seer2"),
                       ("Capacity maintenance 17F/47F (NEEP column)", "cm17"),
                       ("Capacity maintenance 5F/47F (NEEP column)", "cm5"),
                       ("Rated COP at 47F", "cop47"), ("Rated COP at 17F", "cop17"),
                       ("Rated COP at 5F", "cop5"),
                       ("Lowest cataloged temp (F)", "lct")):
        if c.get(key):
            perf[label] = describe(num(live[c[key]]))
    perf_df = pd.DataFrame(perf).T
    live["_cm17_calc"] = num(live[c["cap17"]]) / num(live[c["cap47"]])

    def truthy(col):
        return live[col].astype(str).str.strip().str.lower().isin(["true", "yes", "1", "y"])

    n_live = len(live)
    es_n = int(truthy(c["es"]).sum()) if c["es"] else None
    escc_n = int(truthy(c["es_cc"]).sum()) if c["es_cc"] else None

    g = live.groupby("_brand")
    brand = pd.DataFrame({
        "live_listings": g.size(),
        "median_cop17": g[c["cop17"]].apply(lambda s: num(s).median()),
        "median_cap_maint_17_47": g["_cm17_calc"].median(),
    }).sort_values("live_listings", ascending=False)
    if c["hspf2_iv"]:
        brand["median_hspf2_iv"] = g[c["hspf2_iv"]].apply(lambda s: num(s).median())
    brand.round(3).to_csv(out_dir / "brand_summary.csv", encoding="utf-8-sig")

    by_duct = None
    if c["duct"]:
        gd = live.groupby(c["duct"])
        by_duct = pd.DataFrame({
            "live_listings": gd.size(),
            "median_cop17": gd[c["cop17"]].apply(lambda s: num(s).median()),
            "median_cap_maint_17_47": gd["_cm17_calc"].median(),
        }).sort_values("live_listings", ascending=False).round(3)

    status_counts = df["_status"].value_counts().rename_axis("status").to_frame("rows")

    # duplicate summary --------------------------------------------------------
    def vc(series, labels):
        vcn = series.value_counts()
        return {k: int(vcn.get(k, 0)) for k in labels}

    a_cnt = vc(a_verdict, ["consistent", "conflicting", "incomplete", "no data"])
    b_cnt = vc(b_groups["_verdict"], ["confirmed", "partial", "mismatch", "no data"])
    rows = [("A. Repeated AHRI numbers (count of AHRI numbers)", len(a_verdict),
             "; ".join(f"{k} {v}" for k, v in a_cnt.items()))]
    rows.append(("B. Open rebadging (models sold under 2+ brands)", len(b_groups),
                 "; ".join(f"{k} {v}" for k, v in b_cnt.items())))
    if len(c_groups):
        cls = c_groups["class"].value_counts()
        detail = "; ".join(f"{k} {int(v)}" for k, v in cls.items())
        detail += f"; cross-owner {int(c_groups['cross_owner'].sum())}"
    else:
        detail = "none found"
    rows.append(("C. Hidden rebadging (identical-performance groups)", len(c_groups), detail))
    dup_df = pd.DataFrame(rows, columns=["category", "count", "breakdown"])

    n_models = df["_out_model"].replace("", pd.NA).nunique()

    # collapse each duplicate group to ONE entry (for the performance sheets) ------
    has_model = df["_out_model"] != ""
    df["_k"] = df["_out_model"] + "|" + df["_in_model"]
    in_b = has_model & df["_k"].isin(open_keys)
    in_c = ~in_b & has_model & df["_fp"].isin(set(c_units["_fp"]))
    in_a = ~in_b & ~in_c & df["_ahri"].isin(set(a_verdict.index))
    df["_dupcat"] = ""
    df.loc[in_a, "_dupcat"] = "A"
    df.loc[in_c, "_dupcat"] = "C"
    df.loc[in_b, "_dupcat"] = "B"
    idx_txt = pd.Series(df.index.astype(str), index=df.index)
    ukey = "U|" + df["_ahri"].where(df["_ahri"] != "", idx_txt)
    ukey = ukey.where(~in_a, "A|" + df["_ahri"])
    ukey = ukey.where(~in_c, "C|" + df["_fp"])
    ukey = ukey.where(~in_b, "B|" + df["_k"])
    df["_ukey"] = ukey
    uniq_all = df.drop_duplicates("_ukey")
    uniq = uniq_all[uniq_all["_status"] == "live"]

    # HTML ----------------------------------------------------------------------
    def tbl(d, idx=True, n=None):
        d = d.head(n) if n else d
        return d.to_html(index=idx, border=0, classes="t", na_rep="",
                         float_format=lambda x: f"{x:,.3f}")

    es_txt = f"{es_n} ({pct(es_n, n_live)})" if es_n is not None else "n/a"
    escc_txt = f"{escc_n} ({pct(escc_n, n_live)})" if escc_n is not None else "n/a"
    ex_c = c_units[show].head(25) if len(c_units) else pd.DataFrame()
    page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>NEEP review (internal)</title>
<style>
body{{font:15px/1.5 system-ui,sans-serif;max-width:1000px;margin:2rem auto;padding:0 1rem;color:#1a1a1a}}
.warn{{background:#fff3cd;border:1px solid #e0c36a;padding:.7rem 1rem;border-radius:6px}}
table.t{{border-collapse:collapse;font-size:13px;margin:.5rem 0 1.5rem}}
table.t td,table.t th{{border-bottom:1px solid #ddd;padding:3px 8px;text-align:right}}
table.t th{{background:#f3f3f3}} table.t td:first-child,table.t th:first-child{{text-align:left}}
h2{{margin-top:2rem}} .small{{color:#555;font-size:13px}}
</style></head><body>
<h1>NEEP ccASHP list: review</h1>
<p class="warn"><b>INTERNAL - not for publication.</b> NEEP's download is "NOT for commercial use";
permission must be confirmed with ccASHP@NEEP.org before any of this is published.
Source file: {html.escape(a.xlsx.name)}, sheet "{html.escape(a.sheet)}".</p>

<h2>1. What is listed</h2>
<p>{len(df):,} rows (AHRI certificates) covering {n_models:,} distinct outdoor model strings.
Performance statistics use <b>Live</b> rows only ({n_live:,}).</p>
{tbl(status_counts)}
<p>ENERGY STAR certified: {es_txt} &middot; ENERGY STAR Cold Climate: {escc_txt}.
<span class="small">Flags come from NEEP's own columns. A join to the ENERGY STAR
list by AHRI number is the next step.</span></p>

<h2>2. Performance (Live rows; certified AHRI ratings, not field performance)</h2>
{tbl(perf_df)}
<p class="small">n = rows with a value. The tables below use rated 17F capacity / rated 47F
capacity computed here, so blanks in NEEP's own capacity-maintenance column do not drop rows.</p>
<h3>By ducting configuration</h3>
{tbl(by_duct) if by_duct is not None else '<p>Column not found.</p>'}
<h3>Top 20 brands by Live listings</h3>
{tbl(brand.round(3), n=20)}

<h2>3. Duplicates</h2>
{tbl(dup_df, idx=False)}
<p class="small"><b>A</b> same AHRI number on 2+ rows; consistent = same performance numbers,
conflicting = different numbers under one certificate.
<b>B</b> same outdoor+indoor model strings under 2+ brands (visible shared model number);
confirmed = identical performance in every brand.
<b>C</b> identical performance with different brands, model numbers and AHRI numbers
(B models excluded): a candidate signal for shared OEM manufacture.
Rows without enough performance values for a fingerprint: {n_nofp:,} (reported as "no data", not dropped).
Full lists: dupA/B/C CSV files.</p>
<h3>Sample of C (first 25 rows)</h3>
{tbl(ex_c, idx=False) if len(ex_c) else '<p>None found.</p>'}

<h2>Limitations</h2>
<ul class="small">
<li><b>Cannot tell:</b> installed or field performance; sales volume; whether two listings are
the same physical product (only that identifiers or ratings match).</li>
<li><b>Assumed:</b> identical ratings across brands (C) = shared OEM, which is common and
legitimate; candidates, not errors. Ducted ratings depend on the indoor coil, so ductless
groups are the stronger evidence. Model strings with wildcards (*) are compared as written.</li>
<li><b>Would change the answer:</b> manufacturer confirmation of OEM relationships;
AHRI certificate status (AHRI bulk access is restricted); a Delisted history
(the July 2026 export was entirely Live).</li>
</ul></body></html>"""
    (out_dir / "neep_review.html").write_text(page, encoding="utf-8")

    build_workbook(out_dir / "neep_review.xlsx", {
        "df": df, "uniq_all": uniq_all, "uniq": uniq, "c": c,
        "b_groups": b_groups, "b_rows": b_rows, "c_groups": c_groups, "c_units": c_units,
        "a_verdict": a_verdict, "es_n": es_n, "escc_n": escc_n, "n_live": n_live,
        "file": a.xlsx.name, "today": date.today().isoformat()})
    print(f"Workbook: {out_dir / 'neep_review.xlsx'}")

    # console summary (ASCII only, safe for Windows cp1252 consoles)
    print("\nStatus counts:\n", status_counts.to_string())
    print(f"\nRows without a performance fingerprint: {n_nofp:,}")
    print("\nDuplicate categories:\n", dup_df.to_string(index=False))
    print(f"\nDone. Open: {out_dir / 'neep_review.html'}")
    print("INTERNAL ONLY - outputs contain NEEP rows; do not commit or publish.")


if __name__ == "__main__":
    main()
