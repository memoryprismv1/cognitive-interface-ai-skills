It's a fair worry, but for the big science search tools the gap has mostly been closed. I couldn't find any study showing that British-spelled papers get cited less because of it.

**The main tools already treat both spellings as the same.**
PubMed is the big one for anything with "haemoglobin" in it, and it handles this on purpose. Its translation table maps British spellings onto the same subject headings, so "tooth discolouration" finds papers filed under "Tooth Discoloration". When a term has both spellings, it searches for both, so "oesophageal cyst" and "esophageal cyst" bring back the same results. ([NLM Technical Bulletin](https://mainweb.awsprod.nlm.nih.gov/pubs/techbull/ma03/ma03_british.html)) Google Scholar and the big publisher search tools also tend to match spelling variants, though they're less open about how.

**Where your idea does hold: simpler, literal search.**
A 2023 study tested this directly on retrieval systems, the engines that rank search results. It found American spelling is far more common in the data those systems learn from. Even so, the systems mostly handled the variants well. What hurt was a spelling mismatch between the query and the document. Older word-matching engines got better when the spellings matched. Newer AI-based ones didn't care either way. ([On the Effects of Regional Spelling Conventions in Retrieval Models](https://arxiv.org/abs/2308.00480v1))

So a real but small loss is plausible in a few places:
- exact-phrase searches in quotes
- basic keyword search in smaller databases, repositories or institutional sites
- systematic reviews built on strict search strings, if nobody adds both spellings (good reviewers do)

**Why the citation effect is probably tiny:**
- Most people find papers through PubMed, Scholar, reference lists and colleagues. Those routes mostly ignore spelling.
- Search usually runs across a whole abstract. One paper rarely depends on a single spelt word to be found.
- Spelling is tied up with other things that affect citations, like country, journal and field. So even if British-spelled papers did get cited less, you couldn't easily blame the spelling.

**What people have studied: whether spelling choice follows a pattern.**
A study of "dialogue" vs "dialog" in AI research papers found 72% used "dialogue", 24% used "dialog", and 5% used both. The author concluded the field accepts both spellings. ([source](https://arxiv.org/html/2501.00598v1))

**Short answer:** in principle yes, in practice mostly no. It would be a neat thing to test properly, for example by matching papers that are alike in everything but spelling and comparing their citations. As far as I could find, nobody has done that.
