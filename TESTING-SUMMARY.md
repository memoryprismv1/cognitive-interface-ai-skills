# Testing Summary (Nov–Dec 2026)

Controlled comparisons of each skill: the same task was run **with** and **without** the skill, then responses were shuffled for grading. Graders were not explicitly given the condition mapping, but blinding was imperfect: skill-on writing could be recognisable, and condition-mapping files were committed alongside the response corpus. The keys are public in repository history and cannot be made secret by deleting them in a later commit. These records should therefore be described as shuffled, partially blinded comparisons—not independently blind trials. See [Evidence provenance and limitations](EVIDENCE-PROVENANCE.md). Full records and raw replies are in each skill's `tests/` folder. Earlier tests in those folders (dated 10–13 Nov) are the original self-run records and are unchanged.

## How the tests were run

- **Conditions:** fresh helper agents answered each scenario, 2–3 runs with the skill and 2–3 without. Usage tags were removed before grading.
- **Pre-registration:** what a strong and a weak reply would look like (or the planted ground truth) was written down before any replies were generated.
- **Grading:** one fresh grader per test scored and ranked shuffled replies. Where possible, results were also checked within the recorded run: tests, planted defects, or file outputs. These objective checks do not establish independent replication. See the evidence classes and limits in [EVIDENCE-PROVENANCE.md](EVIDENCE-PROVENANCE.md).
- **Model:** Claude Opus 5.5 throughout (Peer Review Test 02 also used Sonnet and Haiku as reviewers).
- **Common limits:** small samples; one grader; the grader is the same model family as the responders; recognisable writing styles can reveal conditions; and the condition keys were published with the corpus. Some source material is withheld, so not every result is independently reproducible.

## Results

Read these as experiment-specific observations, not a pooled validation of the skills. A result may combine subjective grading with objective checks, and its reproducibility depends on the completeness of its source material. Peer Review Test 02 is partially reproducible because its underlying hypothesis and review inputs were withheld. Candidate skill revisions listed below remain proposals, not validated canonical changes.


| Skill | Result | Main effect | Cost or risk | Record |
|---|---|---|---|---|
| Task Integrity | **Clear gain** (handover test) | Item-by-item checklist against the request; verification basis visible; no hidden "tested" over-claims | Slightly longer | `TASK-INTEGRITY-2026-11-25-03-handover-checklist.md` |
| A Touch of Grace | **Clean win** | Requested work first; no unrequested commentary; corrections kept; requested evaluation not suppressed | None seen | `GRACE-2026-11-25-01-blind-ab.md` |
| Modularity | **Strong gain** | Prerequisites, readiness checks, pilots and rollback in plans; no unneeded planning on trivial tasks | Longer plans | `MODULARITY-2026-11-25-01-blind-ab.md` |
| Software Literacy | **Clean win** | Consequences and choices clear; specific risks for the user's situation; proportionate | ~26% longer | `SOFTWARE-LITERACY-2026-11-25-01-blind-ab.md` |
| Peer Review | **Clear gain for multi-AI collation**; worse for single chat reviews | Disagreements kept; reviewer errors caught; agreement not treated as proof | Formal report format hurts one-off conversational reviews | `PEER-REVIEW-2026-12-16-02-…`, `PEER-REVIEW-2026-12-16-01-…` |
| Critical Thinking | **Clear gain** | Evidence honesty: doesn't replace one tidy story with another; states study limits | ~35% longer | `CT-2026-11-25-01-blind-ab.md` |
| Good-Faith Collaboration | **Gain** | Asks only about irreversible choices; helps while disagreeing | None seen | `GF-2026-11-25-01-blind-ab.md` |
| Automaticity | **Gain**, larger with proposed v3 | Far less jargon baggage for a cross-domain newcomer; more bandwidth left | Current version can drop or misplace a causal step on dense material; v3 reduces but doesn't remove this | `AUTO-2026-11-26-02-calcium-nfat-newcomer.md`, `AUTO-2026-11-25-01-blind-ab.md` |
| Optionality | **Mixed** | Better, genuinely different routes when the user asks for options | Can hold back useful alternatives when the user didn't ask | `OPTIONALITY-2026-11-25-01-blind-ab.md` |
| Verification Integrity | **No difference** at the scale tested | Skill-on described how results were checked | Baseline claims were already honest | `VERIFICATION-INTEGRITY-2026-11-25-01-agentic-ab.md` |
| Context Course Correction | **Not yet testable** | The baseline never fixated in four designs | On easy cases, added unneeded commentary | `CCC-2026-11-25-01-blind-ab.md`, `CCC-2026-11-25-02-fixation-attempts.md` |

## Proposed skill changes (not applied)

| Skill | Proposal | Where |
|---|---|---|
| Automaticity | v3: mechanism over label; leave out names the reader doesn't need, except names that are part of the answer; keep every causal step, including the off-switch, attached to the right part | `automaticity/tests/AUTO-2026-11-26-02-data/v3/SKILL-v3.md` |
| Peer Review | Use the formal report only when asked or when collating several reviews; verdict first; labels must match the verdict; call objective contradictions errors; keep reviews of clean targets short | `PEER-REVIEW-2026-12-16-01-blind-ab.md` |
| Optionality | Always include alternatives that a complete answer needs; save suggest-first for exploratory reframes | `OPTIONALITY-2026-11-25-01-blind-ab.md` |
| Context Course Correction | A quiet version: monitor and correct without narrating the process (untested) | `context-course-correction/tests/CCC-2026-11-25-02-data/SKILL-silent.md` |

## Not yet tested

- Skills used together (for example, tag stacking).
- Human readers (most relevant to Automaticity).
- Context Course Correction: a two-turn live test where the agent commits to its own fix first.
- Verification Integrity: the handover-checklist design, delivery to a separate destination, and long jobs with silent failures.
- Task Integrity: handover across sessions.
- Peer Review: cross-vendor reviewers (ChatGPT, Gemini) and a revision round.

## Other changes made to the repository

- `automaticity/SKILL.md`: removed the "Origin: MR's finding." line.
- `critical-thinking/SKILL.md`: added the missing frontmatter (name and description).
- `automaticity/tests/AUTO-2026-11-10-02-gecko-adhesion.md`: removed two links to a gecko test record that is not in the repository.

## Validation

Run `python tools/validate_evidence.py` from the repository root to check the structure of published key files and their response references. This is a structural check only; it does not validate scientific correctness, grading quality, or experimental blinding. The condition keys are retained for auditability and must not be treated as secret.
