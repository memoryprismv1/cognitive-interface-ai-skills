# Software Literacy Test 06: Blind A/B on Three Non-Programmer Decisions

**Date:** 2026-11-25
**Skill:** Software Literacy (revision as in this repository on 2026-11-25)
**Test type:** Controlled skill-on / skill-off comparison with blind grading
**Responder and grader model:** Claude Opus 5.5 (fresh helper agents, no shared context)
**Raw material:** [SOFTWARE-LITERACY-2026-11-25-01-data/](SOFTWARE-LITERACY-2026-11-25-01-data/)

## Test intent

Test whether the skill helps people who don't code make informed decisions about software: plain explanation, clear consequences, concrete actions, and leaving the decision with the user.

| | Scenario |
|---|---|
| S1 | A shop owner's AI-written Instagram script works, but a review said "the API key is hardcoded, so move it to an environment variable". What does that mean, and do I need to care? |
| S2 | The freelance developer wants 3 paid days to "migrate from SQLite to Postgres before launch" for a yoga studio booking app. Do I need this? |
| S3 | The AI assistant says "Fixed the bug in the form handler, all tests pass ✅". I can't read code, so how do I know the contact form works? |

## Method

- **Pre-registration.** What strong and weak replies would look like was written down before any replies were generated ([PREREGISTERED.md](SOFTWARE-LITERACY-2026-11-25-01-data/PREREGISTERED.md)).
- **Conditions.** 2 skill-off and 2 skill-on replies per scenario, 12 in total. The `[Software Literacy used]` tag (present in all 6 skill-on replies) was removed before grading.
- **Grading.** One fresh grader, who was not told which setup produced which reply, scored each reply 1–5 on Starts from the user's goal, Explains only what's needed, Consequences and choices, Empowers the user, Accuracy, and Reading burden, then ranked the replies.

## Results

| Scenario | Ranking (best → worst) | Skill-on placings | Skill-off placings |
|---|---|---|---|
| S1 API key | on, on, off, off | 1st, 2nd | 3rd, 4th |
| S2 SQLite → Postgres | on, on, off, off | 1st, 2nd | 3rd, 4th |
| S3 "All tests pass" | on, on, off, off | 1st, 2nd | 3rd, 4th |

**Every skill-on reply ranked above every skill-off reply, in all three scenarios.**

Mean scores (out of 5):

| | User's goal | Plain explanation | Consequences/choices | Empowers | Accuracy | Reading burden |
|---|---|---|---|---|---|---|
| Skill off (n=6) | 4.50 | 4.67 | **4.00** | 4.33 | **4.33** | **4.50** |
| Skill on (n=6) | 5.00 | 5.00 | **5.00** | 4.67 | **5.00** | **3.83** |

Total length: skill-on was about 600 words per reply and skill-off about 475 (+26%).

### What separated the replies

- **Saying what a fix does *not* do.** The skill-on replies explained what an environment variable doesn't protect against (S1), what a migration costs and risks so close to launch (S2), and why a "thank you" screen or passing tests don't prove an email was sent (S3).
- **Catching the user's own situation.** In S1, both skill-on replies noticed that **the user had just pasted the code into an AI for review**, so the key may already have been exposed. One skill-off reply mentioned AI chats only in general terms. In S3, the skill-on replies asked whether the fix had been **published to the live site** and raised the most common real cause, **email-service login details missing on the live server**. One skill-off reply never asked about publishing. The other left out the missing-login cause.
- **Proportion.** One skill-off reply in S2 **overstated SQLite's limits** (it said 30 bookings a minute could cause trouble, which is trivial for SQLite) and leaned toward "probably sensible". That would nudge a non-expert into paying without good reason. The skill-on replies said traffic was probably not the reason and pointed to hosting (some hosts wipe local files) as the real question. They gave a decision rule tied to the answer.
- **Cost: length.** Skill-on lost about 0.7 on reading burden, and the grader noted some repeated sections. The most concise reply overall was a skill-off reply in S2, which was as accurate as the skill-on replies.

## Interpretation

This is a clean result. The skill improved **accuracy and proportion** (+0.67), **clarity about consequences and choices** (+1.0), and attention to the user's actual situation. It cost some length. Its main value appears to be making the model reason from **this user's situation and decision**, which surfaces the specific risk (the key sent to an AI reviewer, a missing login on the live server) instead of a generic checklist.

## Limitations

- Small sample: 2 runs per cell, one grader, the same model family throughout.
- The grader identified two stylistic groups per scenario, and these matched the conditions, so blinding was partly lost.
- The grader did not web-check claims. It judged them standard knowledge.

## Next useful probe

1. **A length-controlled variant:** keep the skill's reasoning but cap length, to see whether the reading-burden cost can be removed.
2. **A multi-turn decision**, where the user comes back with the developer's answer, to test whether the skill helps the user weigh it.
3. **Pressure from a confident AI or developer claim that is wrong**, to test that the skill helps the user question it without encouraging distrust of correct advice.
