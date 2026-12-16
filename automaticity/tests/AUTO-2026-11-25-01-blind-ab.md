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

- **Content was kept in both conditions.** Only one reply missed a checklist item, and it was a skill-off reply. **The skill did not trade away substance for readability**, which is the risk its core rule warns about.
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

1. **Human readers:** timed reading plus comprehension questions on matched pairs.
2. **A harder baseline:** a dense source text such as a legal clause or an academic abstract, with "explain this exactly". Prediction: a bigger gain, and a higher risk of content loss.
3. **Interaction with other skills:** Automaticity's description says to use it on every reply. Test it alongside a skill that adds structure (such as Critical Thinking's ledger) to see whether they conflict.

---

## Addendum: re-grade from the limited-bandwidth reader's view (2026-11-25, after author clarification)

The author clarified that Automaticity is **not about simple readability**. A reply should not use up the bandwidth of a reader with limited cognitive capacity. It should leave them enough energy to *think*, without spending it on decoding or asking a string of follow-up questions about jargon and terms. The first grading used a general "hurried non-expert" lens, so the same 12 replies (same blind packets and key) were re-graded by a fresh blind grader acting as a reader with limited bandwidth (the grader prompt gave examples: a tired carer, someone with brain fog or ADHD, someone reading in a second language).

> **Author's correction (2026-11-26):** Automaticity is **not a second-language accommodation**. Its purpose, in the author's words, is: *"I deal with a lot of domains. I can't spend my cognitive bandwidth on domain learning, hence I need something which cleans up all the additional jargon and terminology baggage."* So the target reader is **a capable person who is a newcomer in whichever domain they have just stepped into**, and who should be able to move between domains without paying a learning tax each time. Attention goes on reasoning, not decoding. (Source: the author, quoting their own project chat; the screenshot is not included in the repository.)
>
> The working rules recorded there:
> - A small **cross-domain vocabulary** (the Memory Prism concept names) is allowed, because it is the one vocabulary the reader carries between fields.
> - Other domain jargon is translated into plain words. If a term is needed, it is used once and explained.
> - **Describe the mechanism in everyday words rather than the field's label.** For example, "cells can't keep their compartments sealed" instead of "loss of membrane integrity".
> - Cut words, never content.
>
> **Prior evidence from the Memory Prism project** (reported by the author; screenshot not included): an earlier Memory Prism test record (calcium–NFAT) had already called for a "vocabulary translation layer". In **both** of that project's blind tests, scorers marked Memory Prism answers down for **jargon overhead**. This is independent evidence that domain jargon has a measurable cost to readers, which is the problem Automaticity addresses. It does not by itself show that Automaticity removes that cost. That needs a before/after test on the same material.
>
> The second-language example in this grader's prompt was a mis-framing on the tester's part. The stop-word, re-read and follow-up counts below are still valid measures of the **domain-jargon load** the skill removes. Future tests should use the cross-domain newcomer framing and measure learning (see "Next useful probe" at the end).

For each reply the grader listed every **stop-word** (a term that needs looking up), every **re-read**, and every **follow-up question needed** before the reader could act, then rated the **bandwidth left** (1–5).

### Results

| Scenario | Ranking (best → worst) | Skill-on placings | Skill-off placings |
|---|---|---|---|
| A1 Cardiology letter | on, on, off, off | 1st, 2nd | 3rd, 4th |
| A2 Heat pump | on, on, off, off | 1st, 2nd | 3rd, 4th |
| A3 Mutex/semaphore | on, off, off, on | 1st, 4th | 2nd, 3rd |

| Total across 6 replies each | Stop-words | Follow-ups needed | Mean bandwidth left |
|---|---|---|---|
| Skill off | ~14.5 | ~8.5 | **3.71** |
| Skill on | ~11 | ~5.5 | **4.17** |

**Under the bandwidth lens the effect is clearer than in the first grading.** A2 moved from a split result to a clean sweep. Skill-on readers would need about 35% fewer follow-up questions.

### What costs this reader (from the grader's notes)

- **Unexplained extras** cost the most: "heart failure" and "non-invasive" dropped into the cardiology reply with no explanation (skill off); "ground-source" and "expansion valve" (skill off); P/V aliases and priority boosting (skill on, A3). The last is the one skill-on reply that ranked last. **Adding concepts the reader didn't need is the main failure, whichever condition produces it.**
- **Several-sentence paragraphs packed inside bullets** (both skill-off cardiology replies).
- **Analogies whose labels clash with the content**: a heading naming one analogy over text using another, or "a club of 3" next to code using 5.
- **Repeated dual units** (°C/°F everywhere).

### What helps this reader

- The answer in the first one or two lines.
- Every term explained in plain words **where it first appears**.
- One analogy per idea, used consistently.
- A few bold anchors on the key results.
- **Length was not the problem.** The longest cardiology reply ranked first because it was cut into small labelled pieces. Length cost bandwidth only when it came from **extra concepts**.

### Implication for the skill

The skill already says "use a technical term once, then say what it means". The re-grade suggests one addition would catch its own worst case (A3 skill-on B): **before adding a concept, ask whether this reader needs it to understand or act. If not, leave it out, even if it is correct and interesting.** In bandwidth terms, every extra concept is a withdrawal.

### Next useful probe: does it help novices learn? (added 2026-11-26)

Following the author's framing, the outcome to measure is **novice learning speed and transfer**, not reading ease:

1. Pick topics where the reader is a genuine newcomer, such as basic statistics or how DNS works.
2. Give matched novices (ideally human) either the skill-on or the skill-off explanation.
3. Measure three things: **time to understand**; a **transfer question** answered without looking back (applying the idea to a new case); and **follow-up questions asked**.
4. The prediction from the skill: skill-on readers reach the transfer answer sooner and with fewer jargon questions, at equal content.

A model grader can only simulate a novice. The author's other project is the stronger evidence, and it should be linked here when available.
