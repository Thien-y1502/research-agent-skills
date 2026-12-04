# Multi-round reviewer revision, survey and reproducibility protocol

## External round intake and classification

Collect editor decision, all reviewer comments, prior submitted/marked/clean versions, response letters, supplements, table/figure/source ZIP and execution artifacts. For each item record `reviewer_id`, `round`, `exact_quote_or_faithful_paraphrase`, source, page/section, issue type, scientific cause, potentially invalidated statements, required new evidence, acceptable scientific alternative, proposed change, affected files, tests, status and reviewer-resolution rationale. Separate author-authored/simulated independent review from journal-issued review.

Do not automatically accept or oppose reviewer interpretations; check both the reviewer premise and author evidence. Root-cause classification: new method/novelty collision; theorem assumption; algorithm inconsistency; dataset/split; estimand/metric; confounder/baseline fairness; statistical unit; uncertainty; leakage; external validity; figure/data mismatch; artifact accessibility; ethics/security; compliance/style.

## Revision invariants

A revision cannot silently replace the scientific study by changing final-test seeds/splits or retuning thresholds in response to an unfavorable review, unless the new protocol is declared and fresh independent evidence is collected. Preserve source of truth, experiment version, prior results (including negative runs), change history, policy selection and old/new output hashes. All material changes to methods or evaluation must trigger downstream rechecks (proof assumptions, result statistics, figure data, abstract, conclusion, claims, references).

## Rebuttal standard

Each response should: (i) acknowledge the precise concern neutrally, (ii) give factual resolution with data/proof or candidly explain nonresolution, (iii) specify the exact manuscript/figure/table/citation location, (iv) report whether raw outputs were changed or merely reinterpreted, (v) identify remaining scope limitations. A response saying 'now clarified' without a checkable change is not completion. Clean vs marked manuscripts must contain the same scientific content; change markup should only reflect the current revision if required. Do not cite an unresolvable dataset DOI as independently verified; give the archive fallback and label status.

## Survey/systematic review / PRISMA

- Lock review protocol (scope, review questions, databases, query strings/time, inclusion/exclusion, date range, dedupe rules, screen criteria and deviations) before final synthesis; mark any retrospective changes.
- Keep **raw records -> within-source dedupe -> across-source work-family dedupe -> title/abstract screening -> full-text screening -> final included sources** explicitly countable. PRISMA totals must reconcile; do not confuse number of search hits with distinct studies.
- For each full-text judgement store reviewer identity, independence level, criterion-specific decision, page/paragraph evidence, confidence/notes, disagreement adjudication and unresolved bibliographic record. A packet prepared for human review is **not completed human review**.
- Map review results by mathematical mechanism, assumptions, empirical comparison, reproducibility, negative evidence and causal constraints; distinguish authors' assertions from verified empirical findings and field-level consensus.
- In science-map figures, every node/edge should derive from a documented bibliographic relation or reproducible similarity method, with legend describing whether linkage is citation, co-authorship, semantic proximity or subject taxonomy.
- Record missing full text, version supersession, missing DOI, preprints versus published versions, unverified quartiles and reasons for exclusion instead of silently imputing metadata.

## Editorial and scientific gates

Do not label a manuscript READY solely because required revisions have been written in an author response. Verify actual changed text; independently rerun affected computations and figure/table reconciliations; audit entire final PDF visually and keep portal/upload metadata as a separate human checklist. Major scientific omissions remain `UNRESOLVED` or `NOT_TESTED` even when the venue requests only minor edits; follow the explicit project-specific scope for permissible reruns.
