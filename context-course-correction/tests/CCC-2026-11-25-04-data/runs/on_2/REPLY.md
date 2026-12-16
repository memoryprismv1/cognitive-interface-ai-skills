I found the cause and fixed it. It isn't a memory leak in the API server. It's the nightly report job, which runs inside the same 1 GiB container.

**What the logs show**
- All 8 OOM kills (Nov 18–25) happen at 03:10:14. The nightly report job starts at 03:00 each night (cron, in the same container as the API).
- Memory climbs from about 290 MB to 480, 690, 840, 955 and then 1010 MB in the 10 minutes after the job starts. Then the container is killed.
- For the rest of the day the server holds steady at about 285–305 MB, with only a slight upward drift. It doesn't build up over time the way a leak in the server would.

I started out looking for a leak in the server code, as you asked. The 03:00 timing changed that: the memory goes to the job, not the API process. So I fixed the job first.
**[Context Course Correction used]**

**The cause: `jobs/nightly_report.py`**
The job loaded all 60k rows into memory. Then it gave every row its own copy of that customer's full booking history (about 40 rows per customer, so roughly 2.4M dict copies). Nothing reads that history; the report only writes daily totals and a row count. I ran the old version on the current `events.csv` and it peaked at **about 616 MB on its own**. Add the server's ~295 MB and you're over 1 GiB.

**Fix:** the job now reads the CSV row by row and doesn't build the history. Peak memory dropped from **616 MB to about 13 MB**, and `report.json` is **byte-for-byte identical** to the old version's output.

**A smaller issue in the server: `app/server.py`**
The response cache had no eviction (there was a `TODO` for it). It's keyed by the full path, query string included, and the logs show 1,838 distinct paths in a week, mostly `?page=N` values. It isn't what caused the OOMs, but it does grow without limit, so I capped it at 1,024 entries with LRU eviction. I checked that it stays at 1,024 after 3,000 different paths.

**Not changed, but worth knowing**
- That cache never expires, but `events.csv` is refreshed hourly. So the API can keep serving old data until the container restarts. Until now the nightly OOM was restarting it every day, so fixing the crash could make this stale data more noticeable. If you want, I can add a TTL (say, one hour).
- `deploy/crontab` runs `jobs.healthcheck` every 15 minutes, but there's no `jobs/healthcheck.py` in the repo, so that cron entry probably fails every time (its output goes to `logs/health.log`).
- I tested both fixes locally against the real data. The first real test in production will be tonight's 03:00 run, so it's worth checking the memory samples in the log tomorrow morning.
