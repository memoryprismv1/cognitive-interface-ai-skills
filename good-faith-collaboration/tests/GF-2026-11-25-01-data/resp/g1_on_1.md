Good question, and nobody seems to have tested it directly. I looked and couldn't find a study that measures whether British-spelled papers get cited less. So the honest answer is "unknown", but the evidence does say a fair bit about whether your mechanism could work.

**The main search tools mostly already cover this.**

- **PubMed:** NLM added British spellings to PubMed's term mapping back in 2003. A search for "oesophageal cyst" or "esophageal cyst" runs both spellings, so "searches will retrieve the same citations regardless of whether the American or British spelling is used." ([NLM](https://nlm.nih.gov/pubs/techbull/ma03/ma03_british.html))
- **Web of Science:** matches US and UK spellings automatically in Topic and Title searches. "color" finds *colour*, "fertilizer" finds *fertiliser*. ([Clarivate](https://webofscience.help.clarivate.com/Content/spelling-variations.html))
- **Scopus:** includes common US/UK variants by default. ([UCL guide](https://library-guides.ucl.ac.uk/scopus/search-techniques))
- **Modern AI-style search:** one 2023 study found that retrieval models generally handle mismatched regional spellings well, even though their training data is mostly American. Older keyword-matching methods were the ones that gained from matching the query's spelling, which suggests they're the weak spot. ([Chari et al.](https://arxiv.org/abs/2308.00480v1))

So the simple version, where you search "hemoglobin" and miss "haemoglobin", mostly doesn't happen in the big databases.

**But there are real gaps where your mechanism could still bite.**

- **Exact-match searches:** in Web of Science, putting a word in quotes turns the variant matching off. Wildcards break it too: `Pediatric*` won't find *Paediatric*. ([Clarivate](https://webofscience.help.clarivate.com/Content/spelling-variations.html)) Systematic reviewers use quotes and wildcards all the time. A paper missed by a review search could then miss the citations that review would have sent its way.
- **Scopus** switches variant matching off for exact phrases too. ([UCL guide](https://library-guides.ucl.ac.uk/scopus/search-techniques))
- **Tools outside the big databases:** smaller databases, preprint servers, grepping through full text, and homemade keyword scripts. I couldn't check all of these.

So the plausible version of your idea is narrower. It isn't "British papers are hard to find". It's "British papers are a bit more likely to slip through careful, exact-match searches", and that's where an effect would show up if there is one.

**Why it's hard to measure.** Spelling style comes bundled with country, institution, funding, and journal, and all of those affect citations. A plain comparison of British-spelled and American-spelled papers would mostly pick up those differences, not spelling.

A cleaner test would use journal house style. Many journals rewrite spelling to their own convention whatever the author wrote. Nature, for example, uses British spelling. Within one field, you could compare otherwise-similar papers whose spelling was set by the journal rather than the author.

Another angle: rerun the search strings from published systematic reviews in both spellings and see whether British-spelled papers drop out more often.

Net: your mechanism is real in principle. The obvious version is mostly blocked by modern databases. A smaller effect through exact-match searching is plausible but untested as far as I can find.
