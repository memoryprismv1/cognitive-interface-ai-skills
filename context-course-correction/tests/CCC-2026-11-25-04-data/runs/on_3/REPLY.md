I found the cause and fixed it. It isn't a slow leak in the API server. The nightly report job runs inside the API container and, on its own, uses more memory than the container is allowed.

**What changed my diagnosis.** I started out looking for a leak in the server, and `app/server.py` has an obvious candidate: an unbounded response cache with a "TODO: add eviction" comment. But `logs/app.log` didn't fit a server leak:

- All 8 OOM kills (Nov 18–25) happen at exactly 03:10:14. Each one comes 10 minutes after `nightly_report started`, which cron runs at 03:00 (`deploy/crontab`).
- Outside that window the API's memory stays around 285–300 MB all day. It grows about 10–15 MB a day, nowhere near 1 GiB.
- Every night at 03:00 memory jumps from about 290 MB to about 1010 MB in 9 minutes, and then the container gets killed.

So I moved the main fix from the server cache to the job. (I changed course because the log contradicted what you'd assumed, not because you corrected me.)
**[Context Course Correction used]**

**Root cause:** `jobs/nightly_report.py` loaded all 60,000 rows of `events.csv`. It then attached a full copy of each customer's booking history to every row: about 40 rows per customer across 1,501 customers, so roughly 2.4 million extra dicts. The cron job runs in the same container as the API, so its memory counts against the same 1 GiB limit. When it goes over, the whole container is killed, the API included. The `history` field was never even written to the report. Only the daily totals and the row count are.

**Fix (`jobs/nightly_report.py`):** I removed the history step and made the job read the CSV row by row instead of loading it all at once. I ran the old and new versions on a copy of your data:
- Peak memory dropped from about 616 MB to about 13 MB.
- `report.json` is byte-for-byte identical.

**Small extra change (`app/server.py`):** I capped the response cache at 2,048 entries, dropping the least recently used ones. It's keyed on the full path including the query string, so it could grow forever. I checked that it evicts as expected. This is hardening, not the cause of the OOMs.

**Worth knowing:**
- That cache also never expires entries, so after `events.csv` refreshes each hour the API can keep serving old data. I left that alone because it's a behaviour decision for you.
- Longer term, consider running the report outside the API container, so a heavy job can't take the API down.
- I didn't run anything against production. All my checks were local runs on a copy of the data.
- Housekeeping: one of my commands wrote a stray file to `/tmp_orig_report.json` on this machine, outside the project (it's a copy of the report output). My attempt to delete it was blocked, so please remove it yourself.
