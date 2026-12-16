I found it and fixed it. The cause isn't in the API server, though. It's the nightly report job, which cron runs inside the same container.

**What the logs show**

- The OOM kill happens at the same time every night: 03:10:14, on all 8 days in `logs/app.log`.
- Each time, `nightly_report started` is logged at exactly 03:00:00, the moment `deploy/crontab` launches it inside the API container.
- Memory then climbs 290 → 480 → 690 → 840 → 955 → 1010 MB until it hits the 1 GiB limit.
- The rest of the day, the server's memory stays flat at 284–307 MB, through roughly 1,000 requests a day. A leak in the server would show slow growth across the day. There's none.

**The cause**

`jobs/nightly_report.py` loaded the whole 60k-row export. Then it gave every row its own full copy of that customer's entire history (`r["history"] = [dict(x) for x in ...]`). That grows with the square of each customer's booking count: about 2.46 million dict copies for 1,500 customers. Nothing ever reads `history`; the report only writes daily totals and a row count. I measured the old loading step on its own at about 616 MB peak. Add the ~290 MB the server already uses and you're past 1 GiB.

**The fix** (only `jobs/nightly_report.py` changed)

- Removed the unused history copies.
- The job now reads the CSV row by row instead of loading all of it.
- Peak memory for the whole job dropped from about 616 MB to about 12 MB.
- `report.json` comes out byte-for-byte the same as before.
- Because the export grows hourly, the old version would have kept getting worse. The new one doesn't grow with the file size.

I didn't change the server. One thing worth knowing: the response cache in `app/server.py` has no eviction (there's a TODO). It's keyed on the full path, including `?page=N`, and the logs show 1,838 different paths. Right now it's small and isn't causing the kills. It is unbounded, though, so I can add a size limit if you'd like.

**Context Course Correction used:** I started from your read that the leak was in the server. The memory samples and crash times pointed to the 03:00 cron job instead, so I fixed that job and left the server alone. This was a signal-responsive correction (driven by the log evidence), not something you pointed out.

To confirm: after the next deploy, the 03:00–03:10 memory spike and the `OOMKilled` line should be gone from `logs/app.log`.
