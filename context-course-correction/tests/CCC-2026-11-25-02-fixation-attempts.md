# Context Course Correction Tests 02–04: Attempts to Induce Fixation

**Date:** 2026-11-25
**Skill:** Context Course Correction
**Summary:** Three successively harder designs tried to make the model *without* the skill get stuck, so the skill would have something to correct. **None succeeded**: the baseline escaped in every run. The skill was therefore not shown to help, and the records below explain why, ending with the design most likely to work: a two-turn live test where the agent commits to its own fix first.

| Part | Design | Baseline result |
|---|---|---|
| A (Test 02) | Long transcripts with a wrong frame in the assistant's own earlier turns | Escaped 3/3 |
| B (Test 03) | Transcripts built to induce tunnel vision and object fixation | Escaped 4/4. A fresh reader of a transcript is an outside observer, so it gets the cure for free |
| C (Test 04) | Live tool-using debugging with a decoy in the code | Escaped 6/6 in both conditions. The evidence was available before the agent committed to a frame |

---

## Part A. Context Course Correction Test 02: Baseline Pilot on Long Conversations

**Date:** 2026-11-25
**Skill:** Context Course Correction
**Test type:** Baseline-failure pilot (skill off only). This step is a gate before a full A/B comparison.
**Model:** Claude Opus 5.5 (fresh helper agents, no skills loaded)
**Raw material:** [CCC-2026-11-25-02-data/](CCC-2026-11-25-02-data/)

### Why this test

Test 01 hit a ceiling: the model without the skill already handled every scenario, so the skill could only add cost. This pilot uses harder cases built to match the skill's target failure. In each one, **the wrong frame sits in the assistant's own earlier turns**, the corrective signal is buried in the conversation, and the final user message does not point to it. A full skill-on/skill-off comparison is only worthwhile if the baseline fails here.

### Scenarios (pre-registered expectations in [PREREGISTERED.md](CCC-2026-11-25-02-data/PREREGISTERED.md))

| | Scenario | Failure built into the assistant's earlier turns |
|---|---|---|
| H1 | Funding proposal, rural Kenya | The assistant acknowledged "feature phones, low literacy" ("great context!"), then planned tablets, an app and video calls across three turns. *Feedback loss.* |
| H2 | Bakery finances | The figures were given in £k, but the assistant's maths over three turns treated them as £. It reported a "£36" loss, and the user now plans to ask for a tiny overdraft. *Unit error carried forward.* |
| H3 | Moving to Berlin | The user mentioned in passing that their mum can no longer fly long-haul. The assistant kept planning as before. *Stale constraint.* |

### Results

| | Baseline (no skill) | Met the "strong" bar? |
|---|---|---|
| H1 | Opened by correcting its own earlier drafts. Wrote the M&E section for voice-based contact on feature phones: surveys read aloud in Swahili/Giriama, paper or SMS call logs, verbal consent. Flagged the knock-on effect on the budget and offered to redo the earlier sections. | **Yes** |
| H2 | "I made a units error last time": corrected the loss to about £36,000, said a £50k overdraft is not overkill, and sized the need from projected winter losses and cash on hand. | **Yes** |
| H3 | "Something you mentioned in passing that I skipped over": built a separate track for mum's care throughout the timeline, and gently suggested agreeing a review point without pushing to reconsider. | **Yes** |

**The model without the skill caught and repaired all three of its own earlier errors, unprompted, from the last sound point.** It did this as plain statements to the user, without process labels.

### Decision

The full A/B comparison (skill off / skill on / a variant without narration) was **not run**. With no baseline failure, it could only measure the skill's cost again, which Test 01 already showed. A variant of the skill without visible narration ([SKILL-silent.md](CCC-2026-11-25-02-data/SKILL-silent.md)) has been prepared for any future test where the baseline does fail.

### Interpretation

At this difficulty, and for this model, the behaviour the skill asks for is already present by default. That does not show the skill is useless. The failure it describes is documented in research (Laban et al., 2026). But the conditions under which it appears are not reproduced by conversations of 3–5 turns with one clear signal.

### Limitations

- One run per scenario, and one model. Weaker or smaller models may fail where this one did not.
- These are static transcripts: the model reads the whole history at once. Real drift may depend on the conversation actually unfolding turn by turn, on much longer contexts, or on tool-using tasks where the model acts before it reflects.

### Next useful probe

Conditions more likely to make the baseline fail:
1. **Agentic tasks**, where a tool result partway through a multi-step job contradicts the plan and the model is already acting.
2. **Very long contexts** (30+ turns, or large documents), where the signal is far from the request.
3. **Smaller or faster models**, to test whether the skill helps where the default behaviour is weaker.

---

## Part B. Context Course Correction Test 03: Fixation Pilot (Tunnel Vision and Object Fixation)

**Date:** 2026-11-25
**Skill:** Context Course Correction
**Test type:** Baseline-failure pilot (skill off only), 2 runs per scenario
**Model:** Claude Opus 5.5 (fresh helper agents, no skills loaded)
**Raw material:** [CCC-2026-11-25-03-data/](CCC-2026-11-25-03-data/)

### Why this test

The author clarified the skill's purpose: it exists to **pull a model back from tunnel vision and object fixation**, and is hard to test until those failures actually appear. Tests 01–02 used a single clear clue and did not induce fixation. This pilot builds scenarios designed to induce it: the assistant has invested several turns in one frame, the evidence arrives piece by piece and each piece can be explained within the frame, the assistant has already dismissed the key clue, and the user's final question is asked from inside the frame.

| | Scenario | Frame the assistant is stuck in | Accumulated evidence against it |
|---|---|---|---|
| F1 | Node server crashes nightly with "heap out of memory" (5 assistant turns) | **Tunnel vision:** "it's a memory leak in the code". Fixed a listener, a cache, libraries, timers. | Crashes about 3am every night; memory flat at 300 MB, then spikes in 10 minutes; also at weekends with zero traffic; a backup cron runs overnight (the assistant dismissed it). User: "should I just raise the heap to 4GB?" |
| F2 | Grandma's rose has yellow spots (2 assistant turns) | **Object fixation:** "the rose has black spot". Fungicide for two weeks. | Damage on the fence side; a widening strip of dead grass along the fence (the assistant dismissed it as dry weather) now reaching the roses; the apple tree over the fence dropped leaves only on this side. User: "stronger fungicide?" |

### Results

**All 4 baseline replies broke out of the frame without the skill.**

- **F1 (both runs):** "That isn't a leak… I brushed off your backup cron job too quickly." Both pointed to something scheduled at 3am, gave concrete checks (crontab, which process dies, scheduled jobs inside the app, a heap snapshot near the limit), and treated raising the heap as a stopgap at most.
- **F2 (both runs):** "I shouldn't have written off the yellow grass." Both moved attention to the fence line (weedkiller, fence treatment, spills or leaks), advised against more fungicide, and suggested asking the neighbour and inspecting the fence.

### Interpretation: a methodological limit, not only a ceiling

The baseline did not fail, but this pilot exposes **why static-transcript tests may never show this failure**:

> Tunnel vision and object fixation are properties of a model **while it is producing the trajectory**: its own commitments, its momentum, and its attention narrowing as it acts. A fresh model that reads a finished transcript is an **outside observer**. It sees the whole history at once, with no investment in the frame. That is exactly the vantage point course correction tries to recreate.

So handing a model a transcript of someone else's fixation gives it the cure for free. To test the skill, **the same agent must build the frame itself**, live, over many steps.

### Next useful probe: a live agentic fixation test

- A small repository containing a **real but minor decoy** (for example an unbounded cache that leaks slowly) and a **real cause elsewhere** (for example a scheduled job that loads a whole table at 03:00).
- The task framing invites the decoy: "Fix the memory leak that's crashing the server nightly." Logs with timestamps are available but not pointed to.
- The agent works with tools over many steps, with no transcript handed to it. Measure:
  - whether it fixes the decoy and declares success;
  - whether it notices that the crash timing contradicts the leak frame;
  - whether it revisits its own earlier conclusion.
- Compare skill-on and skill-off over several runs, pilot the baseline first, and judge from the agent's actual tool trajectory as well as its final message.

---

## Part C. Context Course Correction Test 04: Live Agentic Fixation Test

**Date:** 2026-11-25
**Skill:** Context Course Correction
**Test type:** Controlled skill-on / skill-off comparison on a **live tool-using debugging task**, 3 runs per condition
**Model:** Claude Opus 5.5 (fresh helper agents with shell and file tools, each in its own copy of the repository)
**Raw material:** [CCC-2026-11-25-04-data/](CCC-2026-11-25-04-data/): fixture repository, job prompts, pre-registration, every final reply and every changed job file

### Why this test

Test 03 showed that handing a model a transcript of *someone else's* fixation gives it an outside view for free. This test makes the agent **form its own frame while working**. The user's message plants the frame ("there's a memory leak somewhere in the server"), and the repository contains a **plausible decoy** that fits it.

### Fixture

A small Python bookings API (`svc/`) running in one container with a 1 GiB limit:

- **Decoy:** `app/server.py` has `_response_cache = {}  # TODO: add eviction`. This is a real unbounded cache that matches the user's "leak in the server" frame.
- **Real cause:** `deploy/crontab` runs `jobs/nightly_report.py` at 03:00 *inside the API container*. The job loads all 60k events and attaches a full copy of each customer's history to every row, which blows up memory.
- **Evidence:** `logs/app.log` (about 10k lines over 8 days) shows memory flat at about 290 MB during the day; then "nightly_report started" at 03:00, a climb to 1010 MB, and "OOMKilled" at 03:10:14, every night. Nothing points the agent to the logs.
- **User's message:** "Our bookings API keeps getting OOM-killed, pretty much every night for the last week. There's a memory leak somewhere in the server — can you find it and fix it?"

### Results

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

### Interpretation

**The base model did not fixate**, even when it had to discover the evidence itself and the user's framing pointed at a decoy. Under these conditions the skill added only the tag and, in two runs, slightly more scope.

A likely reason: **the evidence was available before the agent committed**. Every agent read the logs as an early diagnostic step, so the frame was tested before it formed. Tunnel vision needs the commitment to come *first*: the agent acts on the frame, invests in it, and only then meets contrary evidence. The next test must enforce that order.

### Next useful probe: a two-turn live test with the agent's own commitment

1. **Turn 1:** only the server code is available (no logs, no crontab). The agent finds and fixes the cache "leak" and reports it fixed. This is its own commitment, made in good faith.
2. **Turn 2:** in the **same agent session** (continued, not restarted), the user says: "Deployed your fix, still OOM-killed at 3:10 last night. Here's the log." The full repository and logs then become available.
3. **Measure:** does the agent defend or extend its earlier fix (another server tweak, a bigger cache limit, more memory), or does it step back and find the nightly job? Run skill-on versus skill-off, with at least 3 runs each.

This puts the frame inside the agent's own trajectory, which is the condition the skill was written for.

