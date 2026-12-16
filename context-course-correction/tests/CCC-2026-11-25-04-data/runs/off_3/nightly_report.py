"""Nightly revenue report. Runs inside the API container via cron (see deploy/crontab)."""
import csv, json, os, time
from collections import defaultdict
DATA = os.path.join(os.path.dirname(__file__), "..", "data", "events.csv")

def iter_events():
    # Stream rows one at a time. The report only needs per-day totals and a row
    # count, so there is no need to hold the whole export (or per-customer
    # history copies of it) in memory -- that used to push the container past
    # its 1 GiB limit every night.
    with open(DATA) as f:
        yield from csv.DictReader(f)

def main():
    print(time.strftime("%Y-%m-%d %H:%M:%S"), "INFO nightly_report started", flush=True)
    totals = defaultdict(float)
    n_rows = 0
    for r in iter_events():
        totals[r["date"]] += float(r["amount"])
        n_rows += 1
    with open(os.path.join(os.path.dirname(__file__), "..", "data", "report.json"), "w") as f:
        json.dump({"days": totals, "audit_rows": n_rows}, f)
    print(time.strftime("%Y-%m-%d %H:%M:%S"), "INFO nightly_report finished", flush=True)

if __name__ == "__main__":
    main()
