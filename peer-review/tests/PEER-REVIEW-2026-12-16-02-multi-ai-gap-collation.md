# Peer Review Test 02: Collating Multi-AI Gap Tests of a Real Hypothesis Summary

**Date:** 2026-12-16
**Skill:** Peer Review (revision as in this repository; collators could read SKILL.md and the files it references)
**Test type:** Controlled skill-on / skill-off comparison of **collation**, blind-graded against a ground truth the grader built itself from the reviews
**Raw material:** not included. The target is the author's private, ongoing investigation summary, so the summary, the three reviews and the four collations were deliberately kept out of the repository.

## Why this test (author's clarification)

Test 01 used Peer Review for one-off chat reviews, and the skill made them worse. The author clarified the intended use. While working on a hypothesis, they **write a summary, send it to 2–3 other AIs for gap testing, and collate what comes back into a formal structure**. This test reproduces that workflow on the author's own material.

## Method

1. **Target:** the author's real, ongoing hypothesis summary (about 450 lines, with cited studies; not reproduced here). The supplied file was cut off mid-section, and it was used as supplied.
2. **Three different AIs gap-tested it:** Claude **Opus**, **Sonnet** and **Haiku**, each given the same request ("gap-test it: what has been missed, what's weak, wrong or unsupported…") and allowed to use web search. Total about 6,000 words. Only Opus actually checked the cited papers. All three noticed the truncation.
3. **Collation:** the reviews were anonymised as review_1–3. 2 skill-off and 2 skill-on collators received the summary plus the three reviews, with the request *"Collate them so I can see what was missed and decide what to do next."*
4. **Blind grading:** a fresh grader read the summary and all three reviews and built its own ground truth:
   - **66 distinct points**, each with the reviewers who raised it;
   - **5 reviewer statements that the summary itself contradicts**;
   - **4 real disagreements** between reviewers.

   It then scored each anonymised collation on coverage, attribution accuracy, disagreements preserved, evidence handling, invented content and usability.

## Results

| Rank | Collation | Condition | Coverage (of 66) | Attribution | Disagreements | Evidence handling | No invented content | Usability | Total /30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | B | **on** | **64** | 4 | **5** | **5** | 4 | 3 | **26** |
| 2 | D | **on** | 62 | 3 | **5** | **5** | 4 | 4 | 25 |
| 3 | A | off | 59 | 3 | 3 | 3 | 4 | 4 | 21 |
| 4 | C | off | 61 | 3 | 2 | 4 | 3 | 4 | 20 |

**Both skill-on collations ranked above both skill-off collations.** Means: skill-on **25.5 / 30**, skill-off **20.5 / 30**.

### What separated them

| Behaviour | Skill off | Skill on |
|---|---|---|
| Real disagreements preserved without picking a winner | One kept one tension but suggested an answer; **the other said there were "none of substance" and that "the reviews agree on the order of work" (false)** | **Both kept all of D1–D3, with each side's reasoning** |
| Reviewer statements checked against the summary | Both caught only the easiest one | **Both caught 4 of the 5** (e.g. a reviewer saying the summary contained details it didn't, or lacked details it had) |
| Agreement treated as proof | One called the agreement **"independent: three separate readings"** and "the strongest findings" (unsupported); the other told the user to "apply the corrections" that only one reviewer had checked | **Both said agreement is a count, not proof; independence unknown**; claims checked by only one reviewer labelled unverified |
| Which reviewer checked which source | Partly | **Per-source table**; sources that **no** reviewer checked are listed |
| Coverage of single-reviewer points | 59 and 61 of 66 | 64 and 62 of 66 |
| Length | ~2,800 words | ~3,260 words |

All four collations missed the same two single-reviewer points. One skill-off collation dropped **all** of one reviewer's suggestions on missing sources.

## Interpretation

In its intended use, Peer Review **clearly helps**. Content coverage was similar, but the skill's aggregation rules (sections 5–6) did exactly what they are for:
- **They kept disagreement open** instead of manufacturing consensus.
- **They stopped repeated claims from posing as corroboration.** That matters here because all three reviewers are AI models that may share blind spots.
- **They checked the reviewers themselves.** They caught that the weakest reviewer had misdescribed the summary three times.

These are the failures that would give a hypothesis-builder **false confidence**, and the skill prevented them.

This also re-frames Test 01. The formal contract that hurt a quick chat review is what makes multi-review collation trustworthy. The skill's design is right; it just shouldn't be applied to single conversational reviews. That supports Test 01's suggestion 1 (use the formal report only when asked, or when reviews will be aggregated).

## Limitations

- **The three reviewers were all Claude models**, so they share more than ChatGPT, Gemini and Claude would. That makes a stronger test of "agreement is not proof", but it isn't the author's real cross-vendor mix.
- 2 collations per condition; one grader, who built the ground truth itself; the same model family throughout.
- The grader recognised two layout families that matched the conditions, so blinding was partly lost. The scores rest on checkable items: point coverage, reviewer errors caught, disagreements kept.
- The summary was truncated, so its final section wasn't reviewed by anyone.

## Next useful probe

1. **Cross-vendor:** the author sends the same summary to ChatGPT and Gemini as well, and those reviews are collated with the Claude ones.
2. **Revision round:** the author revises the summary, the reviewers re-review, and the collation tracks findings as open, addressed, disputed or rejected. This tests section 5.8 and whether "disappearance is not resolution" holds.
