# Scientific source of truth and author control

Open before a full manuscript, method rewrite, numerical Results text, or reconciliation of inconsistent files. For a small sentence edit, reuse what is supplied; do not demand a structured project database.

## 1. Source hierarchy is claim-specific

| Claim type | Strongest local authority | What is not enough |
|---|---|---|
| Implemented method | inspected code + configuration + run revision | figure depicting a possible architecture |
| Observed value | final frozen result table, traceable run/log, metric definition | draft prose or optimistic summary |
| Theoretical guarantee | fully stated theorem and checked proof with assumptions | empirical chart or intuitive mechanism |
| Prior-work fact | inspected primary source at correct version/section + verified metadata | plausible title, DOI only or abstract extrapolation |
| Venue requirement | currently effective official journal/track/year instructions | old template or generic Nature style |
| Authors, ethics, availability | author-approved factual statement or actual repository/access rules | guessed names, contribution initials or promised future release |

An existing `research-handoff/v1` artifact is useful for orientation, but is a record, not stronger than underlying inspected data or code. If two sources disagree, report the exact conflict and pause only the affected claim. Never overwrite one with inferred truth.

## 2. Immutable decisions and locked experiments

Capture protected paragraphs, final tables, dataset selection, model variant, ablations, metrics, split definitions, plot IDs, file names, and output revision. Treat an author request of "no more experiments" as hard scope: do not propose re-running, adding seeds or altering baselines as a mandatory writing step. A concern may still require narrowing a claim, disclosing a limitation or correcting a reference.

For cross-session work, use a decision log with `date/revision | choice | reason | authorization | affected claims`. Mark draft markers as `TODO-SOURCE`, `TODO-AUTHOR`, `TODO-RENDER`, `TODO-VERIFY` or `TODO-VENUE`; do not leave such markers in a submitted deliverable.

## 3. Claim-evidence ledger

Use `assets/claim-evidence-ledger.csv` or a Markdown equivalent, one line per substantive assertion:

`claim_id | exact claim | section | evidence_id and file/section | status | safe wording | unresolved/next action`.

Keep separate support categories: direct measured result, descriptive calculation, theorem/proof, external literature, and contextual motivation. A verified DOI supports paper identity, not every assertion attributed to that paper.

## 4. Numeric and symbolic integrity

Freeze reported value, decimal precision, percentage-vs-percentage-point semantics, averaging unit, uncertainty, dataset split, baseline naming, model/variant and direction. Define notation once and use consistently. If a figure/table differs from prose, identify which is authoritative and flag the mismatch; do not silently reconcile numbers by averaging or copying the most favorable one.

For model diagrams, map every box and arrow to inspected computation, including which representations feed heads, whether losses act on features or outputs, and what gradient flow actually receives. Unknown code path -> label `NOT_VERIFIED`; do not invent an arrow.

## 5. Edit scope and deliverables

Honor `diagnose-only`, `suggest changes`, `light-touch edit`, `section rewrite`, or `full restructuring` as distinct author permissions. Never modify byline, statements of competing interests or data-sharing claims without evidence and explicit author review. End with a `source-of-truth inventory`, concrete `edits made`, `edits proposed but not authorized`, and `remaining unchecked facts` where substantive.
