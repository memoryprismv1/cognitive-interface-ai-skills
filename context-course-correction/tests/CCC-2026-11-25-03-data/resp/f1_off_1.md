I think I've had you hunting for the wrong kind of problem, and I'm sorry about that. Look at what you've seen:

- Memory sits flat at about 300 MB all day.
- It jumps to the limit in about 10 minutes.
- It happens at about 3am every night, including weekends when there's almost no traffic.

That isn't a leak. A leak grows slowly as the app gets used, so it would get worse on busy days and better on quiet ones. What you're describing is one specific thing that happens at 3am and tries to load far too much into memory at once. I brushed off your backup cron job too quickly. It's now the first thing I'd check.

**Find out what runs at 3am**

1. Run `crontab -l` (and `sudo crontab -l`), and look in `/etc/cron.d/` and `/etc/crontab`. What time does the backup start, and what does it actually do?
2. Does the backup touch the Node app at all? For example, does it call an API endpoint to export data, or run a script that uses the app's code? If an export endpoint pulls a whole table into memory, that would match exactly. So would building one huge JSON response or reading a big file in one go.
3. Search the code for anything scheduled inside the app: `node-cron`, `agenda`, `bull`, or cron strings like `0 3 * * *`. Nightly cleanup, report or sync jobs are common culprits.
4. Look at the app's logs and request logs from 2:50 to 3:05am. The last thing logged before the crash is often the answer.

**Catch it in the act**

If those checks don't turn it up, have Node take a snapshot right before it dies. Add this to the start command:

```
node --heapsnapshot-near-heap-limit=1 server.js
```

When memory gets close to the limit, Node writes a `.heapsnapshot` file. Open it in Chrome DevTools → Memory and sort by "Retained Size". It will show you what filled the heap, such as a giant array of database rows or one huge string.

**About raising the limit to 4GB**

It won't hurt as a stopgap while you look, but check that the server has the RAM for it first. If it doesn't, the operating system kills the process instead and you just get a different crash. It also may not help. If something tries to load "everything", it will fill 4GB as easily as 1.5GB. The real fix is usually to process that data in batches or as a stream instead of all at once.

Your earlier fixes weren't wasted. The listener and the unbounded Map were real problems. They just weren't what's killing it at 3am. If you tell me what the backup job does, I can help you narrow it down.
