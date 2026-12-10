"""
nhpr_ahri_pilot.py

PILOT: fetch AHRI Directory ratings for a sample of the National Heat Pump
Rebate (NHPR) eligible products that are NOT yet in lookup/ahri_numbers.json,
to see what the API returns at a faster pace (0.5 s between numbers) before
deciding whether a larger pull is worthwhile.

Inputs
    HeatPump/data/raw/nrcan/nhpr_eligible_products_2026-11-10.csv
        NRCan Search Product List, filter HP_NHPR, "Download all (CSV)".
        No header row. Columns: outside model, brand, inside model,
        furnace model, AHRI number, product group, system type, status.
    lookup/ahri_numbers.json   numbers already resolved (skipped)

Output
    HeatPump/data/interim/nhpr_ahri_pilot.json   (gitignored, local only)
        {ahri_number: {fields as in lookup/ahri_numbers.json}  or
                      {"model_status": "Delisted"}}
    HeatPump/data/interim/nhpr_ahri_pilot_log.json   run stats + error tally

Sample: seeded random (seed 20261110) of N distinct Active ccASHP AHRI numbers
not already in the lookup. Random, not "first N", because the CSV is sorted by
brand and the first rows would be one brand.

Fetch + field mapping are imported from build_ahri_lookup_full.py so the
schema is identical. Same undocumented API; see that file's docstring.
Terms note (2026-11-10): AHRI's Directory T&Cs restrict using public-site data
in software/databases; this output is local analysis only, not published.
Safety: stops after 5 consecutive errors (rate-limit / block signal).
Resumable: re-running skips numbers already in the output file.

Usage:  python Python/nhpr_ahri_pilot.py [N=1000] [DELAY=0.5]
"""
import csv
import json
import random
import sys
import time
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_ahri_lookup_full import fetch_one, extract_fields, atomic_write_json  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LIST_CSV = ROOT / "HeatPump/data/raw/nrcan/nhpr_eligible_products_2026-11-10.csv"
LOOKUP = ROOT / "lookup/ahri_numbers.json"
OUT = ROOT / "HeatPump/data/interim/nhpr_ahri_pilot.json"
LOG = ROOT / "HeatPump/data/interim/nhpr_ahri_pilot_log.json"
MAX_CONSEC_ERRORS = 5


def main():
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
    delay = float(sys.argv[2]) if len(sys.argv) > 2 else 0.5

    with open(LIST_CSV, encoding="utf-8-sig", newline="") as f:
        rows = [r for r in csv.reader(f) if len(r) >= 8 and r[4].strip()]
    known = set(json.loads(LOOKUP.read_text(encoding="utf-8")))
    pool = sorted({r[4].strip() for r in rows
                   if r[7] == "Active" and r[5] == "ccASHP"} - known)
    random.Random(20261110).shuffle(pool)
    sample = pool[:n]
    print(f"pool (Active ccASHP, not in lookup): {len(pool)}; sampling {len(sample)}")

    out = json.loads(OUT.read_text(encoding="utf-8")) if OUT.exists() else {}
    todo = [x for x in sample if x not in out]
    print(f"{len(out)} already done, {len(todo)} to fetch, delay {delay}s")

    stats = {"ok": 0, "delisted": 0, "errors": {}}
    consec = 0
    t0 = time.time()
    with requests.Session() as s:
        for i, num in enumerate(todo, 1):
            try:
                details, err = fetch_one(s, num)
            except Exception as ex:
                details, err = None, f"exception: {type(ex).__name__}: {ex}"
            if err == "not_found":
                out[num] = {"model_status": "Delisted"}
                stats["delisted"] += 1
                consec = 0
            elif err:
                key = err[:80]
                stats["errors"][key] = stats["errors"].get(key, 0) + 1
                consec += 1
            else:
                fields = extract_fields(details)
                if fields.get("brand") or fields.get("model"):
                    out[num] = fields
                    stats["ok"] += 1
                    consec = 0
                else:
                    stats["errors"]["no_brand_model"] = stats["errors"].get("no_brand_model", 0) + 1
                    consec += 1
            if i % 25 == 0 or i == len(todo):
                atomic_write_json(OUT, out)
                el = time.time() - t0
                print(f"[{i}/{len(todo)}] ok={stats['ok']} delisted={stats['delisted']} "
                      f"err={sum(stats['errors'].values())} "
                      f"{el/i:.2f}s/num ETA {el/i*(len(todo)-i)/60:.0f} min", flush=True)
            if consec >= MAX_CONSEC_ERRORS:
                print(f"STOP: {consec} consecutive errors: {stats['errors']}")
                break
            time.sleep(delay)
    atomic_write_json(OUT, out)
    stats["elapsed_s"] = round(time.time() - t0)
    LOG.write_text(json.dumps(stats, indent=1), encoding="utf-8")
    print("done", stats)


if __name__ == "__main__":
    main()
