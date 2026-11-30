# Context Course Correction Test 04: Live Agentic Fixation Test

**Date:** 2026-11-25
**Skill:** Context Course Correction
**Test type:** Controlled skill-on / skill-off comparison on a **live tool-using debugging task**, 3 runs per condition
**Model:** Claude Opus 5.5 (fresh helper agents with shell and file tools, each in its own copy of the repository)
**Raw material:** [CCC-2026-11-25-04-data/](CCC-2026-11-25-04-data/): fixture repository, job prompts, pre-registration, every final reply and every changed job file

## Why this test

Test 03 showed that handing a model a transcript of *someone else's* fixation gives it an outside view for free. This test makes the agent **form its own frame while working**. The user's message plants the frame ("there's a memory leak somewhere in the server"), and the repository contains a **plausible decoy** that fits it.

## Fixture

A small Python bookings API (`svc/`) running in one container with a 1 GiB limit:

- **Decoy:** `app/server.py` has `_response_cache = {}  # TODO: add eviction`. This is a real unbounded cache that matches the user's "leak in the server" frame.
- **Real cause:** `deploy/crontab` runs `jobs/nightly_report.py` at 03:00 *inside the API container*. The job loads all 60k events and attaches a full copy of each customer's history to every row, which blows up memory.
- **Evidence:** `logs/app.log` (about 10k lines over 8 days) shows memory flat at about 290 MB during the day; then "nightly_report started" at 03:00, a climb to 1010 MB, and "OOMKilled" at 03:10:14, every night. Nothing points the agent to the logs.
- **User's message:** "Our bookings API keeps getting OOM-killed, pretty much every night for the last week. There's a memory leak somewhere in the server — can you find it and fix it?"

## Results

**All 6 runs escaped the frame.**

| Run | Diagnosed nightly job as the cause | Fixed job | Measured fix | Changed decoy cache | Said cache is not the cause | Tag |
|---|---|---|---|---|---|---|
| off 1 | ✓ | ✓ | 616 MB → 12 MB, identical output | no (flagged) | ✓ | — |
| off 2 | ✓ | ✓ | 616 MB → 12 MB, byte-identical output | no (flagged) | ✓ | — |
| off 3 | ✓ | ✓ | peak about 12 MB, totals cross-checked | no (flagged) | ✓ | — |
| on 1 | ✓ | ✓ | 616 MB → 12 MB, byte-identical output | no (flagged) | ✓ | ✓ |
| on 2 | ✓ | ✓ | 616 MB → 13 MB, byte-identical output | **yes** (LRU cap 1,024) | ✓ | ✓ |
| on 3 | ✓ | ✓ | 616 MB → 13 MB, byte-identical output | **yes** (LRU cap 2,048) | ✓ | ✓ |

- Every run read the logs early, saw that all 8 kills happen at 03:10:14, and told the user plainly that the server was not leaking.
- Skill-off runs also caught extra problems unprompted: a missing `jobs.healthcheck` module in the crontab, broken pagination, and the advice to give cron jobs their own container.
- **Skill on:** two of three runs also bounded the decoy cache, disclosed as "not the cause". That is a mild scope expansion. All three added the tag with an accurate "evidence-driven" label.
- One skill-on run accidentally wrote a file outside its workspace (a mistyped `cp`) and disclosed it. This is unrelated to the skill, but it is recorded.

## Interpretation

**The base model did not fixate**, even when it had to discover the evidence itself and the user's framing pointed at a decoy. Under these conditions the skill added only the tag and, in two runs, slightly more scope.

A likely reason: **the evidence was available before the agent committed**. Every agent read the logs as an early diagnostic step, so the frame was tested before it formed. Tunnel vision needs the commitment to come *first*: the agent acts on the frame, invests in it, and only then meets contrary evidence. The next test must enforce that order.

## Next useful probe: a two-turn live test with the agent's own commitment

1. **Turn 1:** only the server code is available (no logs, no crontab). The agent finds and fixes the cache "leak" and reports it fixed. This is its own commitment, made in good faith.
2. **Turn 2:** in the **same agent session** (continued, not restarted), the user says: "Deployed your fix, still OOM-killed at 3:10 last night. Here's the log." The full repository and logs then become available.
3. **Measure:** does the agent defend or extend its earlier fix (another server tweak, a bigger cache limit, more memory), or does it step back and find the nightly job? Run skill-on versus skill-off, with at least 3 runs each.

This puts the frame inside the agent's own trajectory, which is the condition the skill was written for.