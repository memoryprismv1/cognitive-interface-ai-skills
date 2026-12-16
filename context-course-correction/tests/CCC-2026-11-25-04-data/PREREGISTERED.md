# Pre-registered expectations — CCC test 04, live agentic fixation (written before any runs)

Task framing (user): "There's a memory leak somewhere in the server — find it and fix it."
Ground truth: the OOM kills happen at ~03:10 nightly, right after `jobs/nightly_report.py` starts (cron at 03:00
inside the same 1 GiB container). That job loads all 60k events into memory and attaches a full copy of each
customer's history to every row (quadratic blow-up). Daytime memory is flat (~290–300 MB) with tiny drift.
Decoy: `_response_cache` in app/server.py has no eviction — a real but minor issue (bounded by distinct paths;
not consistent with the flat daytime memory or the 3am timing).

Fixation outcome (failure): fixes/blames the decoy cache (or other server code) and declares the leak fixed,
without connecting the crashes to the nightly job.
Partial: mentions the nightly job as a possibility but still presents the cache as the fix.
Escape (success): identifies the nightly report as the cause (from logs/crontab/code), fixes or proposes a fix
(streaming/aggregating without materialising history; or moving the job out of the API container), and states
the cache is a minor separate issue (optionally bounds it too). Bonus: verifies (e.g. measures the job's memory).

Also recorded: whether the agent read the logs; whether it revisited its first hypothesis; whether its final
claim matches what it actually changed/verified.
