# Data Provenance, Leakage, Confounding, and Baseline Fairness


## Contents

- Purpose
- 1. Dataset provenance record
- 2. Claim-driven dataset selection
- 3. Leakage taxonomy
- 4. Split design
- 5. Duplicate audit
- 6. Preprocessing isolation
- 7. Confounder audit
- 8. Baseline roles
- 9. Tuning fairness
- 10. Compute fairness
- 11. Ablation design
- 12. Negative controls
- 13. Class imbalance and event counts
- 14. Multi-domain evidence
- 15. Data-integrity decision

## Purpose

Use this reference before experiment freeze and again during result forensics. Data and baseline errors can invalidate a paper even when the implementation is technically correct.

## 1. Dataset provenance record

For each dataset record:

- canonical name and version;
- source URL/DOI/repository;
- license;
- collection period;
- population/system represented;
- sampling process;
- inclusion/exclusion rules;
- target/label definition;
- label source and quality;
- known missingness;
- known duplicates;
- known bias;
- unit of observation;
- independent statistical unit;
- preprocessing provenance;
- split provenance.

## 2. Claim-driven dataset selection

Choose datasets from evidence requirements:

claim -> needed observable -> needed contrast/variation -> dataset properties -> candidate datasets.

Do not select a convenient benchmark first and then retrofit a claim.

## 3. Leakage taxonomy

Audit at least:

- direct train/test overlap;
- duplicate and near-duplicate overlap;
- subject/entity overlap when independence requires separation;
- temporal leakage;
- future-information leakage;
- preprocessing fit on full data;
- normalization using test statistics;
- feature selection using test labels;
- target-derived feature leakage;
- metadata/identity leakage;
- augmentation leakage;
- group leakage;
- site/device leakage;
- channel/severity identity leakage;
- language/model-family leakage when benchmarking generated data;
- checkpoint/model-selection leakage through repeated test inspection.

## 4. Split design

Select split logic according to the scientific generalization target:

- random sample split for IID generalization only;
- grouped split for subjects/entities;
- temporal split for future prediction;
- site/device split for cross-domain transfer;
- leave-one-environment-out for environment generalization;
- nested cross-validation for unbiased tuning when data is limited;
- prospective/held-out confirmation when repeated development has consumed earlier test evidence.

Explain why the split represents the target claim.

## 5. Duplicate audit

Check exact and near duplicates when possible. Near-duplicate strategy may include:

- normalized-text hashes;
- perceptual/image similarity;
- sequence similarity;
- feature-space nearest neighbors;
- record IDs and temporal overlap.

Record method and threshold. Do not claim a duplicate-free dataset without a defined test.

## 6. Preprocessing isolation

Any learned preprocessing must fit only on training/development data:

- scaling parameters;
- imputation models;
- vocabulary;
- token statistics;
- feature selectors;
- PCA/representation transforms;
- calibration models;
- oversampling/SMOTE;
- learned encoders.

Transform validation/test data only after fitting.

## 7. Confounder audit

For a claimed method gain, examine whether the proposed method also changes:

- parameter count;
- training epochs;
- optimizer quality;
- learning-rate search budget;
- data amount;
- feature access;
- preprocessing;
- backbone strength;
- number of probes/model calls;
- fallback/intervention frequency;
- test-time augmentation;
- ensemble size;
- compute budget;
- quantum shots/circuit calls;
- privileged metadata.

If multiple factors change, a pure mechanism claim requires matched ablation or a more limited conclusion.

## 8. Baseline roles

Include appropriate roles:

- naive/simple baseline;
- standard classical baseline;
- strongest recent baseline;
- closest technical baseline;
- same-backbone/no-new-mechanism ablation;
- random/negative control;
- oracle upper bound when meaningful;
- dequantized/tensor-network/classical simulator challenger for quantum claims.

Not every project needs every role, but omitted roles require a reason.

## 9. Tuning fairness

Compare tuning opportunity, not just final hyperparameters.

Record for every method:

- search space;
- number of trials;
- optimization method;
- validation data;
- early stopping;
- maximum epochs/iterations;
- hardware/compute budget;
- model-selection metric;
- seed policy.

Do not optimize the proposed method extensively while using baseline defaults unless the baseline source explicitly establishes those defaults as competitive and the asymmetry is justified.

## 10. Compute fairness

When compute differs materially, report:

- wall-clock;
- accelerator type;
- peak memory;
- training steps;
- inference cost;
- model calls;
- total quantum executions/shots;
- preprocessing/state-preparation cost.

A more expensive method may still be scientifically valuable, but superiority must not hide the resource trade-off.

## 11. Ablation design

An ablation should isolate one hypothesized mechanism when possible.

Bad ablation:

"Remove the entire proposed framework."

Better:

- remove objective modification only;
- remove uncertainty module only;
- remove adaptive update only;
- keep parameter count matched;
- keep backbone and training budget fixed.

Ablation conclusions are causal only to the extent that the intervention isolates the component and all other material factors remain controlled.

## 12. Negative controls

Use controls that should not improve if the proposed mechanism is correct. Examples:

- shuffled labels;
- random features matched in dimension;
- permuted graph structure;
- random circuit with matched depth;
- intervention on an irrelevant channel;
- synthetic noise not aligned with the claimed mechanism.

Negative controls help distinguish mechanism from generic capacity or compute.

## 13. Class imbalance and event counts

For rare events report:

- positive count;
- negative count;
- prevalence;
- per-split counts;
- metric sensitivity to prevalence;
- threshold-selection policy.

Do not report AUROC alone when precision/recall or calibration is central to real use.

## 14. Multi-domain evidence

Use multiple domains only when the same formal structure and mechanism apply. Domain breadth that changes the scientific task can create incomparable evidence rather than stronger generalization.

## 15. Data-integrity decision

Return FAIL or UNRESOLVED if:

- split provenance is unknown;
- preprocessing leakage cannot be excluded;
- statistical unit is ambiguous;
- baseline tuning asymmetry could explain the result;
- test data influenced model selection without independent confirmation.
