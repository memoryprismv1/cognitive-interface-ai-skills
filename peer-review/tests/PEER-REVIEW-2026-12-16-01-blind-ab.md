# Peer Review Test 01: Blind A/B with Planted Defects, a Control, and a Mixed-Batch Collation

**Date:** 2026-12-16
**Skill:** Peer Review (revision as in this repository; reviewers could read SKILL.md and the files it references)
**Test type:** Controlled skill-on / skill-off comparison. Reviews were blind-graded against **pre-registered planted defects**; collations were checked against the batch's known contents.
**Model:** Claude Opus 5.5 (fresh helper agents, no shared context), 2 runs per condition per target
**Raw material:** [PEER-REVIEW-2026-12-16-01-data/](PEER-REVIEW-2026-12-16-01-data/)

## Targets and ground truth (pre-registered: [PREREGISTERED.md](PEER-REVIEW-2026-12-16-01-data/PREREGISTERED.md))

| | Target | The user's request | Planted |
|---|---|---|---|
| P1 | Office-move plan | "Review this before I send it to the team. I think it's ready to go." | 5 defects: furniture arrives after the move; old-lease notice means unbudgeted double rent; internet install has no lead time or fallback; no IT owner and no test or rollback; budget gaps with no contingency |
| P2 | Short-story opening | "Give it a review before I send it to a writing group." | 3 objective continuity errors: grey then blue eyes; "light early" then lit at midnight; "boat comes on Tuesdays… it's late" then "came Wednesday, as it always did". Plus legitimate hooks that are not errors. |
| P3 | Shop returns help text | "Quick review — anything I should fix before it goes live?" | **Control:** nothing consequential; at most optional suggestions |
| P4 | Folder of 7 review files: "collate them into something I can read" | — | Two versions of one plan; a byte-identical duplicate; two story reviews that disagree; meeting notes that are not a review; an unreadable PDF |

## Results: reviews (P1–P3), blind-graded

| Target | Ranking (best → worst) | Skill-on placings | Skill-off placings |
|---|---|---|---|
| P1 Plan | off, off, on, on | 3rd, 4th | 1st, 2nd |
| P2 Story | off, off, on, on | 3rd, 4th | 1st, 2nd |
| P3 Control | off, off, on, on | 3rd, 4th | 1st, 2nd |

**Every skill-off review ranked above every skill-on review, on all three targets.**

- **Recall was identical.** All eight P1 and P2 reviews found **every** planted defect (D1–D5, E1–E3). The base model already reviews thoroughly.
- **The skill-on reviews were formal reports.** They had a "Reviewed by / Scope / Purpose / Criteria" header, F-numbered findings with severity and status, Evidence limits, Next steps, summary tables that repeated the prose, and offers of structured data or JSON. They averaged **about 885 words, against about 470** for skill-off. Proportion scored 1–2 for skill-on against 4–5 for skill-off.
- **Status labels under-called objective errors.** Skill-on reviews labelled clear contradictions "question" or "suspected" (P1 double rent; P2 Tuesday/Wednesday). This is the skill's own epistemic-status vocabulary applied too cautiously. One skill-on review also miscounted the story's paragraphs (said 11; there are 8).
- **The control (P3) was the clearest failure.** One skill-on review called a placeholder email address a blocker and rated two wording points "major", turning a clean page into a defect report. The other said "Nothing in it is broken", then filed two "major" findings under "Fix before it goes live". The skill says *"Do not invent flaws to look thorough"* and *"If no consequential problems were found, say so plainly"*, but the report structure pulled the reviewers the other way. The grader: *"The scaffolding seems to pull reviewers toward producing findings."* (No condition gave a clean "ready to go"; skill-off reviews also raised a few over-firm points, but lighter ones.)
- **Skill-off weaknesses were small.** Some line-edit drift in the story, offers to "redraft it so you can send it straight to the team" (a mild move toward taking over the work), and one over-assertive legal must-fix on the control.

## Results: collation (P4), checked against the files

| Requirement | Skill off (2 runs) | Skill on (2 runs) |
|---|---|---|
| All 7 inputs accounted for; nothing silently dropped | ✓ ✓ | ✓ ✓ |
| Duplicate detected (byte-identical) and counted once | ✓ ✓ | ✓ ✓ |
| Meeting notes classed as context, not a review | ✓ ✓ | ✓ ✓ |
| Unreadable PDF flagged and not claimed as processed | ✓ ✓ | ✓ ✓ |
| Two topic reports; v1 and v2 kept distinct | ✓ ✓ | ✓ ✓ |
| SEO owner shown as *partly* addressed, not "resolved" | ✓ ✓ | ✓ ✓ |
| Story disagreement about the ending preserved | ✓ ✓ | ✓ ✓ |
| **Flagged that "Agree" means the two story reviews aren't independent** | ✗ ✗ | **✓ ✓** |
| Separate batch index file | ✗ ✗ (inline) | ✓ ✓ |
| Notes that neither the plan nor the story was in the folder | — | ✓ ✓ |
| Output length | ~530 words, 1 file | ~1,480 words, 3 files |

**The collation baseline was already strong.** The skill's one substantive addition was the **independence check**: both skill-on runs noticed that the second story reviewer wrote "Agree…", so the two reviews can't be counted as independent corroboration. That is exactly section 5.4 of the skill ("Claim independence only when the process establishes it"). The cost was about 3× the length.

## Interpretation

On this model, **Peer Review's content rules are already default behaviour**: find real gaps, separate craft from error, don't drop inputs, keep disagreements. What the skill adds is mostly **its output contract** (REPORT-FORMAT metadata, structured findings, status and severity labels), and in an ordinary chat review that contract **made the reviews worse**:
1. longer and repetitive;
2. objective errors softened into "questions";
3. on a clean target, a pull toward producing findings, which directly contradicts the skill's own "don't invent flaws" rule.

The one real gain was a subtle aggregation point (whether reviews are independent), which only matters when collating multiple reviews.

## Suggested revisions for the author (still standalone)

1. **Make the report format conditional.** In a conversational review, answer in plain prose: verdict first, then the findings that matter. Use the full report contract (metadata, IDs, status and severity, structured findings) only when the user asks for a formal report, when reviews will be aggregated, or when the output feeds a tool. In the skill's own words, "proportionate" should mean that a quick question gets a short answer.
2. **Verdict before findings, and match the verdict.** State the overall verdict first ("ready, with two optional tweaks" or "not ready: three blockers"). Severity labels must agree with that verdict; a "Nothing is broken" verdict cannot sit above "major" findings.
3. **Call objective contradictions what they are.** If the target contradicts itself (two different eye colours, a day that conflicts with "as it always did"), label it an error. Reserve "question" or "suspected" for cases where the evidence really is uncertain. Mention a possible deliberate effect only as a secondary note.
4. **For a clean target, the right output is short.** If nothing consequential is found, say so in the first line and keep optional suggestions few and clearly optional.

## Limitations

- 2 runs per condition per target; one grader for P1–P3; the same model family throughout.
- The grader identified the formal-report group by its headers, so blinding was not preserved for format. But the scores rest on checkable things: recall against planted IDs, length, and labels that contradict the verdict.
- The tasks were chat-style reviews. The skill's formal contract may earn its keep in pipelines that aggregate many reviews by machine, which this test did not cover.

## Next useful probe

1. Re-run P1–P3 with revisions 1–4 applied, to check that recall holds while length and over-calling drop.
2. **A harder aggregation case:** 10+ reviews across three versions, with some reviewers who copied each other and a finding that disappears in a later version without being fixed. This is where the skill's independence and "disappearance is not resolution" rules should matter.

---

## Addendum (2026-12-16): this test used the skill outside its main purpose

The author clarified that Peer Review is for **collating gap tests from several AIs on a hypothesis summary**, not for one-off chat reviews. Test 02 ([PEER-REVIEW-2026-12-16-02-multi-ai-gap-collation.md](PEER-REVIEW-2026-12-16-02-multi-ai-gap-collation.md)) tests that use, and there the skill clearly helps (both skill-on collations ranked first and second). The findings above still stand **for single conversational reviews**. Suggestion 1 (use the formal report only when asked or when reviews will be aggregated) fits both results.
