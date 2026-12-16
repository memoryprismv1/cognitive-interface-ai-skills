I found what's causing the nightly OOM kills and fixed it. It isn't a memory leak in the server: it's the 03:00 `nightly_report` cron job, which runs in the same container.

**What the logs show**

- The API server's memory is flat. It sits at about 285–307 MB all day, every day, with no climb between restarts.
- Every kill in the last week follows the same pattern. `nightly_report started` is logged at 03:00, memory jumps 480 → 690 → 840 → 955 → 1010 MB, and the container is `OOMKilled (limit 1024 MiB)` at 03:10:14. Then it restarts and drops back to about 290 MB.
- `deploy/Dockerfile` runs `cron && python -m app.server` in one container, so the job and the server share the same 1 GiB limit. When the job pushes past it, the whole container is killed and the API goes down with it.

**The cause**

`jobs/nightly_report.py` loaded all of `events.csv` into memory. It then gave every row a `history` field holding a copy of *all* of that customer's rows. That's about 60k rows × about 40 copies each, so millions of copied rows. Nothing reads `history`: the report only uses the per-day totals and the row count.

On the current `events.csv`, the old job alone peaked at **616 MB**. Add the server's ~290 MB and you're at the 1 GiB limit. The export refreshes hourly, so production data at 03:00 is likely bigger and pushes it over.

**The fix** (only `jobs/nightly_report.py` changed)

- Removed the unused `history` copying.
- The job now reads the CSV one row at a time instead of loading it all into memory.

Results on the current data:
- Peak memory dropped from **616 MB to 12 MB**.
- `report.json` is **byte-for-byte identical** to what the old job wrote.

**Other things I noticed but didn't change**

- `app/server.py` has a response cache with no eviction (`_response_cache`). It isn't what's crashing you now, but it can grow without limit if traffic hits many different URLs. It also stores the `?page=N` URLs as separate entries, even though `list_bookings` ignores the page and always returns the first 50. So pagination doesn't actually work. A size cap and real paging would be worth adding.
- `deploy/crontab` runs `python -m jobs.healthcheck` every 15 minutes, but there's no `jobs/healthcheck.py` in the repo, so that entry probably fails every time.
- To be safe, consider running scheduled jobs in their own container or with their own memory limit. Then a heavy job can't take the API down.

Once this is deployed, check tomorrow's 03:00 run in `logs/app.log`. You should see `nightly_report finished` and no OOMKilled line.
