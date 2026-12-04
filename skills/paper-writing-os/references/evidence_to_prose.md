# Claim/evidence-to-prose audit

## Contents
- Source hierarchy
- Paragraph links
- Two-pass writing
- Citation verification policy
- Downstream invalidation

## Source hierarchy
Executed raw files and verified derivations dominate figures and tables, which dominate manuscript prose. Formal statements and proofs dominate empirical illustrations for theorem claims. Official template rules and venue preferences are applied only after claims are fixed. Check a paper's current active source or commit rather than relying on an earlier snapshot.

## Paragraph links
For every key result or novelty statement retain a working editing ledger row: `manuscript location | exact claim wording | claim_id | evidence_id | source locator/hash | figure/table/theorem | uncertainty/assumption | limits | status`. Missing evidence means an explicitly hypothesized statement or a removed claim. A verified bibliographic record alone does not prove a cited methodological conclusion. Do not infer causal mechanisms from a metric difference alone.

## Two-pass writing
Pass 1 - scientific argument: reconcile quantitative values, definitions, variables, theorem assumptions, baseline fairness, panel content, and sentence-to-evidence support. Identify unsupported words including `first`, `always`, `guaranteed`, `robust`, `significant`, and `advantageous`. Pass 2 - academic language: rewrite for natural English, cohesive paragraphs, accurate nomenclature, and venue-specific structure. Preserve scientific symbols, source numbers, and protected formatting. Internal proof, claim, and status labels belong in working ledgers rather than camera-ready prose unless scientifically meaningful.

## Citation verification policy
Verify primary bibliographic records and the exact semantic relevance of each cited source before citing it. Never fabricate citation support or quotations. For recent-frontier claims, verify current published research alongside foundational primary sources regardless of publication year. Distinguish peer-reviewed journals, conferences, preprints, versions of record, and corrected or retracted articles, and avoid padding references with irrelevant citations.

## Downstream invalidation
If evidence E7 changes, re-check every claim referencing E7, and then re-check every panel, Results sentence, Abstract statement, Discussion point, and Conclusion statement depending on that claim. A clean LaTeX compilation does not certify semantic consistency across figures, prose, and references.
