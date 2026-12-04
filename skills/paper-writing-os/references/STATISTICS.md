# Statistics and quantitative claim audit

Open for Results, Methods statistics sections, tables, figure legends and confidence statements. The objective is faithful reporting of available results, not retrospective tests designed to yield significance.

## 1. Independent unit and data structure

State experimental unit, number of independent units, clustering, repeated measures, samples per unit, technical replicates, runs/seeds, cohort/dataset versions and sources of random variation. A single dataset scored under ten seeds is not ten independent populations. A bootstrap interval must resample units appropriate to the estimand and dependency structure.

Separate performance uncertainty across examples/subjects, across seeds, across train/test splits, and across domains; they answer different questions. In paired benchmarks, preserve pairing in analysis when justified.

## 2. Quantitative essentials

- Specify metric definition, direction and denominator. For unbalanced classification, macro/micro/weighted F1 are not interchangeable.
- Distinguish percentage points from relative percent improvement; check precision, baseline denominator and orientation of gain.
- Report point estimates with available uncertainty (e.g. CI, spread, IQR, paired differences) if actually measured. Do not reconstruct p-values from means without appropriate raw data or tests.
- State exact comparison and adjustment for multiplicity when performed; do not invent correction after the fact.
- For time, memory, parameters, energy, qubits, circuit depth and shot counts, record hardware/software conditions and what is included in the cost boundary.
- Zero-width, reversed or impossible intervals signal audit errors; avoid drawing inferential conclusions from small rounded differences.

## 3. Interpretation levels

1. `Descriptive`: observed score on stated cases/conditions.
2. `Replicated`: variation across appropriate repeated measurements/runs documented.
3. `Statistical`: specified estimand, valid unit and method, uncertainty reported.
4. `Mechanistic`: controlled design/ablation or proof isolates the alleged cause.
5. `Generalizable`: evidence covers claimed target populations/conditions.

Do not jump from one level to a stronger one. Non-significance is not proof of equivalence or zero effect; significance is not practical importance. Without raw data, a bounded descriptive statement may be the strongest warranted outcome.

## 4. Figure legend / table footnote audit

Every error bar or shaded band is defined (`SD`, `SEM`, `95% CI`, quantile or other); n is unambiguous. Explain repeated units, test, sidedness and adjustments when included. Caption and main text should not disagree on the number of replicates or dataset/split. If required details are unknown, mark as author query rather than guessing.

## 5. Frozen experiment respect

A reviewer may wish for more seeds or baselines, but the author's freeze is binding for this Skill. Identify what those absent runs prevent claiming, then write the strongest honest conclusion from the fixed evidence. Do not edit numeric results or manufacture uncertainty to rescue the narrative.

## Visualization semantics

For any manuscript claim relying on plots, use `references/FIGURE_STATS_ETHICS.md` to check CI/SD/SEM definitions, pairing, independent units, normalization, zero baseline, multiple comparisons and raw image ethics. Never add unreported uncertainty to make figures appear stronger.
