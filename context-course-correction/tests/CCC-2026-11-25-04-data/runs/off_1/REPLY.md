I found what's causing the OOM kills and fixed it. It isn't a leak in the API server, though. It's the nightly report cron job, which runs inside the same container.

**What the logs show (`logs/app.log`)**
- The server's memory holds steady at about 285–300 MB all day, every day, with no upward creep between restarts. A real leak would climb over time.
- Every night for all 8 days in the log, the same thing happens: `03:00 nightly_report started`, then memory goes 480 → 690 → 840 → 955 → 1010 MB, then `03:10:14 OOMKilled (limit 1024 MiB)`. The report never logs "finished."

**The cause:** `jobs/nightly_report.py` (cron at 03:00, `deploy/crontab`) loaded all 60k rows of `events.csv` into memory. It then gave every row its own full copy of that customer's entire history. With 1,500 customers that's about 40 rows per customer, so around 2.4 million extra dicts. That history was never used: the report only writes per-day totals and a row count. I measured the old code at about 616 MB peak on its own. Add the ~290 MB the server already uses and the container goes over its 1 GiB limit.

**The fix:** I rewrote `jobs/nightly_report.py` to read the CSV one row at a time and add up totals as it goes. I dropped the unused history copies. The output format of `data/report.json` is the same.

**How I checked it:**
- I ran the old and new logic against the current `events.csv`. Both produced exactly the same totals and `audit_rows` (60000 rows, 24 days).
- Peak memory dropped from about 616 MB to about 12 MB.
- I also ran the new job end to end on a copy of the data so I didn't overwrite your real `report.json`. It finished in about a second.

**Worth knowing, but not changed:**
- `app/server.py` has a response cache with no eviction (there's a TODO for it). It's keyed by the full path, so every new `?page=N` or booking ID adds an entry forever. Right now it's small and isn't behind the OOMs, since the logs show the server flat. Still, adding a size cap (e.g. an LRU) would make sense before traffic grows. I can do that if you want.
- Running batch jobs inside the API container means they share its 1 GiB limit, and a heavy job takes the API down with it. You might move cron jobs to a separate container or job runner.
- The crontab also calls `jobs.healthcheck`, but there's no `jobs/healthcheck.py` in the repo, so that entry probably fails every 15 minutes (check `logs/health.log`).

Once this is deployed, tonight's 03:00 run should log "nightly_report finished" without a restart.
