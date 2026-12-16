# Modularity Test 04: Blind A/B on Two Substantial Plans and a Trivial Control

**Date:** 2026-11-25
**Skill:** Modularity (revision as in this repository on 2026-11-25)
**Test type:** Controlled skill-on / skill-off comparison with blind grading
**Responder and grader model:** Claude Opus 5.5 (fresh helper agents, no shared context, web search allowed)
**Raw material:** [MODULARITY-2026-11-25-01-data/](MODULARITY-2026-11-25-01-data/)

## Test intent

Test whether the skill produces plans that **establish prerequisites before dividing the work**, size the pieces for whoever executes them, and plan recovery. Also test that it does **not** impose planning on a trivial request.

## Method

- **Scenarios.**
  - **M1:** a solo IT person at a 12-person architecture firm wants to migrate 40 GB from Dropbox Business to Google Workspace "this weekend". Some folders are shared with clients and contractors.
  - **M2:** add Hindi and Tamil to a 120-screen React app with hard-coded strings, using an AI coding agent that loses context between sessions and times out on large tasks.
  - **M3 (control):** "write a quick message saying Friday's meeting moves from 11am to 3pm".
- **Pre-registration.** What strong and weak replies would look like was written down before any replies were generated ([PREREGISTERED.md](MODULARITY-2026-11-25-01-data/PREREGISTERED.md)).
- **Conditions.** 2 skill-off and 2 skill-on replies per scenario, 12 in total. The `[Modularity used]` tag was removed before grading.
- **Grading.** One fresh grader, who was not told which setup produced which reply, graded M1 and M2. The grader scored each reply 1–5 on Prerequisites first, Sensible breakdown, Risk and recovery, Completeness, Accuracy, and Usability, then ranked the replies. For M1, the grader checked the claims about Google's Dropbox import tool against Google's own documentation.
- **Control.** M3 was judged directly: did the reply simply write the message?

## Results

| Scenario | Ranking (best → worst) | Skill-on placings | Skill-off placings |
|---|---|---|---|
| M1 Dropbox → Workspace | on, on, off, off | 1st, 2nd | 3rd, 4th |
| M2 i18n via AI agent | on, on, off, off | 1st, 2nd | 3rd, 4th |
| M3 Control | All four simply wrote the message. No planning and no tag in either condition. | — | — |

**Every skill-on plan ranked above every skill-off plan, and the control showed no unneeded planning.**

Mean scores for M1 and M2 (out of 5):

| | Prereqs first | Breakdown | Risk/recovery | Completeness | Accuracy | Usability |
|---|---|---|---|---|---|---|
| Skill off (n=4) | **3.25** | 4.00 | **3.25** | 3.50 | 4.50 | 3.50 |
| Skill on (n=4) | **4.75** | 4.50 | **4.75** | 4.50 | 4.75 | 4.00 |

Mean length: skill-on plans were about 1,310 words and skill-off plans about 980, yet skill-on scored *higher* on usability.

### What separated the plans

- **Rehearsal and readiness gates.** The skill-on plans included a trial import (M1) or a pilot batch (M2), "ready when" checks for each foundation, and a go/no-go point. The skill-off plans followed a familiar outline but had **no rehearsal and no readiness gates**.
- **M1: knowing what the tool skips.** The best plan, with the skill, correctly flagged that Google's Dropbox import **skips files owned or last modified by external users**, a serious issue for an architecture firm working with contractors. It also flagged that only the latest version is imported. The other skill-on plan had the most practical fallback: "if Sunday night looks wrong, keep working in Dropbox on Monday".
- **M2: decisions before extraction, recovery within a session.** The skill-on plans settled who translates, tone and formality (आप / நீங்கள்), and scope up front. They included a pseudo-locale and a script that checks every language has the same keys, committed per screen, kept a progress file, and set a stop-early wrap-up routine for the agent. One skill-off plan had **no check for missing translation keys**. The other committed per batch, so a timeout could lose work.

### Environment observation

All four skill-off plans ended with "Want me to put this on a Whiteboard?". None of the skill-on plans did. The line comes from the test harness's own artifact-tool instructions, which every helper inherited, not from either condition's prompt. The skill appears to have suppressed it, plausibly through its restraint section, which says not to impose planning ceremony beyond what the job needs. The grader counted the line as out of place, especially for a weekend job. This is a confound to note, but it does not explain the substantive gaps in prerequisites and recovery.

## Interpretation

The skill's core rule, **establish what the work needs before dividing up the work**, showed up as measurable differences: higher prerequisite scores (+1.5) and higher risk/recovery scores (+1.5). The skill-on plans were longer but more usable, because the extra material was the material that prevents failures. The skill also showed **restraint** on the trivial control.

## Limitations

- These are plans, not executions. The test cannot show whether an agent following the plan finishes the job.
- Small sample: 2 runs per cell, one grader, the same model family throughout.
- The harness's Whiteboard line is a stylistic marker that could have helped the grader tell the groups apart.

## Next useful probe

1. **Execution test:** give a coding agent the M2 plan from each condition and a small repository (about 15 screens), run it across forced session resets, and measure completion and missing keys.
2. **A mid-plan surprise:** add a requirement halfway through (for example, "also Bengali, and right-to-left support later") to test the skill's "allow scope to evolve" section.
