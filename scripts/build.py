"""Build data/house-price-earnings-ratio.csv from the ONS workbook archive/aff2.xlsx.
    pip install openpyxl && python3 scripts/build.py

One row per area and year (2002 onwards) for England and Wales, its countries and regions (tables 1 and 2) and its
local authority districts (tables 5 and 6): median and lower-quartile house price (year ending September), gross
annual residence-based earnings, and their ratio. "[x]" (not available) becomes empty; the 5-year average column is
dropped. Stops if a table's header changes or an area-year repeats within a table.
"""
import csv, pathlib, re
import openpyxl

ROOT = pathlib.Path(__file__).resolve().parent.parent
TABLES = {"1a": "median_price", "1b": "median_earnings", "1c": "median_ratio", "2a": "lq_price", "2b": "lq_earnings", "2c": "lq_ratio",
          "5a": "median_price", "5b": "median_earnings", "5c": "median_ratio", "6a": "lq_price", "6b": "lq_earnings", "6c": "lq_ratio"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


def num(v):
    if v is None or str(v).strip() in ("", "[x]", "[z]", "[c]"):
        return ""
    f = float(v)
    return str(int(f)) if f == int(f) else f"{f:.2f}"


wb = openpyxl.load_workbook(ROOT / "archive" / "aff2.xlsx", read_only=True, data_only=True)
by = {}
for sheet, col in TABLES.items():
    rows = list(wb[sheet].iter_rows(values_only=True))
    hdr = [str(c) if c is not None else "" for c in rows[1]]
    la = sheet[0] in "56"
    years = {i: re.search(r"(\d{4})$", h).group(1) for i, h in enumerate(hdr) if re.search(r"(\d{4})$", h)}
    if not years or (la and hdr[2] != "Local authority code") or (not la and hdr[0] != "Code"):
        fail(f"table {sheet} header changed: {hdr[:5]}")
    seen = set()
    for r in rows[2:]:
        if not r or not r[0]:
            continue
        if la:
            code, name, reg_code, reg_name, level = r[2], r[3], r[0], r[1], "local authority"
        else:
            code, name, reg_code, reg_name = r[0], r[1], "", ""
            level = "England and Wales" if code.startswith("K") else ("country" if code[1:3] == "92" else "region")
        for i, y in years.items():
            if (code, y) in seen:
                fail(f"{sheet}: repeated {code} {y}")
            seen.add((code, y))
            row = by.setdefault((code, y), {"year": y, "area_code": code, "area_name": str(name).strip(), "level": level,
                                            "region_code": reg_code, "region_name": reg_name})
            row[col] = num(r[i])
out = sorted(by.values(), key=lambda r: (["England and Wales", "country", "region", "local authority"].index(r["level"]), r["area_name"], r["year"]))
FIELDS = ["year", "area_code", "area_name", "level", "region_code", "region_name", "median_price", "median_earnings", "median_ratio",
          "lq_price", "lq_earnings", "lq_ratio"]
with open(ROOT / "data" / "house-price-earnings-ratio.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n", restval="")
    w.writeheader()
    w.writerows(out)
print(f"data/house-price-earnings-ratio.csv: {len(out)} rows, {len({r['area_code'] for r in out if r['level']=='local authority'})} local authorities, {min(r['year'] for r in out)}-{max(r['year'] for r in out)}")
