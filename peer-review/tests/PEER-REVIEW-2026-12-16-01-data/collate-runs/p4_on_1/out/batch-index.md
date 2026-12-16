# Batch index: every file in the folder, and where it went

Folder: `reviews/` (7 files). Classified by content, not filename.

| File | What it is | Topic | Used in | Notes |
|---|---|---|---|---|
| r1_plan_alpha.md | Review by Sam K., 3 Nov | Website relaunch plan, v1 | website-relaunch-plan.md | |
| r2_plan_alpha_v2.md | Review by Lena O., 10 Nov | Website relaunch plan, v2 | website-relaunch-plan.md | Different version from r1; the report tracks changes between versions |
| r3_story.txt | Review by J. Moreau, 5 Nov | "Salt" short story, draft 2 | salt-story.md | |
| r4_plan_alpha_copy.md | **Exact duplicate of r1** | Website relaunch plan, v1 | website-relaunch-plan.md (counted once with r1) | Same contents and checksum as r1. Not treated as a second reviewer |
| r5_story_b.md | Review by Aisha R., 7 Nov | "Salt", draft 2 | salt-story.md | Says "Agree...", so the reviewer probably saw r3; not fully independent |
| r6_notes.md | **Meeting notes, not a review** (relaunch sync, 12 Nov) | Website relaunch plan | website-relaunch-plan.md (status updates only) | Used as context on progress. Not counted as a reviewer |
| r7_scan.pdf | **Unreadable** | Unknown | Not used | Not a valid PDF: no PDF header, and the contents look like random or encrypted data. No text could be read from it. I did not process it, and I can't tell which topic it belongs to |

## Exceptions and uncertainties
- **r7_scan.pdf could not be read.** If it is a review, it may change either report. Please send it again, or check that it is the right file.
- **r4 is an exact duplicate of r1.** Nothing is lost by ignoring it.
- **r6 is meeting notes.** It updates status but contains no review judgments.
- **The plan and the story are not in the folder.** Both reports collate what reviewers said. I did not check the reviewers' claims against the work itself.
- **Dates have no year.** The order of events is clear from the dates, but I can't tell whether the 24 Nov launch date is still in the future.
