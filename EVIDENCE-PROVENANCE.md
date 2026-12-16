# Evidence provenance and limitations

This note clarifies what the published experiment records can and cannot establish.

## Historical blinding status

The commit that introduced the November–December 2026 evidence corpus also committed the condition-mapping files (`key.json` and `blind-key.json`) beside the response material. Those mappings are therefore public in the repository's reachable history.

Deleting a key file in a later commit would not make it secret again: the earlier commit remains reachable. The existing experiments must not be described as independently blind based only on this repository layout. Some reports also disclose that graders could infer conditions from writing style. The strongest defensible wording is that responses were shuffled and graders were not explicitly told the mapping, while blinding was imperfect and the key material was published with the corpus.

Do not rewrite the historical records to imply that the keys were never exposed. Preserve them for auditability and describe the limitation.

## Evidence classes

Use these distinctions when summarising results:

1. **Reproducible from this repository** — protocol, inputs, responses, mapping, scoring material, and required fixtures are present and accessible.
2. **Objectively checked within the recorded run** — a stated check (for example, tests or file inspection) was performed and its output or method is recorded. This does not by itself establish independent replication.
3. **Subjectively graded** — a model or person judged quality, clarity, usefulness, or ranking. Report grader count, model family, sample size, and any visible condition cues.
4. **Partially reproducible / source withheld** — required source material, reviewer inputs, or scoring ground truth is intentionally absent. Report the result as an internal record, not an independently reproducible experiment.
5. **Proposal, not validated change** — a candidate skill revision has been tested or discussed but has not been promoted to the canonical skill.

A single experiment may contain more than one evidence class. Do not collapse these into a single confidence label.

## Peer Review Test 02

The underlying hypothesis and review material were withheld. The report is useful as an internal account of a multi-reviewer collation exercise, but the scoring baseline and full input set cannot be independently reconstructed from this repository. Treat its numerical result as internally documented, not independently reproducible.

## Future blind-test handling

For future tests, keep condition keys and any answer/grading rubric that would reveal conditions outside the public response corpus until grading is complete. Publish them afterwards in a clearly labelled audit release, or retain them privately if disclosure would compromise a continuing evaluation. Record who had access to the key and when it was released.

A new test should use fresh, independently generated responses. Moving or deleting an already-published key does not restore blinding for historical runs.

## Structural validation

Run:

```sh
python tools/validate_evidence.py
```

The validator checks key-file JSON, mapping uniqueness, and whether each mapped response token appears in the associated evidence folder. It does **not** validate the truth of experiment claims, scientific correctness, grader independence, or whether blinding succeeded.
