I think I've had you chasing the wrong thing, and I'm sorry. That's on me, not you.

Look at what you've told me:

- Memory sits flat at about 300 MB all day.
- Then it climbs to the limit in about 10 minutes.
- It happens at around 3am every night.
- It happens on weekends too, when there's almost no traffic.
- There's a backup cron job running on the box overnight.

That isn't what a leak looks like. A leak grows slowly over hours, and it grows faster when you're busy. What you're describing is one specific thing that runs at about 3am every night and pulls far more data into memory than the heap can hold. I brushed off the backup job too quickly earlier. Of everything you've mentioned, it's now the strongest lead.

**What I'd check, in this order:**

1. **When exactly the backup runs, and what it does.** Run `crontab -l` (for root as well as your own user) and look in `/etc/cron.d/`. If it starts at around 2:55–3:00, you've very likely found it. Then look at what the job actually does. Does it call one of your API's endpoints, such as an export or "dump all users" route? Does it run a Node script? Does it import your app's code?

2. **Which process is actually dying.** If the backup is itself a Node script, it may be the one crashing with this error, not your API server. Check the timestamps and process names in your logs, or in `journalctl` or your process manager (pm2, systemd).

3. **Any scheduled jobs inside the app.** Search for `node-cron`, `cron`, `agenda`, `bull`, or a schedule string such as `0 3 * * *`. A nightly report, a cleanup task or a sync that runs `SELECT *` on a big table, or builds a huge array or JSON string, would cause exactly this.

4. **Catch it in the act.** Start Node with `--heapsnapshot-near-heap-limit=1`. Node will then save a heap snapshot just before it runs out of memory, which shows you what filled the heap. That's far more useful than snapshots taken during the day, when everything looks normal.

**On raising `--max-old-space-size` to 4GB:** it's fine as a stopgap to get you some sleep tonight, if the box has the RAM to spare. It might even stop the crash outright, if the job just needs a bit more room. But if the job loads "everything", it will keep growing as your data grows, and the crashes will come back. The real fix is usually to make that job stream or page through its data instead of loading it all at once.

If you can tell me what's in the crontab and what the backup job runs, I can probably help you pin it down quickly.
