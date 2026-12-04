# ML, Deep Learning, and Optimization Standard

## Contents

1. Strong baseline doctrine
2. Data and leakage risks
3. Training fairness
4. Architecture novelty
5. Evaluation
6. Robustness and generalization
7. Reproducibility

## 1. Strong baseline doctrine

For ML/DL papers, compare against a technically credible frontier rather than only legacy baselines.

Depending on task, consider:

- simple linear/statistical baseline;
- tree/boosting baseline;
- standard neural baseline;
- strong modern architecture;
- closest method;
- task-specific specialist method.

A new deep model should not be declared strong because it beats an untuned linear model.

## 2. Data and leakage risks

Audit:

- duplicate entities across splits;
- temporal leakage;
- subject/user/site leakage;
- feature engineering using future/test information;
- normalization fitted on all data;
- target proxies;
- augmentation leakage;
- pretraining/test contamination when relevant;
- hyperparameter tuning on test;
- threshold selection on test.

Use group-aware or temporal splitting when the scientific unit requires it.

## 3. Training fairness

Record and compare:

- search space;
- number of trials;
- training epochs/steps;
- early stopping;
- optimizer and scheduler;
- batch size;
- data augmentation;
- initialization;
- model selection criterion;
- compute/hardware budget.

If the proposed model receives a much larger tuning budget, do not attribute the full gain to architecture.

## 4. Architecture novelty

Reject shallow novelty such as:

- adding attention to an existing architecture without a technical obstruction;
- stacking common modules;
- changing activation/width/depth;
- replacing one optimizer;
- adding an adaptive scalar with no mechanism analysis.

Require a capability or property unavailable to the closest architecture and test that property directly.

## 5. Evaluation

Use metrics aligned to the task and cost of errors. For imbalanced classification, accuracy alone is rarely sufficient. For probabilistic prediction, consider calibration. For ranking/retrieval, use ranking metrics. For sequential/control tasks, report trajectory/constraint/success metrics aligned to the decision problem.

Keep primary endpoints distinct from secondary diagnostics.

## 6. Robustness and generalization

When relevant test:

- distribution shift;
- OOD/generalization;
- label noise;
- input perturbation;
- missing features;
- calibration;
- class imbalance;
- domain/site transfer;
- scale;
- computational budget.

Do not generalize beyond the populations/settings actually evaluated.

## 7. Reproducibility

Preserve:

- environment/dependencies;
- seeds;
- configuration;
- split manifest;
- preprocessing;
- raw and processed summaries;
- logs;
- result-generation code;
- figure-generation data/code;
- licenses/provenance.

Avoid passwords, tokens, private identifiers, and hard-coded personal paths in delivered artifacts.
