Good question, and I can't give you a clean yes or no. I couldn't find any study that measures citations against spelling directly. But the parts of your idea can be checked one at a time, and here's where each part stands.

**Step 1: Does a different spelling make papers harder to find? The main search tools mostly cover for it, but not perfectly.**

- **PubMed** (the big biomedical database) has handled this for a long time. Its Text Word searches include both spellings, so "oesophageal cyst" and "esophageal cyst" return the same papers. British spellings are also linked to the standard subject headings, which use American spelling ([NLM Technical Bulletin](https://nlm.nih.gov/pubs/techbull/ma03/ma03_british.html)). That bulletin is from 2003, though. It also says the list of spelling pairs was still being filled in, so some British forms may not have mapped properly. Today's behaviour may be different.
- **Plain keyword search** is where your worry fits best. A 2023 study tested search systems on British and American spellings ([arXiv:2308.00480](https://arxiv.org/abs/2308.00480v1)). Training data was heavily American. Even so, most systems coped with the variants fairly well. When the query and the document were spelled differently, every system did worse. Exact-word systems got better when the spellings matched. The newer "meaning-based" systems weren't affected by matching.

So the gap you're describing is real at the level of how search works. The big tools mostly close it, but older or simpler search tools may not.

**Step 2: Does being found less lead to fewer citations? This is the part nobody seems to have measured.**

Even if spelling did reduce how often a paper turns up, a real-world test would be messy:

- **Spelling usually reflects the journal, not the author.** Many journals impose a house style, and Nature, for example, uses British spelling. So a British-spelled paper may be British-spelled because of where it appeared. Where a paper appears affects its citations far more.
- **Spelling goes along with country.** British spelling is more common from UK and Commonwealth authors. Citation counts already differ by country for many other reasons, like networks, funding and field mix. A simple comparison would mix all of these together.
- **People find papers in many ways besides keyword search.** They follow reference lists, use Google Scholar's "cited by" links, get recommendations, and hear from colleagues. None of these care about spelling.

**Where that leaves it**

- *Supported:* spelling mismatches can make search results worse, especially in exact-word search.
- *Unclear:* whether this happens often enough in real scientific searching to matter, given that PubMed and others merge the variants.
- *Untested, as far as I found:* whether it actually lowers citations.

A fair test could look like one of these:
1. Compare papers in the same journal, field and year whose spelling differs, for example because the journal lets authors choose.
2. Look at papers whose key term in the title or abstract is a spelling-variant word, like haemoglobin, oestrogen or paediatric. Compare them with papers whose key term isn't.
3. Run searches in the actual tools researchers use and see how often one spelling misses papers the other finds.

Option 3 is the quickest and would tell you whether there's anything for options 1 and 2 to find. I can run some of those searches with you if you'd like to try it.
