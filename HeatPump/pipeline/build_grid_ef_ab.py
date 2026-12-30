# build_grid_ef_ab.py
# Computes Alberta hourly grid emissions intensity (average + marginal) from
# AESO CSD generation-by-fuel data (see fetch_aeso.py), using coal and gas
# combustion emission factors from the National Inventory Report.
#
# Methodology:
#   - Direct (combustion) emissions only. Hydro/Wind/Solar/Other/Energy
#     Storage treated as zero-emission generation. "DUAL FUEL" (coal units
#     converted to co-fire/burn gas) is treated as gas-like -- these are
#     transitional units already burning mostly or entirely gas by the time
#     they're tagged DUAL FUEL in the data.
#   - Average EF(h)    = coal_frac(h) * COAL_EF + gas_like_frac(h) * GAS_EF
#   - Marginal EF(h)    = GAS_EF whenever gas-like output(h) > 0, else
#                         Average EF(h). Gas is on in nearly every hour of
#                         the AESO data, so marginal ~= GAS_EF most hours.
#     NOTE: unlike Ontario, Alberta had substantial coal generation through
#     ~2021, and coal units (not just gas) may have set the margin in some
#     of those hours. This simplification (gas always marginal) is more
#     defensible for 2022+ (coal <12% of generation) than for 2015-2020.
#     Flagged as a limitation, not fixed in this pass.
#
# COAL_EF / GAS_EF:
#   Emissions / generation by fuel, 2019-2024, from the National Inventory
#   Report, Table A7-10 (see grid_common.py). Checked against the same table's
#   overall intensity: 2019-2020 come out about 10% low and 2024 about 15%
#   high, because AESO's mix includes industrial cogeneration and the
#   inventory table does not.
#
# Output: data/processed/grid_ef_ab.json
#
# pip install pandas

import os
import sys
import json
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grid_common import (  # noqa: E402
    compute_ef_ab, AB_COAL_EF_G_PER_KWH, AB_GAS_EF_G_PER_KWH, AB_GAS_LIKE_FUELS,
    AB_ANNUAL_INTENSITY,
)

if sys.stdout.encoding != "utf-8":
    sys.stdout.reconfigure(encoding="utf-8")

# ─── CONFIG ───────────────────────────────────────────────────────────────────

HERE     = os.path.dirname(os.path.abspath(__file__))
IN_CSV   = os.path.join(HERE, "..", "data", "interim", "aeso_hourly_by_fuel.csv")
OUT_JSON = os.path.join(HERE, "..", "data", "processed", "grid_ef_ab.json")

COAL_EF_G_PER_KWH = AB_COAL_EF_G_PER_KWH  # derived in grid_common.py
GAS_EF_G_PER_KWH  = AB_GAS_EF_G_PER_KWH
GAS_LIKE_FUELS    = AB_GAS_LIKE_FUELS

VALIDATION_TOLERANCE = 0.15  # +/-15%, per METHODOLOGY.md 9

# ─── LOAD ─────────────────────────────────────────────────────────────────────

def load_generation() -> pd.DataFrame:
    df = pd.read_csv(IN_CSV)
    df["Date"] = pd.to_datetime(df["Date"])
    wide = df.pivot_table(index=["Date", "Hour"], columns="Fuel",
                           values="Output_MW", aggfunc="sum", fill_value=0.0)
    wide = wide.reset_index()
    fuel_cols = [c for c in wide.columns if c not in ("Date", "Hour")]
    wide["Total_MW"] = wide[fuel_cols].sum(axis=1)
    for col in ("COAL", "GAS", "DUAL FUEL"):
        if col not in wide.columns:
            wide[col] = 0.0
    wide["GasLike_MW"] = wide[list(GAS_LIKE_FUELS)].sum(axis=1)
    return wide


# ─── COMPUTE EF ───────────────────────────────────────────────────────────────

def compute_ef(wide: pd.DataFrame) -> pd.DataFrame:
    return compute_ef_ab(wide)


# ─── VALIDATE ─────────────────────────────────────────────────────────────────

def validate(ef: pd.DataFrame) -> None:
    print("\n" + "=" * 60)
    print("Check vs National Inventory Report Table A7-10, generation intensity")
    print("=" * 60)

    ef = ef.copy()
    ef["Year"] = ef["Date"].dt.year

    annual = ef.groupby("Year").apply(
        lambda g: (g["AvgEF_g_per_kWh"] * g["Total_MW"]).sum() / g["Total_MW"].sum(),
        include_groups=False,
    )

    all_ok = True
    for year, computed in annual.items():
        published = AB_ANNUAL_INTENSITY.get(year)
        if published is None:
            print(f"  {year}: computed={computed:6.1f} g/kWh   (no published reference)")
            continue
        pct_diff = (computed - published) / published
        ok = abs(pct_diff) <= VALIDATION_TOLERANCE
        all_ok &= ok
        flag = "OK" if ok else "FAIL"
        print(f"  {year}: computed={computed:6.1f}  published={published:6.1f}  "
              f"diff={pct_diff:+.1%}   [{flag}]")

    print("\n" + ("All years within +/-15% of published reference." if all_ok
                   else "One or more years outside +/-15% -- review COAL_EF/GAS_EF."))


# ─── MAIN ─────────────────────────────────────────────────────────────────────

def main():
    print("=" * 60)
    print("Alberta grid EF -- average + marginal, hourly")
    print("=" * 60)

    wide = load_generation()
    print(f"\nLoaded {len(wide):,} hourly rows, "
          f"{wide['Date'].min().date()} -> {wide['Date'].max().date()}")

    ef = compute_ef(wide)
    validate(ef)

    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    hourly_records = [
        {
            "Date": row.Date.strftime("%Y-%m-%d"),
            "Hour": int(row.Hour),
            "AvgEF_g_per_kWh": round(row.AvgEF_g_per_kWh, 2),
            "MarginalEF_g_per_kWh": round(row.MarginalEF_g_per_kWh, 2),
            "CoalFrac": round(row.CoalFrac, 4),
            "GasLikeFrac": round(row.GasLikeFrac, 4),
        }
        for row in ef.itertuples(index=False)
    ]

    payload = {
        "meta": {
            "province": "AB",
            "coal_ef_g_per_kwh": COAL_EF_G_PER_KWH,
            "gas_ef_g_per_kwh": GAS_EF_G_PER_KWH,
            "methodology": (
                "Direct combustion emissions only. Hydro/Wind/Solar/Other/"
                "Energy Storage treated as zero-emission. Coal and gas factors "
                "are emissions / generation by fuel, 2019-2024, National "
                "Inventory Report Table A7-10. See HeatPump/METHODOLOGY.md."
            ),
            "date_range": [ef["Date"].min().strftime("%Y-%m-%d"),
                            ef["Date"].max().strftime("%Y-%m-%d")],
        },
        "hourly": hourly_records,
    }

    with open(OUT_JSON, "w", encoding="utf-8") as fh:
        json.dump(payload, fh)

    print(f"\n[ok] {len(hourly_records):,} hourly records -> {OUT_JSON}")


if __name__ == "__main__":
    main()
