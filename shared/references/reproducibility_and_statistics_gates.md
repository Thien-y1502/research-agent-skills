# Reproducibility, data, statistical integrity and independent verification

## Reproducibility levels (record observed state, not aspiration)

- `R0_UNINSPECTABLE`: insufficient method/artifact detail for inspection.
- `R1_INSPECTABLE`: code and algorithm/config/data access instructions allow inspection, but no executable reproduction was verified.
- `R2_RESULTS_REGENERATED`: exact source result records reproduce manuscript tables/figures/statistics using supplied scripts and environment; training or simulator rerun is not asserted.
- `R3_END_TO_END_RERUN`: preprocessing, fitting/calibration, evaluation and every reported figure/table are actually rerun from authorized raw inputs in a clean compatible environment; tolerances justified where determinism impossible.
- `R4_INDEPENDENT_REPLICATION`: an external or logically independent implementation/evaluation confirms defined results within justified tolerance; a copied notebook by the same agent is not automatically independent replication.

No level may be assigned from a README, provided script, or successful smoke test alone. Record what was directly executed, by whom, platform, date, dependencies, logs, divergences, exact input versions and verification boundaries. Research packaging is not permission to redistribute protected medical/education data or private credentials.

## Experiment contract before final test

Freeze a machine-readable protocol with immutable run ID and hashes for source, configs, dataset versions and splits. Define hypotheses/RQs, target estimands, challenge baselines, disconfirming outcomes, primary metric and conditioning population, statistical unit and independence graph, inference families/corrections, seeds, sample/power budget, hyperparameter strategy, leakage barriers, ablations, negative controls, stress conditions, runtime and stop/early termination/failure rules. Unexpected experimental amendments get a new revision with reason and do not silently reuse the former confirmatory label. Treat adaptive exploration as exploratory until independently confirmed.

## Data contract

Document consent/license/access, acquisition date and version, population and inclusion criteria, modality, units, timeline, label generation, missingness, duplicates, groups/entities/subjects, data source changes, exclusions, stratification, domain shift and subgroup coverage. Record feature transforms and exact fitting partitions. If a new dataset is proposed, distinguish a *genuinely new dataset contribution* (new collection/annotations/task) from a recently released dataset used as a benchmark. Cross-domain evaluation establishes only the tested common decision structure and its limits, not universal generality.

## Independence and resampling

Specify whether the genuinely independent unit is subject, seed, dataset, original source case, environment, organization or hardware batch. Do not treat nested rows (same patient across visits, same source across explanations, same quantum circuit across shot records, same training seed across hyperparameters) as independent replicates. Use paired differences and hierarchical/cluster methods as justified by the design; report the bootstrap unit, resample hierarchy, number of replicates and confidence coverage. Do not confuse confidence intervals with prediction intervals or Bayes credible intervals.

## Metrics and numerical identities

A metric registry is required for every headline number. Each row: name/ID, equation, population, conditions, numerator, denominator, unit, orientation, permitted range, independent unit, aggregation, zero-denominator rule, source file/column and implementation. For `a_i=b_i*c_i` checked per run, generally `mean(a) != mean(b)*mean(c)`; verify aggregation identities only at their valid level. Mark conditional ratio as `UNDEFINED` if denominator is zero; do not substitute zero or one without a separately labelled convention and rationale. Keep raw counts and sample sizes.

## Fairness, holdouts and calibration

Information fairness and output/coverage parity are **distinct dimensions**. Audit attacked validation access, target class and future information, pretrained data, class labels, tuning effort, compute, model calls, shot/probe budgets and decision actions for each comparator. For conformal/coverage/risk/bounds, map *every* mathematical assumption to construction and code: exchangeability, split independence, score fixing, data-dependent normalization, conditional binning and selection, feedback and optional stopping. An empirical coverage plot is not a finite-sample theorem.

## Failure and missingness reporting

Do not hide infeasible policy counts, convergence failures, failed seeds, censored timeouts, NaN, privacy-blocked data, no-shots states, tiny subgroups, extreme tradeoffs or missing comparator output. Distinguish `NOT_MEASURED`/`NOT_APPLICABLE`/`UNDEFINED`/`FAILED`/`EXCLUDED` and give the corresponding denominator. A comparison for which one party was never evaluated is not an observed zero difference.

## Artifact manifest

For every file record: relative path, SHA-256, role, dataset/license restrictions, producer command, dependencies, input hashes, output hash, run ID, seeds and state. Publish a one-step command only if actually run successfully in the specified environment; otherwise say `UNTESTED COMMAND`. Check pointers/DOIs live through the official repository; a syntactically valid DOI is not proof the record resolves.

## Evidence and release gates

1. `SOURCE_AUTHENTICITY` source existence and content inspected.
2. `THEORY_VALIDITY` proof and assumption coverage.
3. `ALGORITHM_MATCH` formula/algorithm/code/branch equivalence.
4. `DATA_LEAKAGE` group/time/split/label lineage.
5. `BASELINE_FAIRNESS` information/tuning/resource/action parity.
6. `STATISTICAL_VALIDITY` estimand, sampling unit, uncertainty and multiplicity.
7. `METRIC_VALIDITY` denominator, conditioning and reconciliation.
8. `FIGURE_INTEGRITY` raw-to-plot-to-text provenance and visual QA.
9. `REPRODUCIBILITY_R2` results regenerated.
10. `REPRODUCIBILITY_R3` independent clean end-to-end re-execution when requested/feasible.
11. `REVIEW_PREVENTION` all applicable root-cause controls passed.
12. `VENUE_CONFORMITY` official current track/stage policies.

State `PASS`, `CONDITIONAL_PASS`, `NOT_TESTED`, `FAIL` or `UNRESOLVED` individually; a missing external dataset cannot be treated as passing `R3`. No 'Q1 guaranteed' verdict follows from any gate.
