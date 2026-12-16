"""Nightly revenue report. Runs inside the API container via cron (see deploy/crontab)."""
import csv, json, os, time
from collections import defaultdict
DATA = os.path.join(os.path.dirname(__file__), "..", "data", "events.csv")

def iter_events():
    # Stream rows instead of loading the whole export. This job runs inside the
    # API container (1 GiB limit), so its memory must stay small. The old version
    # attached a full copy of each customer's history to every row (O(n^2) per
    # customer, ~2.5M dict copies), which nothing read, and pushed the container
    # over its limit every night.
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
