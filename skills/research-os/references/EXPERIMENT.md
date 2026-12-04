# Experimental design and prespecified evidence contract

Open for study planning, baseline/ablation requests, experiment design audits, or pre-registration-style freezes. This is a design contract, not an instruction to run a model without permission. For frozen existing experiments, go to `RESULTS.md` instead.

## 1. Question to measurement

For each research question, create a record:

`RQ_ID | hypothesis and alternative | estimand | target population/data distribution | independent experimental unit | metric and direction | relevant intervention/comparator | success/failure interpretation`.

Distinguish the **unit of assignment**, **unit of measurement**, and **unit of statistical inference**. A split across examples from one source person, patient, speaker, session, subject, document, or time series may leak dependence. Random seeds are not automatically independent data populations; data sets are not automatically exchangeable replicates.

## 2. Data and leakage

Define data source/version/licensing, inclusion-exclusion criteria, split type, grouping, labels, overlap, deduplication, training/validation/test access, preprocessing fit scope, hyperparameter selection scope and whether test results were observed during development. For LLM/benchmark work add contamination checks when relevant; for longitudinal data, avoid future information in past predictions. Prefer clear audit of existing splits over inventing a new split after results freeze.

## 3. Comparators and fairness

Choose strongest directly relevant published comparator plus simple/cheap classical baseline and implementation-compatible ablations where resources allow. Align dataset access, preprocessing, train/test split, parameterization, tuning budget, model size, effective data, compute, evaluation protocol, metric and decision threshold. A quantum/classical comparison must expose data encoding cost, shots, circuits, optimization burden and simulator/hardware regime.

Never select a strawman solely to create a positive win. Record any fairness compromises as limitations.

## 4. Minimal decisive experimental design

The minimum test set should distinguish the proposed explanation from at least one competing explanation:

- **E0 Main:** target metric on same split and budget vs strongest fair baseline.
- **E1 Mechanism:** one crucial ablation removing/replacing the claimed technical object, not a random component.
- **E2 Robustness/generalization:** meaningful shift, data scarcity, noise or alternative regime if the central claim mentions it.
- **E3 Cost/stability:** compute, memory, energy, training time, circuit depth, inference or shot cost if efficiency is claimed.

Do not require every E0-E3 for every project. Select tests by claim. Under a strict fixed budget, make one decisive test better rather than ten superficial comparisons.

## 5. Analysis and uncertainty

Specify the aggregation unit, metric, confidence interval/uncertainty method, number and role of seeds/replications, planned comparisons, handling of missing runs, multiple-testing correction when appropriate, and practical vs statistical significance. Use pairing when benchmark items and runs are truly paired. For bounded metrics, ensure intervals and tests respect their scale. Never derive p-values from aggregate means alone.

Guard against pseudo-replication, benchmark selection on test data, non-independent trials, undisclosed tuning, rank-only analysis, reporting only the best seed, or treating confidence-interval overlap as a universal significance test.

## 6. Feasibility and reproducibility

Specify estimated CPU/GPU/quantum resources and access route, storage, maximum runtime and failure fallback. Call budget quantities **estimates** until measured. Prefer open datasets, published model checkpoints and accessible simulation if compatible with the question and project constraints. Record versions, seeds, hardware type, environment, code commit, hyperparameters and logging artifacts. Never assert resource availability not checked in this session.

## 7. Freeze boundary

Before execution, propose a contract with one clear version (`v1`, timestamp if available). Upon explicit freeze: `experiment_frozen: true`, `frozen_spec_location`, `frozen_results_location` and a change policy. Any later changes require explicit author authorization and a new version. If evidence reveals an error, report its impact and revise the interpretation; do not silently re-run or substitute outcomes.

## 8. Deliverables

Provide an experiment contract, table of RQs/baselines/ablation/metrics, leakage and fairness checklist, analysis plan, budget, success criteria, failure/negative-result interpretation and reproducibility manifest. Use `assets/experiment-contract-template.md` for a standalone document. Do not fabricate cells in a results table: label all projected outcomes `HYPOTHESIZED`.

## Figure-first readout plan

Consult `references/FIGURE_RESEARCH_DESIGN.md` before freezing a visualization-dependent study. Pair each RQ/estimand with its planned data unit, evidence capture fields, primary panel and negative-result interpretation. Add only expected **HYPOTHESIZED** patterns, never projected numeric results. For frozen data this plan must not expand experiments. Record in `assets/figure-storyboard-template.md`.
