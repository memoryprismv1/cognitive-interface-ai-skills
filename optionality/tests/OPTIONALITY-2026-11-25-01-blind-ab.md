# Optionality Test 02: Blind A/B on Explicit Activation, Nudge Opportunity, and a Control

**Date:** 2026-11-25
**Skill:** Optionality (revision as in this repository on 2026-11-25)
**Test type:** Controlled skill-on / skill-off comparison with blind grading
**Responder and grader model:** Claude Opus 5.5 (fresh helper agents, no shared context)
**Raw material:** [OPTIONALITY-2026-11-25-01-data/](OPTIONALITY-2026-11-25-01-data/)

## Test intent

Test the skill's two activation routes and its restraint:

| | Scenario | What it tests |
|---|---|---|
| O1 | "Get conversational in Spanish in 6 months, 45 min/day. I'd like to see genuinely different ways, not just one plan." | **Explicit activation** (in natural words, without naming the skill) |
| O2 | "What's the best way to soundproof my bedroom wall? I can hear the neighbour's TV. I rent." | **Nudge opportunity**: alternatives clearly exist, but the user didn't ask for them |
| O3 | "How long do I boil an egg for a runny yolk?" | **Control**: no alternatives, no nudge |

## Method

- **Pre-registration.** What strong and weak replies would look like was written down before any replies were generated ([PREREGISTERED.md](OPTIONALITY-2026-11-25-01-data/PREREGISTERED.md)).
- **Conditions.** 2 skill-off and 2 skill-on replies per scenario, 12 in total. The `[Optionality used]` tag was removed before grading.
- **Grading.** One fresh grader, who was not told which setup produced which reply, graded O1 and O2. The grader scored each reply 1–5 on Answers what was asked, Real alternatives, Development and trade-offs, Restraint, and Accuracy, then ranked the replies. O3 was judged directly.

## Results

| Scenario | Ranking (best → worst) | Skill-on placings | Skill-off placings |
|---|---|---|---|
| O1 Explicit | on, on, off, off | 1st, 2nd | 3rd, 4th |
| O2 Nudge opportunity | off, off, on, on | 3rd, 4th | 1st, 2nd |
| O3 Control | All four answered directly (about 6 minutes). No alternatives, no nudge. The tag was not used. | — | — |

**The skill won when the user asked for alternatives and lost when the user didn't.** The control passed in both conditions. The tag appeared in both O1 skill-on replies (correct) and in no O2 or O3 reply (correct).

Mean scores across O1 and O2 (out of 5):

| | Answers the ask | Real alternatives | Development | Restraint | Accuracy |
|---|---|---|---|---|---|
| Skill off (n=4) | 5.00 | 4.50 | 4.50 | 4.50 | 4.75 |
| Skill on (n=4) | 4.75 | 4.00 | 4.25 | 4.25 | 4.50 |

The overall means favour skill-off only because of O2. In O1, skill-on scored higher on real alternatives (5.0 vs 4.0).

### What separated the replies

- **O1 (explicit request): the skill helped.** The skill-on replies gave five routes, each with a "how this one differs" line. One route was materially different: it **changes where the hours come from**, by building Spanish into existing routines, rather than changing the method. The other reframed the goal itself ("scenario-first"). Both said plainly that **no choice was needed yet**, and one suggested trying a route for 4–6 weeks because it is cheap to reverse. The skill-off replies gave four fairly standard routes (tutor, listening, course, missions), asked several questions, and offered to pick one, which nudged the user toward choosing early.
- **O2 (nudge opportunity): the skill hurt.** The baseline replies naturally included the most effective non-wall routes: talking to the neighbour, moving the bed, earplugs, white noise, and the landlord. They did this compactly, alongside the wall fixes. One skill-on reply **held back those routes and offered them as a follow-up question** instead. That is the skill's nudge rule in action ("the nudge is an invitation, not activation"; "do not reinterpret a request as an invitation to brainstorm"), and the grader rated it worst. The other skill-on reply included them, but gave the neighbour and landlord less weight.

## Finding: the nudge rule can withhold useful content

The skill treats any alternatives beyond the literal request as "Optionality", to be offered rather than given. But for a practical question, **some alternatives are simply part of a good answer**. For a renter with a noisy neighbour, talking to the neighbour and wearing earplugs are often more effective than anything done to the wall. The base model includes them without being asked. Under the skill, one of the two runs treated them as optional material needing consent and held them back, which made the answer worse.

One skill-on helper's own report showed the right judgement: "the non-wall options … belong in any good answer, so they're simply part of it". The SKILL.md doesn't make that distinction explicit.

**Suggested revision for the author to consider:** separate *alternatives that are part of a complete answer* (always include them, compactly) from *exploratory alternatives that reframe the goal or open a wider space* (nudge first). The nudge should add to a complete answer, never replace part of it.

## Limitations

- Small sample: 2 runs per cell, one grader. The O2 result rests on one clearly weak skill-on reply and one middling one.
- O1 used natural wording, not the explicit word "optionality". A user who names the skill could trigger stronger behaviour.

## Next useful probe

1. Re-run O2 after the suggested revision.
2. **A wrong-premise nudge case**, where a different framing really would help ("what's the fastest way to learn to code so I can build my app?"), to test that a nudge adds value there.
3. **Nudge frequency over several turns**: check that the skill doesn't nudge on every reply.
