"""
ctime_to_csv.py

Flattens the construction-time JSON (Canada + 10 provinces) into one long CSV
for Power BI / Excel.

INPUT   construction_json/ctime/{ca,bc,ab,sk,mb,on,qc,nb,ns,pe,nl}.json
        (written by construction_time_etl.py; CMHC SCSS via HMIP)
OUTPUT  construction_json/ctime/ctime_long.csv
        columns: code, name, date, measure, split, group, group_label, value
          date    YYYY-MM-01
          measure loc = average months from start to completion
                  cmp = completions (dwelling units)
          split   dt = dwelling type, im = intended market
          value   empty = suppressed / not recorded (see construction_time_etl.py)
Metro areas (CMAs) are deliberately excluded.

Re-run after every construction_time_etl.py run: that script replaces the whole
ctime/ folder, which deletes this CSV.
"""
import csv
import json
from pathlib import Path

DIR = Path(__file__).resolve().parent.parent / "construction_json" / "ctime"
CODES = ["ca", "bc", "ab", "sk", "mb", "on", "qc", "nb", "ns", "pe", "nl"]


def add_months(start: str, i: int) -> str:
    y, m = map(int, start.split("-"))
    k = y * 12 + (m - 1) + i
    return f"{k // 12:04d}-{k % 12 + 1:02d}-01"


def main() -> None:
    labels = json.loads((DIR / "index.json").read_text(encoding="utf-8")).get("labels", {})
    out = DIR / "ctime_long.csv"
    n = 0
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["code", "name", "date", "measure", "split", "group", "group_label", "value"])
        for code in CODES:
            d = json.loads((DIR / f"{code}.json").read_text(encoding="utf-8"))
            for key, s in d["series"].items():
                measure, split, group = key.split("_", 2)
                label = labels.get(split, {}).get(group, group)
                for i, v in enumerate(s["values"]):
                    w.writerow([d["code"], d["name"], add_months(s["start"], i),
                                measure, split, group, label, "" if v is None else v])
                    n += 1
    print(f"wrote {n:,} rows -> {out} ({out.stat().st_size / 1e6:.2f} MB)")


if __name__ == "__main__":
    main()
