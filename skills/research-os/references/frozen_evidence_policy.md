# Frozen experimental evidence and permitted transformations

## Contents
- Lock declarations
- Change classification
- Release conditions

## Lock declarations
Distinguish `experiment_frozen` (run protocol and new runs forbidden), `results_frozen` (raw and approved summary outputs locked), and `analysis_frozen` (reported derived statistics and their interpretations locked). If the author declares experiments or results frozen, honor the strictest applicable reading until clarified; do not plan a new run by default. Preserve input file hashes and a non-destructive provenance log.

## Change classification
- `DISPLAY_ONLY`: line width, layout, type size, color, panel arrangement and faithful caption display. Must not silently change sorting, filtering, data aggregation, scale meaning, uncertainty construction or output values.
- `READ_ONLY_RECALCULATION`: computes descriptive or inferential quantities from existing immutable data. Requires an explicit analysis protocol; if approved analysis/claims are frozen, ask for authorization before modifying published values. Record old/new expressions and affected manuscript locations.
- `NEW_EXPERIMENT`: any new dataset, split, seed, baseline, model retraining, metric measurement, parameter sweep or hardware result. Forbidden without explicit author approval when frozen.

An author request to "revise this paper" is not permission to unfreeze. A reviewer request does not grant execution consent. When evidence is insufficient, document the limit and propose wording/claim narrowing as the smallest truthful remedy.

## Release conditions
Compare source numbers to derived plot data; do not alter raw outputs. Mark any unexecuted or inaccessible checks `NOT_TESTED`. A scientifically essential missing baseline may remain a `BLOCKING` concern even when new experiments are forbidden; report the limitation faithfully, and do not pretend the concern is resolved by rewriting.
