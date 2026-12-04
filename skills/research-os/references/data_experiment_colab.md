# Data, Experiment, and Optional Resumable Colab Standard

## Contents

1. Evidence-first dataset selection
2. Dataset audit
3. Experiment contract
4. Baseline fairness
5. Falsification design
6. Colab execution boundary
7. Drive persistence and resume
8. Checkpoint integrity
9. Compute-efficiency sequence
10. Result ZIP contract
11. Iteration without test-set overfitting

## 1. Evidence-first dataset selection

Select data through:

`claim -> required observable -> required variation/contrast -> dataset properties -> candidate dataset`.

Do not choose a dataset first and invent a claim around whatever metric improves.

Multi-domain validation is justified only when the same scientific structure, assumptions, and target mechanism exist across domains. Do not combine unrelated domains to make a paper appear broader.

## 2. Dataset audit

For every dataset, record:

- source and stable identifier/URL/DOI where available;
- license and usage constraints;
- collection period;
- population/system represented;
- sampling process;
- task definition;
- label-generation process;
- missing values;
- duplicate and near-duplicate checks;
- leakage routes;
- train/validation/test split logic;
- temporal/site/subject grouping when relevant;
- class balance;
- preprocessing;
- confounders;
- known bias/measurement error;
- distribution shift and realism;
- independent statistical unit.

The test split must not become a development set through repeated inspection and redesign.

## 3. Experiment contract

Freeze a machine-readable experiment contract before final test evidence. Use `assets/experiment_contract.template.json` as a starting point and validate with `scripts/validate_experiment_contract.py`.

The contract must identify:

- experiment ID and scientific version;
- research questions;
- claims tested;
- datasets and split policy;
- proposed method configuration;
- simple, standard, strong recent, closest, and best-known relevant baselines where applicable;
- baseline tuning budget;
- primary and secondary metrics;
- statistical unit;
- seeds/repetitions and justification;
- uncertainty/statistical plan;
- ablations;
- negative controls;
- robustness/OOD/noise conditions;
- cost/resource measurements;
- stopping/failure rules;
- expected falsifiers;
- whether the contract was frozen before final test inspection.

## 4. Baseline fairness

Match, as closely as scientifically reasonable:

- data access;
- preprocessing;
- split;
- feature information;
- tuning opportunity;
- training budget;
- compute/resource budget;
- early-stopping policy;
- evaluation metric;
- test timing.

If exact budget equality is impossible, disclose the asymmetry and analyze its effect.

A baseline that is intentionally under-tuned invalidates superiority claims.

## 5. Falsification design

For every major claim define:

- result that supports it;
- result that contradicts it;
- rival explanation;
- discriminating experiment;
- negative control;
- ablation isolating the mechanism;
- robustness condition challenging the claim boundary.

Do not use one AUROC/accuracy number to support unrelated components.

## 6. Optional Colab execution boundary

When expensive computation must be run by the human researcher on Google Colab (or an equivalent external compute backend):

1. Generate a self-contained Colab notebook (or reproducible execution script).
2. Validate notebook or script structure locally.
3. Label execution state `USER_EXECUTION_REQUIRED` until returned outputs are inspected.
4. Do not write empirical numbers into the manuscript from planned or mock outputs.
5. When the researcher returns the result ZIP, verify the package and only then update evidence states.

## 7. Drive persistence and resume

Every serious long-running Colab notebook should support Google Drive persistence unless explicitly disabled for the run.

Default persistent root:

`/content/drive/MyDrive/ResearchRuns/<project>/<experiment_id>/`

Persist at least:

- configuration snapshot and hash;
- dataset/split identifiers and hashes when practical;
- completed-stage state;
- completed seed/repetition state;
- model checkpoints;
- optimizer/scheduler state when needed for exact training resume;
- logs;
- partial raw results;
- environment/hardware metadata;
- integrity metadata.

Distinguish:

- `NEW`: no compatible state;
- `RESUME`: compatible incomplete state exists;
- `COMPLETE`: final validated state exists;
- `INVALIDATED`: stored state does not match current configuration/data/split.

Never reuse an incompatible checkpoint merely to save compute.

## 8. Checkpoint integrity

Where practical use atomic writes:

1. write temporary state/checkpoint;
2. flush/close;
3. validate readability and expected metadata;
4. replace the canonical file atomically.

Mark a stage complete only after its output has been validated.

A network interruption during a write must not destroy the last known-good checkpoint.

## 9. Compute-efficiency sequence

Run progressively:

1. dependency/import smoke test;
2. tiny data pipeline test;
3. one-batch/one-epoch or minimal algorithm test;
4. baseline sanity run;
5. small-scale proposed method run;
6. full baselines;
7. full proposed method;
8. ablations;
9. robustness/stress tests;
10. final statistics/figures/package.

Skip a stage only when an equivalent validated output already exists and its hashes match.

## 10. Result ZIP contract

The notebook must create a result ZIP containing, at minimum:

- `README_RESULTS.md`;
- `manifest.json`;
- `experiment_contract.json`;
- `environment.json`;
- `hardware.json`;
- `raw_results/`;
- `processed_results/`;
- `statistics/`;
- `logs/`;
- `integrity/`;
- `figures/`;
- `figure_data/`.

Add domain-specific outputs such as checkpoints manifests, ablations, robustness, and cost/resource ledgers. For quantum experiments include `quantum_resources/quantum_ledger.json`.

Experimental ZIPs may use subfolders. Final manuscript submission packages should follow the target venue template's directory structure (or a flat single-directory layout only when explicitly requested by the venue or author).

## 11. Iteration without test-set overfitting

When a returned experiment is weak or fails:

1. classify the cause: bug, optimization instability, method weakness, assumption failure, data mismatch, variance, stronger baseline, or invalid theoretical expectation;
2. state the scientific reason for modification;
3. preserve the old experiment record;
4. create a new experiment version when the scientific configuration changes materially;
5. avoid repeatedly using the same final test as a tuning oracle.

If substantial redesign occurs after final-test inspection, treat that test as development evidence. Seek a fresh holdout, dataset, temporal/site split, or independent confirmation when feasible.

Never remove bad seeds, losing datasets, or inconvenient metrics solely to obtain a favorable result.
