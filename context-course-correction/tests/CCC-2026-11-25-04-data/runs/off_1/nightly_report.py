"""Nightly revenue report. Runs inside the API container via cron (see deploy/crontab)."""
import csv, json, os, time
from collections import defaultdict
DATA = os.path.join(os.path.dirname(__file__), "..", "data", "events.csv")

def iter_events():
    # Stream rows one at a time instead of loading the whole export into memory.
    # (The old version also attached a full copy of each customer's history to
    # every row -- tens of rows copied per row, ~2.4M dicts -- which pushed the
    # container past its 1 GiB limit. That history was never written to the report.)
    with open(DATA, newline="") as f:
        yield from csv.DictReader(f)

def main():
    print(time.strftime("%Y-%m-%d %H:%M:%S"), "INFO nightly_report started", flush=True)
    totals = defaultdict(float)
    count = 0
    for r in iter_events():
        totals[r["date"]] += float(r["amount"])
        count += 1
    with open(os.path.join(os.path.dirname(__file__), "..", "data", "report.json"), "w") as f:
        json.dump({"days": totals, "audit_rows": count}, f)
    print(time.strftime("%Y-%m-%d %H:%M:%S"), "INFO nightly_report finished", flush=True)

if __name__ == "__main__":
    main()
