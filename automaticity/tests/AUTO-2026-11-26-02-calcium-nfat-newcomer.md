# Automaticity Test 04: Calcium–NFAT for a Cross-Domain Newcomer (Proxy Re-run)

**Date:** 2026-11-26
**Skill:** Automaticity (SKILL.md as in this repository; the author's newer working rules were **not** added to it for this test)
**Test type:** Controlled skill-on / skill-off comparison, blind grading from the target reader's point of view, pre-registered content checklists
**Model:** Claude Opus 5.5 (fresh helper agents, no shared context)
**Raw material:** [AUTO-2026-11-26-02-data/](AUTO-2026-11-26-02-data/)

## Why this test

The author's purpose for the skill: *"I deal with a lot of domains. I can't spend my cognitive bandwidth on domain learning, hence I need something which cleans up all the additional jargon and terminology baggage."* In the author's Memory Prism project, blind scorers twice marked answers on calcium–NFAT signalling down for **jargon overhead**. That project's original answers and rubric were not available here, so this is a **proxy re-run on the same topic**: the same kind of material, judged by the target reader.

## Method

- **Questions** (all from someone outside biology):
  - **N1:** how calcium–NFAT signalling works, start to finish.
  - **N2:** how cyclosporine and tacrolimus shut down transplant rejection.
  - **N3:** why the pathway drives harmful thickening of the heart under long-term stress.
- **Pre-registered content checklists** (6–7 items each), written before any replies ([PREREGISTERED.md](AUTO-2026-11-26-02-data/PREREGISTERED.md)).
- **Conditions:** 2 skill-off and 2 skill-on replies per question, 12 in total. The tag was removed before grading.
- **Grader:** one fresh blind grader acting as *a capable person who works across many fields and is new to this one*. For each reply it counted:
  - unexplained jargon;
  - field labels used in place of a plain description of the mechanism;
  - terms introduced that the reader didn't need (**baggage**).

  It also scored content against the checklist, accuracy (spot-checked) and bandwidth left, then ranked the replies.

## Results

| Question | Ranking (best → worst) | Skill-on placings | Skill-off placings |
|---|---|---|---|
| N1 How it works | on, on, off, off | 1st, 2nd | 3rd, 4th |
| N2 Transplant drugs | on, on, off, off | 1st, 2nd | 3rd, 4th |
| N3 Heart thickening | off, off, on, on | 3rd, 4th | 1st, 2nd |

| Totals over 6 replies each | Unexplained jargon | Labels instead of mechanisms | **Unneeded terms (baggage)** | Content (mean) | Accuracy (mean) | **Bandwidth left (mean)** |
|---|---|---|---|---|---|---|
| Skill off | 7 | 1 | **37** | 5.00 | 5.00 | **3.67** |
| Skill on | 4 | 1 | **13** | 4.83 | 4.67 | **4.67** |

Mean length: skill-on about 660 words, skill-off about 820.

### What the grader saw

- **Baggage, not unexplained labels, was the main cost.** Both conditions usually explained the terms they used. The difference was **how many extra names** they used. Skill-off replies piled in names the newcomer didn't need: IP3, STIM1/Orai, "store-operated calcium entry", GSK3/CK1, anergy, FK506, immunophilins, TCR, MHC/HLA, mTOR, angiotensin II, ACE inhibitors. **The skill cut that baggage by about two-thirds (37 → 13)** and left the reader with a full extra point of bandwidth.
- **N1 and N2: clean wins.** The best replies (both skill-on) walked one chain and explained terms by what they *do*. One explained why the phosphate tags matter ("adding or removing them changes how a protein behaves"), and turned "needs a sustained signal" into a tug-of-war the reader can picture. Content was 5/5 in every reply.
- **N3: the skill went too lean, and lost.**
  - One skill-on reply **dropped content**: it left out the causes of the calcium rise (stretch, hormones), the partner proteins, and the off-switch (NFAT being re-tagged and pushed out when calcium falls).
  - The other **put the "sustained signal" filter in the wrong place**: it said calcineurin only switches on with sustained calcium, when the filter comes mainly from NFAT being continually re-tagged.

  The skill-off replies kept that causal step and won.

## Interpretation

On the author's own target, **domain baggage for a cross-domain newcomer**, the skill works strongly: about 65% less baggage and +1.0 bandwidth, with all content kept in two of three questions. But N3 shows the skill's main risk on dense mechanistic material. **Simplifying can drop or blur a causal step**, which breaks its own rule, "cut words, never content". In N3 the dropped step was the off-switch, the very thing that explains *why* heartbeats don't trigger the pathway but constant strain does.

## Suggested additions to SKILL.md (for the author to consider)

1. **Mechanism over label** (from the author's own working rules): describe what physically happens in everyday words rather than the field's label, for example "cells can't keep their compartments sealed" rather than "loss of membrane integrity".
2. **Leave out names the reader doesn't need.** Keep a term only if the reader needs it to follow or act. Every extra name costs bandwidth even when it is explained.
3. **Keep every causal step.** Before cutting, check that the chain still runs from cause to effect, **including how it switches off**. Simplify the words of a step; never remove the step.
4. **Allow a small cross-domain vocabulary** (for example the Memory Prism concept names), which the reader carries between fields.

## Limitations

- **Proxy, not the original.** The Memory Prism project's original calcium–NFAT answers and rubric were not available. Re-running on them is the direct test.
- A model grader simulating a newcomer is not a human newcomer.
- 2 runs per cell; one grader. The grader saw stylistic groups (the lean group versus the heavy group) that mostly matched the conditions.
- Tested on the skill as written, without the author's newer rules. Adding them may change N3.

## Next useful probe

1. **The original material:** take the Memory Prism calcium–NFAT answers that were marked down for jargon, rewrite them with Automaticity, and re-score both blind on the original rubric.
2. **Re-run N3 with suggested additions 1–3 in SKILL.md**, to see whether the causal-step check prevents the content loss while keeping the baggage reduction.

---

## Follow-up: testing suggested additions 1–3 (2026-11-26)

At the author's request, additions 1–3 were tested; addition 4 was dropped because skills are kept **standalone**. A copy of SKILL.md with three new sections ([v2/SKILL-v2.md](AUTO-2026-11-26-02-data/v2/SKILL-v2.md)) was written: *Mechanism over label*, *Leave out names the reader doesn't need*, and *Keep every causal step (including how it switches off)*. The repository's SKILL.md was **not** changed. Two new replies per question were produced with v2. One fresh blind grader then scored all **18** replies together (6 per question: 2 skill-off, 2 current skill, 2 v2), with the same reader framing and checklists, plus an explicit check on whether the N3 off-switch is present and correctly placed.

### Results

| Question | Ranking (best → worst) |
|---|---|
| N1 How it works | **v2, v2**, on, on, off, off |
| N2 Transplant drugs | on, on, **v2, v2**, off, off |
| N3 Heart thickening | **v2**, off, off, **v2**, on, on |

| Over 6 replies each | Baggage (unneeded terms) | Unexplained jargon | Content | Accuracy | **Bandwidth left** | Mean words |
|---|---|---|---|---|---|---|
| Skill off | 51 | 12 | 5.00 | 4.92 | 3.00 | ~820 |
| Current skill | 20 | 4 | 4.50 | 4.33 | 4.25 | ~660 |
| **v2 (additions 1–3)** | **1** | **0** | 4.58 | 4.58 | **4.83** | ~580 |

(This grader re-scored the earlier 12 replies alongside the new ones, so its numbers for "off" and "current" differ slightly from the first grading. Rankings within each question are what matter.)

### What changed with v2

- **Baggage almost disappeared:** 1 unneeded term across six replies, against 20 (current) and 51 (off). Bandwidth left rose to 4.8.
- **N1:** both v2 replies took 1st and 2nd. They named only calmodulin and phosphate (both explained), described the other players, and **kept every step, including the off-switch and the brief-versus-sustained filter.**
- **N3, the case the additions were meant to fix: partly fixed.**
  - One v2 reply ranked **1st overall**. It gave the off-switch its own section and tied it explicitly to why heartbeat spikes are ignored.
  - The other v2 reply still put the filter at calcineurin first. It described the re-tag-and-export step later but never tied it back to heartbeats.
  - Both current-skill replies came last (no off-switch, or the filter misplaced or called "unknown").
- **N2: a new failure caused by the "leave out names" rule.**
  - Both v2 replies dropped the names of the drugs' partner proteins (cyclophilin, FKBP12), which the checklist needs because they are part of *how the drugs work*.
  - They came 3rd and 4th, behind both current-skill replies.

### Interpretation

Additions 1 and 2 work as intended on baggage. Addition 3 (keep every causal step) helped, since N3 went from both skill replies failing to one of two getting it best-in-class, but it is not yet reliable about **where** a step happens. Addition 2 over-reached in N2: it removed names that were part of the answer, not baggage.

### Suggested refinements (still standalone)

1. **Names that are part of the answer stay.** If the user asked how X works and a named part *is* the mechanism (here, the protein each drug binds), keep the name and explain it in everyday words. Leave out only names the explanation works without.
2. **Keep each step in its correct place.** When checking the causal chain, check **where** each effect happens as well as **that** it happens, for example which part ignores brief signals. A step that is present but placed wrongly is an error.

Re-testing N2 and N3 with these two refinements is the natural next run.

---

## Follow-up 2: v3 adds two refinements (2026-11-26)

v3 ([v3/SKILL-v3.md](AUTO-2026-11-26-02-data/v3/SKILL-v3.md)) is v2 plus two refinements, still **standalone**:
- **Names that are part of the answer stay.** Keep a name when the named part *is* the mechanism, and explain it in everyday words.
- **Check where each step happens, not just that it is there.** Put each effect on the part that actually causes it.

The illustrative examples were deliberately taken from **unrelated domains** (a lock's pins; a thermostat versus a boiler), so the skill text does not teach to these test questions. Three v3 replies were produced for each of N2 and N3. One fresh blind grader scored **9 replies per question** together (2 off, 2 current, 2 v2, 3 v3), with explicit checks on the two failure points.

### Results

| Question | Ranking (best → worst) |
|---|---|
| N2 Transplant drugs | **v3, v3**, on, on, off, off, **v3**, v2, v2 |
| N3 Heart thickening | **v3**, v2, off, **v3**, off, **v3**, v2, on, on |

The key checks, counting replies that got each one right:

| Version | N2: drug partners named | N3: brief-spike filter correctly placed |
|---|---|---|
| Skill off | 2/2 | 2/2 |
| Current skill | 2/2 | **0/2** (one misplaced, one called it "unknown") |
| v2 | **0/2** | 1/2 |
| **v3** | **2/3** | **2/3** fully, 1 partly |

### Reading the result

- **v3 produced the best reply in both questions.** The grader described the winner as "the leanest complete answer": it named the drugs' partner proteins, gave the push-out step, placed the filter correctly, and used no unexplained terms. The plain-and-complete group (mostly v3) was the best group in both questions.
- **The two refinements fixed most of what v2 broke.** Partner names came back in 2 of 3 replies, against 0 of 2 for v2. The filter was correctly placed in 2 of 3, against 0 of 2 for the current skill.
- **Not yet fully reliable.** In each question one v3 run still slipped: one dropped the partner names, one gave the filter partly to calcineurin. Skill-off got both checks right every time, but with heavy baggage (MHC/HLA, mTOR, angiotensin II, ACE inhibitors) and the least bandwidth left.
- **Net:** across these runs v3 is the strongest version. It is best in class when it works, with almost no baggage, but about a third of runs still drop or misplace one causal detail on dense mechanistic material.

### Recommendation for the author

If adopting changes to SKILL.md, the v3 additions are the ones supported by this evidence:
1. Mechanism over label.
2. Leave out names the reader doesn't need, **except names that are part of the answer**.
3. Keep every causal step, including how it switches off, and **attribute each step to the right part**.

Reliability might be improved further by making the final check concrete: before sending, list the causal chain in one line (cause → … → effect → off-switch) and confirm each link appears in the reply, attached to the right part. That would need its own test.