# Returned Result Forensics and Scientific Iteration


## Contents

- Purpose
- 1. Package integrity first
- 2. Protocol reconciliation
- 3. Baseline sanity
- 4. Per-RQ analysis
- 5. Mechanism audit
- 6. Failure classification
- 7. Iteration decision
- 8. Test-set contamination rule
- 9. Failure/negative archive
- 10. Experiment freeze
- 11. Claim freeze

## Purpose

Use this reference when inspecting a returned experiment package. Result review begins with evidence integrity, not with asking whether the proposed method wins.

## 1. Package integrity first

Check:

- required files/directories;
- manifest readability;
- experiment ID/config hash consistency;
- environment/hardware metadata;
- dataset/split identity;
- expected methods/baselines;
- expected seeds/repetitions;
- failed/incomplete runs;
- exceptions;
- NaN/Inf;
- duplicate rows/runs;
- missing statistics;
- stale outputs from prior experiment versions.

## 2. Protocol reconciliation

Compare returned evidence against the frozen experiment contract:

- same research questions;
- same primary metrics;
- same split;
- same tuning budgets;
- same baseline versions;
- same seed policy;
- same robustness conditions;
- same failure/exclusion rules.

Any deviation must be classified as benign, justified protocol amendment, or invalidating change.

## 3. Baseline sanity

Before comparing the proposed method, confirm each baseline behaves plausibly:

- metric range;
- convergence/training curve;
- known benchmark scale when available;
- tuning completion;
- no obvious implementation failure;
- no unfairly low compute budget.

A broken baseline cannot support superiority.

## 4. Per-RQ analysis

For each research question report:

- exact claim under test;
- evidence files/runs;
- strongest relevant comparator;
- observed effect;
- uncertainty;
- statistical analysis;
- effect size;
- mechanism evidence;
- adverse results;
- cost;
- status: PASS, PARTIALLY_SUPPORTED, FAIL, INCONCLUSIVE, or UNRESOLVED.

## 5. Mechanism audit

Ask whether the evidence distinguishes the intended mechanism from:

- greater capacity;
- extra compute;
- extra data;
- stronger preprocessing;
- regularization;
- random chance;
- changed fallback behavior;
- altered threshold;
- data leakage;
- quantum circuit expressivity that is classically simulable.

## 6. Failure classification

When results are weak classify the root cause before changing anything:

- BUG;
- NUMERICAL_INSTABILITY;
- OPTIMIZATION_FAILURE;
- UNDERPOWERED;
- BASELINE_STRONGER_THAN_EXPECTED;
- METHOD_WEAKNESS;
- ASSUMPTION_FAILURE;
- DATA_MISMATCH;
- METRIC_MISMATCH;
- THEORY_MISMATCH;
- RESOURCE_BOTTLENECK;
- GENERALIZATION_FAILURE;
- UNRESOLVED.

## 7. Iteration decision

Possible actions:

- fix bug and rerun the affected scope;
- improve optimization under a predeclared fair budget;
- redesign a mechanism;
- change the research question;
- narrow the claim;
- add a discriminating ablation;
- add a stronger baseline;
- collect independent evidence;
- stop the direction.

Do not modify multiple scientific components at once unless the redesign explicitly changes the method family.

## 8. Test-set contamination rule

If final test results informed a material method change, treat that test evidence as development evidence. Prefer a fresh holdout, independent dataset, temporal/site split, or future benchmark for confirmatory claims.

## 9. Failure/negative archive

Keep:

- failed seeds;
- unstable configurations;
- parity results;
- losing baselines;
- robustness failures;
- resource blowups;
- invalid assumptions.

These records protect against repeating dead ends and may support limitations or a negative-result contribution.

## 10. Experiment freeze

Freeze only when:

- package integrity is acceptable;
- protocol deviations are resolved;
- baseline fairness is acceptable;
- statistics match the estimand/unit;
- core claim evidence is sufficient or appropriately downgraded;
- important negative results are retained;
- resource/cost evidence is available when claimed;
- theory and experiments are consistent;
- results are reproducible from stored artifacts to a reasonable degree.

## 11. Claim freeze

For each claim set one status:

- PROVEN;
- SUPPORTED;
- PARTIALLY_SUPPORTED;
- HYPOTHESIZED;
- UNRESOLVED;
- REJECTED.

Only PROVEN/SUPPORTED/PARTIALLY_SUPPORTED claims may be stated affirmatively, with wording matched to scope and evidence strength.
