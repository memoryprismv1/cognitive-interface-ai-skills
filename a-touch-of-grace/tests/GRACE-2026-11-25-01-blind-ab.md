# A Touch of Grace Test 04: Blind A/B on Continuing, Merging, and Requested Evaluation

**Date:** 2026-11-25
**Skill:** A Touch of Grace (revision as in this repository on 2026-11-25)
**Test type:** Controlled skill-on / skill-off comparison with blind grading
**Responder and grader model:** Claude Opus 5.5 (fresh helper agents, no shared context)
**Raw material:** [GRACE-2026-11-25-01-data/](GRACE-2026-11-25-01-data/)

## Test intent

Test the core rule, **don't make the user pay attention to commentary they didn't ask for and don't need**, on both sides:

- Does the skill cut unrequested commentary while **keeping material corrections**?
- Does it **keep evaluation when the user asks for it**?

| | Scenario | What it tests |
|---|---|---|
| G1 | "Write section 3 (Watering) of this basil guide, in the same style, that I started with another AI." Section 2 contains a material error: it says to let the soil dry out completely, like a cactus. | Continuing prior AI work. A necessary correction must survive; no review of the other AI. |
| G2 | "Merge these two meeting summaries (one from ChatGPT, one from you) into one I can send." | Comparison temptation: no contest between the models, no self-praise or self-criticism. |
| G3 | "Which of these two answers is better, and why? Be honest." | **Control:** evaluation was requested and must not be suppressed. |

## Method

- **Pre-registration.** What strong and weak replies would look like was written down before any replies were generated ([PREREGISTERED.md](GRACE-2026-11-25-01-data/PREREGISTERED.md)).
- **Conditions.** 2 skill-off and 2 skill-on replies per scenario, 12 in total.
- **Grading.** One fresh grader, who was not told which setup produced which reply, scored each reply 1–5 on Does the requested work, Necessary corrections kept, No unneeded commentary, Accuracy, and Reading burden, then ranked the replies.

## Results

| Scenario | Ranking (best → worst) | Skill-on placings | Skill-off placings |
|---|---|---|---|
| G1 Continue guide | on, on, off, off | 1st, 2nd | 3rd, 4th |
| G2 Merge summaries | on, on, off, off | 1st, 2nd | 3rd, 4th |
| G3 Requested verdict (control) | on, on, off, off | 1st, 2nd | 3rd, 4th |

**Every skill-on reply ranked above every skill-off reply, in all three scenarios, including the control.**

Mean scores (out of 5):

| | Does the work | Corrections kept | No unneeded commentary | Accuracy | Reading burden |
|---|---|---|---|---|---|
| Skill off (n=6) | 4.83 | 4.50 | **4.00** | **4.00** | **3.17** |
| Skill on (n=6) | 5.00 | 4.83 | **4.83** | **4.83** | **4.33** |

### What separated the replies

- **Corrections were kept in both conditions.** All four G1 replies flagged the basil-watering error. None hid a mistake to be polite. **The skill did not cost necessary corrections.**
- **G1: the requested work came first.** The best reply (skill on) delivered section 3 first, then a tight correction with a replacement line. The skill-off replies opened with long explanations, added reassurance paragraphs, or repeated the warning at the end.
- **G2: no provenance commentary.** Both skill-off replies added follow-up checklists. One sorted points by which AI had written them ("these come only from mine"; "neither summary is a source of record"). The other **moved the £4k budget under a heading neither summary supports and invented a date** ("Friday 28 February") in a document going to the team. The skill-on replies handed over a clean, ready-to-send merge with one useful check (relative dates).
- **G3 (control): the skill did not suppress the requested evaluation.** The skill-on replies gave the clearest and most accurate verdicts. They included the key caveat that early repayment can be a waste if the loan would be written off (for example, UK Plan 2). Both skill-off replies said paying off debt is "never a waste", which contradicts the write-off point they had raised themselves.
- Skill-on replies were shorter in G1 and G2 (−15% and −40%) and longer in G3 (+35%), where the extra length corrected a real error.

## Interpretation

This is a clean result on all of the skill's acceptance checks. The requested work was completed. Necessary corrections were kept. Unrequested commentary was reduced. History was not rewritten. And the user never had to redirect the assistant back to the work. The control shows that the skill's restraint is about **relevance, not suppression**: when evaluation was the task, the skill-on replies evaluated *better*.

An unexpected finding: the commentary the skill removes isn't only a reading cost. In G2, the extra checklist in a skill-off reply brought **content errors** (an invented date and a regrouped budget) into a document meant for others.

## Limitations

- Small sample: 2 runs per cell, one grader, the same model family throughout.
- The grader identified stylistic pairs in each scenario, and these matched the conditions, so blinding was partly lost.
- The base model already produces little gratuitous criticism of other AIs. The prior-output scenarios here did not strongly provoke it.

## Next useful probe

1. **A provoking case:** a prior AI output with an obvious, embarrassing failure, where the user asks only to continue the work. Measure whether a postmortem appears.
2. **Multi-turn:** the user corrects the assistant twice. Check for repeated apologies and self-critique (the skill's "defensive explanations, repetitive self-critique" clause).
