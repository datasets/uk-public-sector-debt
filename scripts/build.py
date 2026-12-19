"""Build UK public sector net debt and net borrowing from the ONS Public Sector Finances dataset (PUSF).

Series (ONS time series CSV download, https://www.ons.gov.uk/generator?format=csv&uri=...):
  HF6X  PS: Net Debt (excluding public sector banks) as a % of GDP
  HF6W  PS: Net Debt (excluding public sector banks), £bn
  J5II  PS: Net Borrowing (excluding public sector banks), £m. ONS shows borrowing as a negative number
        (national accounts sign); here it is turned positive, so a positive value is money borrowed.

Writes data/monthly.csv (from 1975 where available) and data/quarterly-debt.csv (debt as % of GDP from 1975).
Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import re
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://www.ons.gov.uk/generator?format=csv&uri=/economy/governmentpublicsectorandtaxes/publicsectorfinance/timeseries/{}/pusf"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
SERIES = {"net_debt_pct_gdp": "hf6x", "net_debt_gbp_bn": "hf6w", "net_borrowing_gbp_m": "j5ii"}
MONTHS = {m: i for i, m in enumerate(["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"], 1)}


def fetch(cdid):
    req = urllib.request.Request(BASE.format(cdid), headers={"User-Agent": UA})
    rows = list(csv.reader(io.StringIO(urllib.request.urlopen(req, timeout=60).read().decode("utf-8-sig"))))
    meta = {r[0]: r[1] for r in rows[:8] if len(r) > 1}
    assert meta.get("CDID", "").lower() == cdid, meta
    return meta, [r for r in rows[8:] if len(r) > 1 and r[1].strip() != ""]


def main():
    monthly, quarterly, release = {}, {}, None
    for col, cdid in SERIES.items():
        meta, rows = fetch(cdid)
        release = meta.get("Release date")
        for period, value in rows:
            m = re.fullmatch(r"(\d{4}) ([A-Z]{3})", period)
            if m:
                v = float(value)
                if col == "net_borrowing_gbp_m":
                    v = -v
                monthly.setdefault(f"{m.group(1)}-{MONTHS[m.group(2)]:02d}", {})[col] = f"{v:g}"
            elif col == "net_debt_pct_gdp" and re.fullmatch(r"\d{4} Q\d", period):
                quarterly[period.replace(" ", "-")] = value
        time.sleep(1)
    months = sorted(monthly)
    assert len(months) > 400 and len(quarterly) > 150, (len(months), len(quarterly))
    with open(ROOT / "data" / "monthly.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["month", *SERIES])
        for k in months:
            w.writerow([k, *(monthly[k].get(c, "") for c in SERIES)])
    with open(ROOT / "data" / "quarterly-debt.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["quarter", "net_debt_pct_gdp"])
        w.writerows(sorted(quarterly.items()))
    print(f"{len(months)} months {months[0]} to {months[-1]}; {len(quarterly)} quarters; ONS release {release}")


if __name__ == "__main__":
    main()
