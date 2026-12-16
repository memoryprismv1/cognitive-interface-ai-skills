# Website relaunch plan: combined review report

**Target:** "Website relaunch plan", versions 1 and 2 (the plan itself was not in the folder; only reviews and notes about it)
**Sources used:** r1_plan_alpha.md (Sam K., 3 Nov, v1); r2_plan_alpha_v2.md (Lena O., 10 Nov, v2); r6_notes.md (relaunch sync meeting notes, 12 Nov: these are notes, not a review)
**Not counted separately:** r4_plan_alpha_copy.md, which is byte-for-byte identical to r1 (same checksum). Counted once.
**Collated by:** AI assistant, from the files above. I did not see the plan.

## In short

Two different reviewers looked at two versions of the plan. One problem was fixed between versions. One problem was raised in both versions and is still open. One new problem showed up in v2. The 12 Nov meeting notes add progress on two of these, but they do not close any of them.

| Issue | Status (as of the latest source) |
|---|---|
| Launch date of 24 Nov clashes with Black Friday sale week | **Open, disputed.** Raised in v1 and v2; Marketing still wants 24 Nov |
| No rollback plan if the new site fails on launch day | **Open.** Raised in v2; an action has been assigned but no plan exists yet |
| No owner for the SEO/URL migration (redirects) | **Owner assigned in v2; work about 80% done** |

## The issues

### 1. Launch date clashes with Black Friday sale week (open, disputed)
- **Sam (v1):** a 24 Nov launch falls in sale week; downtime during peak traffic is a risk.
- **Lena (v2):** launch is still 24 Nov in v2. She strongly recommends early December.
- **Meeting notes (12 Nov):** "Marketing still wants 24 Nov for the sale tie-in."
- **Where this stands:** the two reviewers and Marketing disagree, and each side has a reason. The reviewers' reason is the risk of downtime at peak traffic. Marketing's reason is the tie-in with the sale. The notes record no decision. Someone with authority needs to make this call. The open rollback plan (issue 2) makes the risk of the 24 Nov date harder to judge.
- Two reviewers raising this counts as a signal to prioritise it, not as proof. The second reviewer reviewed a later version, and the files do not show whether she had seen Sam's review.

### 2. No rollback plan (open)
- **Lena (v2):** there is no rollback plan if the new site fails on launch day. She raised this as new in v2. Sam's v1 review did not mention it. That does not mean v1 had a rollback plan.
- **Meeting notes (12 Nov):** "Action: Priya to ask hosting about rollback options."
- **Where this stands:** someone has been asked to find out. A plan does not exist yet. The notes give no due date for Priya's action.

### 3. No owner for the SEO/URL migration (owner assigned; work in progress)
- **Sam (v1):** nobody owns the SEO/URL migration, and old URLs will break without redirects.
- **Lena (v2):** "now owned by Dev (good)."
- **Meeting notes (12 Nov):** "Dev confirmed redirects map is 80% done."
- **Where this stands:** the missing owner has been fixed. The underlying risk (broken old URLs) remains until the redirect map is finished and tested. I treat this as partly addressed, not resolved.

## Gaps in review coverage
These are areas the reviews do not mention at all. They are not known defects in the plan.
- Nobody has reviewed the plan since v2 (10 Nov). If a v3 exists, it has not been reviewed.
- Neither review mentions testing of the redirects, launch-day monitoring, success criteria, budget or resources, or communication to users.
- Sam's review says "needs work before approval." Lena's review gives no overall verdict.

## Suggested next steps
1. Get a decision on the launch date (24 Nov vs early December) from whoever owns the plan, with both sets of reasons in front of them.
2. Follow up on Priya's rollback action and add a rollback procedure to the plan.
3. Ask Dev when the redirect map will be done and how it will be tested before launch.
4. If the plan has changed since v2, have someone review the current version.

**Note on dates:** the files give dates without a year. If 24 Nov has already passed, the date question may already have been settled outside these files.
