# ML/DL Task-Specific Research Protocols


## Contents

- Purpose
- 1. Universal ML/DL checks
- 2. Classification
- 3. Regression
- 4. Time series and forecasting
- 5. Graph learning
- 6. Representation/self-supervised learning
- 7. Generative models
- 8. Foundation models/LLMs
- 9. Reinforcement learning
- 10. Offline RL
- 11. Multi-agent RL
- 12. Optimization methods
- 13. Hyperparameter optimization
- 14. Architecture ablation
- 15. Robustness
- 16. Uncertainty
- 17. Explainability/interpretability
- 18. Fairness/bias claims
- 19. Systems/deployment claims
- 20. Required failure analysis

## Purpose

Use this reference for classical machine learning, deep learning, representation learning, generative modeling, graph learning, time series, reinforcement learning, and related experiments. Generic accuracy tables are insufficient; evaluation must match the task and failure model.

## 1. Universal ML/DL checks

Always define:

- prediction/decision target;
- unit of generalization;
- training/validation/test split logic;
- preprocessing fit scope;
- baseline tuning budget;
- primary metrics;
- statistical unit;
- random seeds/repetitions;
- compute budget;
- model selection rule;
- early stopping;
- calibration/uncertainty needs;
- robustness/OOD target;
- failure analysis.

## 2. Classification

Audit:

- class prevalence;
- positive/negative counts;
- threshold selection;
- AUROC and PR relevance;
- sensitivity/specificity/precision when operationally meaningful;
- calibration if probabilities are interpreted;
- confusion matrix normalization;
- subgroup performance when scientifically justified;
- class-weighting/oversampling leakage.

For severe imbalance, do not rely on accuracy or AUROC alone.

## 3. Regression

Report appropriate measures such as:

- MAE;
- RMSE;
- median absolute error;
- R2 only with context;
- calibration/coverage for predictive intervals;
- error across target range;
- heteroscedasticity;
- outlier sensitivity.

Plot residual structure. A single average error can hide systematic bias.

## 4. Time series and forecasting

Require temporal integrity:

- no future leakage;
- rolling/expanding-window design when appropriate;
- forecast horizon definition;
- seasonal/naive baseline;
- train/validation/test chronology;
- retraining schedule;
- exogenous-variable availability at prediction time;
- uncertainty across horizons;
- regime-shift analysis.

Do not use random splits for a future-prediction claim unless scientifically justified.

## 5. Graph learning

Define:

- node/edge/graph prediction unit;
- transductive vs inductive setting;
- graph construction;
- edge leakage;
- temporal leakage;
- message-passing depth;
- neighborhood sampling;
- split independence;
- structural OOD conditions.

A transductive result does not establish inductive deployment.

## 6. Representation/self-supervised learning

Separate:

- pretraining data;
- downstream data;
- label access;
- frozen vs fine-tuned encoder;
- linear probe vs full adaptation;
- augmentation policy;
- pretraining compute;
- transfer tasks.

A representation comparison is unfair if one encoder sees more labels/data or receives larger tuning budget.

## 7. Generative models

Evaluation must match the modality and claim. Consider:

- held-out likelihood when valid;
- distributional distance;
- sample quality/diversity;
- mode coverage;
- memorization/privacy;
- downstream utility;
- human evaluation design when used;
- compute/sample cost;
- contamination.

Do not rely on a single learned metric without sensitivity checks.

## 8. Foundation models/LLMs

Audit:

- model version and access date;
- prompt/template;
- temperature/sampling;
- tool access;
- retrieval corpus;
- context length;
- data contamination risk;
- test-set exposure;
- evaluator model bias;
- human evaluation protocol;
- repeated sampling;
- cost/token usage.

For LLM-as-judge, use blinded/randomized ordering when possible and validate with human or alternative evaluation where the claim is important.

## 9. Reinforcement learning

Define:

- MDP/POMDP elements;
- observation/action spaces;
- reward;
- horizon;
- discount;
- environment stochasticity;
- training episodes/interactions;
- evaluation seeds;
- exploration budget;
- offline vs online setting;
- safety constraints;
- simulator assumptions.

Report learning curves and interaction/sample efficiency, not only best final return.

Avoid selecting the best seed. Evaluate across independent runs.

## 10. Offline RL

Audit:

- behavior policy/data coverage;
- distribution shift;
- OOD action risk;
- importance weighting/model bias;
- validation without online test access;
- conservative baselines;
- policy selection method.

Do not use online environment feedback during tuning if the setting is claimed to be offline.

## 11. Multi-agent RL

Define:

- centralized/decentralized information;
- parameter sharing;
- communication;
- number of agents;
- nonstationarity;
- coordination metric;
- individual vs team reward;
- evaluation under varying population/topology.

Separate gains from extra communication or privileged centralized information.

## 12. Optimization methods

For optimization algorithms report:

- objective;
- constraints;
- stopping criterion;
- initialization;
- oracle/gradient access;
- per-iteration cost;
- convergence metric;
- wall-clock/resource budget;
- sensitivity to hyperparameters;
- problem scale.

Do not compare iteration counts when per-iteration cost differs substantially without reporting total cost.

## 13. Hyperparameter optimization

Record search space and budget. Use the same validation discipline for proposed and baseline methods.

If Bayesian optimization/random search is used, record trial count and selection rule. Do not tune on test.

## 14. Architecture ablation

For deep architectures, isolate components while controlling:

- parameter count when feasible;
- training steps;
- optimizer;
- data augmentation;
- backbone;
- initialization;
- compute.

If parameter matching is impossible, include resource difference in interpretation.

## 15. Robustness

Specify the perturbation/shift mechanism. Distinguish:

- natural corruption;
- synthetic noise;
- adversarial perturbation;
- covariate shift;
- label shift;
- domain shift;
- missingness;
- sensor failure.

Do not use "robust" without defining the perturbation family and severity.

## 16. Uncertainty

Distinguish aleatoric and epistemic interpretations only when supported by the method. Evaluate:

- calibration;
- sharpness;
- interval coverage;
- selective prediction;
- OOD uncertainty if claimed.

## 17. Explainability/interpretability

Do not equate a saliency map with causal explanation. If explanation faithfulness is claimed, use intervention/perturbation or other appropriate faithfulness tests.

## 18. Fairness/bias claims

Define protected/subgroup variables and metric. Avoid broad fairness conclusions from one parity metric. Consider performance-utility trade-offs and data quality.

## 19. Systems/deployment claims

Separate:

- model inference latency;
- preprocessing;
- communication;
- queueing;
- accelerator setup;
- end-to-end service latency.

Simulator or isolated kernel timing does not establish deployment readiness.

## 20. Required failure analysis

Inspect at least:

- worst-performing classes/subgroups;
- unstable seeds;
- data regimes where the method loses;
- sensitivity to hyperparameters;
- compute/resource scaling;
- representative errors;
- calibration failures when relevant.
