# Reviewer-side audit and author-side response

Open for critique, harsh review, top-journal readiness, reviewer comment parsing, point-by-point rebuttals and revision letters. Be skeptical and fair: require evidence for an objection, and preserve what the paper already earns.

## 1. Referee report

Reconstruct the strongest defensible contribution first, with 2-3 specific strengths. Then audit ten lenses: significance, direct prior work/novelty, formulation/access assumptions, proof/algorithm, evaluation design/leakage, comparator fairness, statistical unit/uncertainty, cost/scaling, figure/readability, and venue/reproducibility/ethics.

Every major finding must include:

`location/quoted claim -> diagnosis -> accessible supporting evidence or missing fact -> impact on central inference -> minimal sufficient remedy -> severity`.

Severity: `BLOCKING`, `MAJOR_NONBLOCKING`, `MINOR`, `OPTIONAL`, `NOT_TESTED`. `NOT_TESTED` is not a disguised rejection. In the presence of frozen experiments, do not demand extra runs unless the intended central claim cannot be responsibly maintained without them; if narrower wording suffices, provide exact replacement wording.

Report what **should not change**. Resist ritual rejection predictions and empty "needs more novelty" phrases without an explicit closest-work comparison.

## 2. Inventory reviewer asks

Preserve the exact reviewer/area chair numbering and order. Split compound comments into atomic requests. Record required evidence, whether a manuscript change is feasible, where it would appear, and any explicit author constraints. Do not skip a sub-question or write a generic blanket response to a multi-part concern.

`reviewer | comment_id | exact ask | direct answer | evidence/analysis | change location | limitation | status`.

## 3. Answer architecture

Use clear, non-defensive English prose:

- **Direct answer first.** Say what the evidence actually establishes (or why the reviewer is right about a limitation).
- **Reason and evidence.** Quote measured outcomes, equations, figure panels, methods or citations only if verified.
- **Manuscript change.** Give exact section/page/line/figure location when known; otherwise a reliable section identifier. If no change is made, give a specific scientific reason.
- **Boundary.** Do not claim a new experiment, proof, repository, appendix, or corrected file unless it exists and was actually produced.

When disagreeing, rebut the precise interpretation rather than the reviewer's competence. When agreeing, state the fix without making unnecessary admissions about the paper's overall quality. Keep all uncertainty and scope conditions that materially affect a result.

## 4. Revision synchronization

After drafting replies, verify every promised text change appears in the active manuscript and figures and that the line citations, table values, symbol names, and Supplementary references agree. Use the claim-evidence ledger as the anchor. Do not let rebuttal prose describe stronger results than the manuscript.

## 5. Output modes

- `review-only`: report, evidence and prioritized remedies, no edits.
- `comment inventory`: atomic list and answers needed.
- `rebuttal`: complete response letter with actual change mapping.
- `rebuttal audit`: mark unanswered asks, unsupported promises, defensive tone, citation/figure drift and exact corrections.

Close with a conditional readiness statement, not a promise of acceptance.
