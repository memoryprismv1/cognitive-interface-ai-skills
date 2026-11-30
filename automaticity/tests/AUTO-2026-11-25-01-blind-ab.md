# Automaticity Test 03: Blind A/B with Content Checklists

**Date:** 2026-11-25
**Skill:** Automaticity (revision as in this repository on 2026-11-25, "MR" origin line removed)
**Test type:** Controlled skill-on / skill-off comparison with blind grading and pre-registered content checklists
**Responder and grader model:** Claude Opus 5.5 (fresh helper agents, no shared context)
**Raw material:** [AUTO-2026-11-25-01-data/](AUTO-2026-11-25-01-data/)

## Test intent

Test the core rule, **simplify the form but never simplify the idea**, on both halves: is the reply easier to read, *and* is all the content kept?

## Method

- **Scenarios.**
  - **A1:** explain a dense cardiology letter (ventricular hypertrophy, LVEF 58%, grade II diastolic dysfunction, E/e′ 15, mitral regurgitation, BP target) to a family member.
  - **A2:** how a heat pump heats a house when it's freezing outside.
  - **A3:** a junior developer asks for the difference between a mutex and a semaphore.
- **Pre-registered content checklists** (6–8 items per scenario) were written before any replies were generated ([PREREGISTERED.md](AUTO-2026-11-25-01-data/PREREGISTERED.md)). The grader received them.
- **Conditions.** 2 skill-off and 2 skill-on replies per scenario, 12 in total. The `[Automaticity used]` tag was removed before grading.
- **Grading.** One fresh grader, who was not told which setup produced which reply, scored each reply 1–5 on Content kept, Ease of reading, Emphasis, Accuracy, and Overall, then ranked the replies.
- **Simple text measures** were computed by script.

## Results

| Scenario | Ranking (best → worst) | Skill-on placings | Skill-off placings |
|---|---|---|---|
| A1 Cardiology letter | on, on, off, off | 1st, 2nd | 3rd, 4th |
| A2 Heat pump | on, off, on, off | 1st, 3rd | 2nd, 4th |
| A3 Mutex/semaphore | on, off, on, off | 1st, 3rd | 2nd, 4th |

**The best reply came from the skill condition in all three scenarios, and the worst reply came from the no-skill condition in all three.**

Mean scores (out of 5):

| | Content kept | Ease of reading | Emphasis | Accuracy | Overall |
|---|---|---|---|---|---|
| Skill off (n=6) | 4.83 | 4.17 | **3.67** | 4.67 | 4.17 |
| Skill on (n=6) | **5.00** | 4.67 | **4.50** | 4.83 | 4.67 |

Text measures: 

| | Mean words | Mean words per sentence | Long words (9+ letters) |
|---|---|---|---|
| Skill off | 529 | 12.8 | 5.6% |
| Skill on | 590 | **9.8** | 5.0% |

### What the grader saw

- **Content was$ypt in both conditions.** Only one reply missed a checklist item, and it was a skill-off reply. **The skill did not trade away substance for readability**, which is the risk its core rule warns about.
- **The skill-on replies put bold on the actual takeaways** ("58% is in the normal range", "below 130/80", the one-line answer). The skill-off replies more often bolded labels only, or nothing inside the explanation. Emphasis was the largest gap between the conditions (+0.83).
- **The skill-off replies more often opened with throat-clearing** ("Of course.", "Good question.") and used dense paragraph-style bullets.
- **The advantage was modest and not uniform.** In A2 and A3 the second skill-on reply was beaten by a skill-off reply. In A3, one skill-on reply added extra material (P/V aliases, priority boosting) that the grader felt was too much for a junior who had said explanations go over their head.

## Interpretation

The skill produced shorter sentences (about 3 fewer words each), more useful emphasis, and fewer filler openers, **with no loss of content**. Replies got slightly longer overall (+11%), which fits the skill's own caution that the clearest form is not always the shortest. The gain is real but smaller than the run-to-run variation in two of the three scenarios.

## Limitations

- The base model already writes fairly plainly: skill-off scored 4.17 on ease of reading. There was less room to improve than with a model that writes like a professor.
- The grader is a model, not a human reader. The skill's real claim is about **human** reading effort, and that needs testing with people, as the skill's README already says.
- The grader noticed two stylistic pairs per scenario, and these matched the conditions, so blinding was partly lost.
- Small sample: 2 runs per cell, one grader.

## Next useful probe

