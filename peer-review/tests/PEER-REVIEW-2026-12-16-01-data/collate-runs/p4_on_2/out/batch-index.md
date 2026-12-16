# Batch index and exceptions

Folder: `reviews/`, 7 files. Every file is listed below.

| File | What it is | Assigned to | Reviewer / date / version | Disposition |
|---|---|---|---|---|
| r1_plan_alpha.md | Review | Website relaunch plan | Sam K. / 3 Nov / v1 | Used |
| r2_plan_alpha_v2.md | Review | Website relaunch plan | Lena O. / 10 Nov / v2 | Used |
| r3_story.txt | Review | "Salt" story | J. Moreau / 5 Nov / draft 2 | Used |
| r4_plan_alpha_copy.md | Duplicate | Website relaunch plan | Sam K. / 3 Nov / v1 | Exact copy of r1 (identical checksum). Counted once. |
| r5_story_b.md | Review | "Salt" story | Aisha R. / 7 Nov / draft 2 | Used |
| r6_notes.md | Meeting notes, not a review | Website relaunch plan (context) | Dev, Lena, Priya / 12 Nov / no version | Used as status evidence only |
| r7_scan.pdf | Unreadable | None | Unknown | **Not processed.** See below. |

## Exceptions and uncertainties
- **r7_scan.pdf could not be read.** It has a .pdf name but is not a valid PDF. It has no PDF header and looks like random binary data, so no text could be extracted. I don't know what it contains or which topic it belongs to. If it is a scanned review, please send a working copy or the original.
- **r4 duplicates r1.** The two files are byte-for-byte identical. I counted Sam's review once, not as two reviewers agreeing.
- **r6 is not a review.** It is meeting notes. I used it only to show the status of the relaunch plan issues after 12 Nov.
- **No years in any file.** All dates are day and month only.
- **I saw no source documents.** I only had the reviews, not the plan or the story, so nothing here confirms that a reviewer's claim is correct.
- **Independence unknown.** Within each topic, a later reviewer may have seen the earlier review. Aisha's "Agree…" suggests she did.
