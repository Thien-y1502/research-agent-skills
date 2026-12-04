# Result Forensics, Statistics, and Evidence Freeze

## Contents

1. Integrity before interpretation
2. Statistical unit
3. Uncertainty and effect
4. Multiplicity and selection
5. Mechanism evidence
6. Robustness and failure analysis
7. Cost and scalability
8. Evidence freeze

## 1. Integrity before interpretation

Before reading headline performance, verify:

- expected runs are present;
- no silent exceptions or aborted runs;
- no NaN/Inf contamination;
- configuration hashes match the contract;
- dataset/split identifiers match;
- seeds/repetitions are complete;
- baseline budgets match the declared protocol;
- logs do not indicate fallback behavior that changes the method;
- all primary metrics were generated;
- ablation/robustness runs required by the contract exist;
- returned figures are reproducible from included data.

A numerically attractive result with an integrity failure is not a valid positive result.

## 2. Statistical unit

Identify the independent unit before choosing a test or bootstrap scheme.

Examples may include:

- patient/student/user;
- site/device;
- graph/environment;
- dataset;
- independently trained seed;
- hardware calibration run;
- independent simulation instance.

Repeated rows, frames, patches, windows, timesteps, or measurements from the same independent unit are not automatically independent replicates.

Avoid pseudoreplication.

## 3. Uncertainty and effect

Report uncertainty appropriate to the design, such as:

- confidence intervals;
- bootstrap intervals at the correct unit;
- standard errors for valid independent replications;
- median/IQR for skewed distributions;
- credible intervals where a justified Bayesian model is used.

Report effect size or practically meaningful magnitude alongside p-values where applicable.

Do not describe a tiny numerical difference as meaningful merely because a test returns a small p-value.

## 4. Multiplicity and selection

Audit:

- number of tested hypotheses/metrics/datasets;
- whether a primary endpoint was predeclared;
- multiple-comparison control when appropriate;
- model/seed/threshold selection process;
- whether hyperparameter search used validation rather than final test;
- whether only favorable subgroups were reported.

Distinguish exploratory findings from confirmatory evidence.

## 5. Mechanism evidence

A main result establishes performance, not necessarily mechanism.

Use:

- component ablations;
- matched controls;
- interventions;
- resource removal/preservation experiments;
- sensitivity analysis;
- diagnostic observables;
- rival-explanation tests.

A mechanism claim must survive an experiment designed specifically to distinguish that mechanism from alternatives.

## 6. Robustness and failure analysis

Probe scientifically relevant variation:

- noise;
- distribution shift;
- OOD data;
- scale;
- dataset/domain;
- hyperparameter sensitivity;
- resource constraints;
- missing/corrupted inputs;
- adversarial perturbation where relevant;
- assumption violation.

Keep negative results and boundary cases. A controlled failure can define the method's validity region and strengthen the scientific contribution.

## 7. Cost and scalability

Report the resource corresponding to the claim:

- wall-clock;
- CPU/GPU memory;
- parameter count;
- training/inference calls;
- communication/I/O;
- sample/query count;
- qubits/depth/shots;
- QEC/mitigation overhead;
- energy only when measured/estimated under a defensible protocol.

Separate simulator computation time from end-to-end deployment latency.

Analyze scaling across relevant dimensions rather than one toy configuration when scalability is claimed.

## 8. Evidence freeze

Freeze a result only when:

- integrity checks pass;
- primary analyses match the contract or documented deviations are justified;
- baseline fairness is acceptable;
- statistics use the correct unit;
- the claim scope matches observed evidence;
- mechanism claims have direct support;
- negative results and limitations are preserved;
- resource/cost claims are properly scoped.

After freeze, manuscript drafting may summarize or round according to an explicit precision rule but must never alter scientific values or omit inconvenient evidence needed to delimit the claim.
