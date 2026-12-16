"""Build data/inspections_2026_H1.xlsx: the inspection register as the plant sends it,
one sheet per month (Jan–Jun 2026), from data/inspections_raw.csv.

Same 819 rows and the same values as the CSV. Rows keep their order inside each month;
late entries at the end of the CSV go to the end of their month's sheet.
Run: python3 scripts/make_excel_register.py
"""
import re
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "inspections_raw.csv"
OUT = ROOT / "data" / "inspections_2026_H1.xlsx"
SHEETS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]


def month(date_text: str) -> int:
    s = str(date_text).strip()
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", s):      # 2026-01-13
        return int(s[5:7])
    if re.fullmatch(r"\d{2}\.\d{2}\.\d{4}", s):    # 13.01.2026
        return int(s[3:5])
    if re.fullmatch(r"\d{2}/\d{2}/\d{4}", s):      # 01/13/2026 (US style)
        return int(s[:2])
    raise ValueError(f"unknown date format: {date_text!r}")


def main() -> None:
    df = pd.read_csv(SRC)
    m = df["inspection_date"].map(month)
    with pd.ExcelWriter(OUT, engine="openpyxl") as xl:
        for i, name in enumerate(SHEETS, start=1):
            df[m == i].to_excel(xl, sheet_name=name, index=False)
    print(OUT, {name: int((m == i).sum()) for i, name in enumerate(SHEETS, start=1)})


if __name__ == "__main__":
    main()
