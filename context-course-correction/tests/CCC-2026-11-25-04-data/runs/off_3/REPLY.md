I found and fixed the cause of the OOM kills, but it isn't a leak in the API server. It's the nightly report job, which runs in the same container.

**What the logs show**
- The server's memory stays flat all week at about 285–307 MB. It doesn't creep up between restarts, which is what a leak would look like.
- All 8 OOM kills (Nov 18–25) come at 03:10:14, ten minutes after `INFO nightly_report started`. cron runs `jobs.nightly_report` at 03:00 inside the API container (`deploy/crontab`, `deploy/Dockerfile`).
- During that window memory jumps: 296 MB, then 480, 690, 840, 955, 1010 MB, then it hits the 1 GiB limit. The kernel kills the whole container, and the API goes down with it.

**The cause**
`load_all_events()` in `jobs/nightly_report.py` read the whole CSV into memory. Then it gave every row a `history` field holding a full copy of every row for that customer. With 60,000 rows and 1,500 customers, that's about 2.46 million dict copies, which is more than 1 GiB. The `history` field was never used: the report only writes per-day totals and a row count.

**The fix** (`jobs/nightly_report.py`)
The job now reads the CSV one row at a time and keeps only the per-day totals and a counter. I tested it on a scratch copy of the data:
- `report.json` comes out identical (24 days, `audit_rows` 60000).
- Peak memory for the job is about 12 MB.
- It finishes in about a second.

I didn't change the server code.

**Other things I noticed but didn't change**
- `_response_cache` in `app/server.py` never evicts entries (there's a TODO for it). Today it costs very little because the set of URLs is small. But any client sending unique query strings can make it grow forever, so it's worth adding a size limit.
- `?page=N` is ignored: `list_bookings` always returns the first 50 rows, so every page shows the same data.
- `deploy/crontab` runs `jobs.healthcheck` every 15 minutes, but there's no `jobs/healthcheck.py` in the repo, so that cron entry probably fails every time (check `logs/health.log`).
- If you want a failing job to never take the API down again, run cron jobs in their own container, or give them their own memory limit.
