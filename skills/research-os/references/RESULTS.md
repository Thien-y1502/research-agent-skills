# Results, provenance, statistics, and frozen-evidence audit

Open when the author supplies output logs, result tables, plots, scripts, or a frozen experiment bundle and requests interpretation, quality assessment or writeability.

## 1. Establish source of truth without rerunning

Inventory actual files and artifacts: `run manifest; code/config; dataset split definition; raw predictions or per-run logs; summary table; figures; manuscript; fixed constraints`. A summary table alone is enough for a bounded descriptive audit, not enough to verify every underlying run or claim. Mark missing sources precisely. Never claim a raw audit when only published-style tables were accessible.

If `experiment_frozen = true`, preserve exact run protocol. Read-only recalculation of already supplied rows is different from re-execution; obtain author approval if doing so could alter frozen outputs or the frozen intended comparison. Do not add seeds, metrics, baselines, plots or runs as mandatory revisions.

## 2. Integrity checks

- **Lineage:** every result must link to dataset version/split, run or file location, model variant, metric definition and aggregation unit.
- **Arithmetic:** when individual rows are available, check denominators, averaging schemes (micro/macro/weighted), signs, scales, rounding and confidence intervals. Label calculations as re-derived.
- **Statistical unit:** identify cases vs subjects vs independent runs, repeated seeds, bootstrap resamples, and dependency in paired comparisons.
- **Comparison fairness:** split, preprocessing, parameter budget, tuning, compute, external resources and threshold selection.
- **Leakage and selection:** train-validation-test separation, no test-driven tuning, no duplicated examples across groups, no post-hoc primary metric swap.
- **Figure-table-text sync:** numbers, metric names, confidence intervals, significance marks, panel labels and negative results.
- **Theory-code-experiment alignment:** actual loss/objective/operator equals claimed mechanism and tested ablation; otherwise narrow inference.

A missing design fact is an `UNVERIFIED` limit, not automatically proof that leakage occurred. A theoretical property is `NOT_TESTED` until actual conditions and checks are shown.

## 3. Interpreting outcomes

Report strongest positive finding, relevant null/negative result, uncertainties and known failure regimes. For overlapping intervals or low power, avoid both "equivalent" and "definitely different" without appropriate analysis. Mixed results may support a domain-conditional contribution. Explain whether observed improvements support the claimed mechanism or merely the end-to-end pipeline.

Distinguish `descriptive best score`, `replicated effect`, `statistically supported comparison`, `causal mechanism`, and `out-of-distribution/generalization` claims. Each has different evidence requirements.

If a plot lacks raw data or a figure claims more than its contents establish, propose weaker wording without changing the plot or the reported numbers.

## 4. Explicit audit output

Provide a compact ledger:

`Claim ID | exact proposed sentence | source file/run/figure | verification scope | status | permissible manuscript wording | unresolved issue`.

Classify findings as `BLOCKING` (invalidates a central inference), `MAJOR_NONBLOCKING` (weakens confidence/position), `MINOR` (presentation), `NOT_TESTED` (no direct check). A frozen experiment is not a reason to make up a missing ablation; choose a narrower conclusion or a justified limitation.

## 5. Handoff

Deliver `what is supported`, `what is ruled out`, `what remains hypothetical`, and `which figures/tables substantiate each manuscript claim`. Populate `research-handoff/v1`; keep all analysis timestamps and source locations. Say explicitly if submission readiness remains venue-conditional and whether source-level validation was or was not possible.

## Figure-level integrity gate

For any plot, diagram or figure supplied with results, apply `references/FIGURE_EVIDENCE_AUDIT.md`: inspect axis units, sample/replication level, valid interval source, missingness, exact model diagram edges and source->panel->claim trace. Use `references/FIGURE_MANIFEST.md` for handoff where helpful. A polished chart is not new evidence and a frozen protocol is not silently extendable.
