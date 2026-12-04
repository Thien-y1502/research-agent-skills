# Statistical Validity, Power, Uncertainty, and Result Interpretation


## Contents

- Purpose
- 1. Start with the estimand
- 2. Independent statistical unit
- 3. Repeated measures and hierarchy
- 4. Seeds and repetitions
- 5. Primary and secondary outcomes
- 6. Confidence/uncertainty intervals
- 7. Hypothesis testing
- 8. Effect size
- 9. Multiple comparisons
- 10. Power and precision planning
- 11. Cross-validation
- 12. Thresholded metrics
- 13. Calibration and uncertainty
- 14. Robustness analysis
- 15. OOD/generalization
- 16. Missing/failed runs
- 17. Negative results
- 18. Statistical conclusion grammar
- 19. Experiment pass criteria

## Purpose

Use this reference to design and audit quantitative evidence. A larger mean is not sufficient evidence of improvement.

## 1. Start with the estimand

Define what quantity the experiment is trying to estimate:

- average performance over random initialization;
- expected performance over subjects/sites/environments;
- paired difference on the same cases;
- failure probability;
- calibration error;
- resource-performance trade-off;
- robustness slope;
- treatment effect;
- convergence rate.

The statistical unit and analysis must follow the estimand.

## 2. Independent statistical unit

Explicitly identify the independent unit:

- subject;
- site;
- environment;
- dataset;
- model training seed;
- episode batch;
- hardware calibration run;
- circuit instance;
- time block.

Repeated rows from one seed/model/subject are not independent merely because there are many rows.

## 3. Repeated measures and hierarchy

When observations are nested, preserve hierarchy. Consider:

- paired tests;
- cluster bootstrap;
- hierarchical/mixed models;
- per-unit aggregation followed by comparison.

Do not bootstrap individual rows if dependence exists at subject, model, seed, or environment level.

## 4. Seeds and repetitions

Choose repetitions based on variability and decision precision, not a fixed magic number.

Record:

- number planned;
- number completed;
- failed-run handling;
- randomization source;
- seed list;
- whether all methods use matched seeds when pairing is meaningful.

Never remove a seed because the proposed method performs poorly.

## 5. Primary and secondary outcomes

Predefine:

- primary metric(s);
- secondary metric(s);
- exploratory metrics;
- direction of improvement;
- threshold or minimal practically relevant effect where possible.

Do not promote an exploratory metric to primary after seeing favorable results without labeling the change.

## 6. Confidence/uncertainty intervals

State:

- interval type;
- confidence/credible level;
- resampling unit;
- number of resamples if bootstrap;
- paired or unpaired procedure;
- transformation if metric is bounded/skewed;
- aggregation hierarchy.

Do not plot an error band without defining what it represents.

## 7. Hypothesis testing

Use a test only when its assumptions and scientific question are appropriate.

Record:

- null/alternative;
- one- or two-sided choice;
- paired structure;
- distributional assumptions;
- test statistic;
- p-value if used;
- correction for multiplicity when needed;
- effect size and interval.

A small p-value does not imply practical importance.

## 8. Effect size

Report a meaningful effect size appropriate to the task, for example:

- absolute metric difference;
- relative risk/reduction;
- standardized mean difference;
- paired median difference;
- odds/risk ratio;
- resource-normalized gain;
- area under robustness curve;
- slope difference.

Avoid relative percentage claims when the denominator makes them misleading.

## 9. Multiple comparisons

Multiplicity arises from:

- many metrics;
- many datasets;
- many subgroups;
- many baselines;
- many hyperparameter-selected variants;
- many time points.

Predefine the main inferential family. Use correction or hierarchical interpretation where appropriate. Do not run dozens of tests and highlight only favorable ones.

## 10. Power and precision planning

Before expensive experiments, estimate whether the design can distinguish a scientifically meaningful effect.

Power planning can be simulation-based when closed forms are unsuitable. For ML seed comparisons, focus on the precision of paired differences and variability across independent runs rather than treating test-set rows as the sample size.

## 11. Cross-validation

If cross-validation is used:

- separate model selection from final performance estimation;
- use nested CV when tuning bias would otherwise contaminate the estimate;
- do not treat folds as fully independent replicates without justification;
- preserve groups/temporal order when required;
- report fold aggregation method.

## 12. Thresholded metrics

For F1, sensitivity, specificity, precision, or thresholded risk:

- define threshold selection data;
- do not choose threshold on final test;
- report prevalence and positive counts;
- include calibration or decision-curve evidence when operational decisions matter.

## 13. Calibration and uncertainty

When confidence/probability quality matters, consider:

- reliability diagrams;
- Brier score;
- expected calibration error with binning sensitivity;
- negative log-likelihood;
- coverage vs interval width;
- selective risk/abstention curves.

Accuracy does not establish calibration.

## 14. Robustness analysis

Do not summarize robustness with one arbitrary severity point. When possible analyze:

- full performance-vs-severity curve;
- area under robustness curve;
- breakpoint/failure threshold;
- variance across conditions;
- confidence bands;
- whether severity values were prespecified.

## 15. OOD/generalization

Distinguish:

- interpolation;
- IID test;
- temporal shift;
- covariate shift;
- label shift;
- domain/site transfer;
- structural OOD;
- adversarial perturbation.

Do not call any non-IID split "OOD" without defining the shift.

## 16. Missing/failed runs

Report:

- number attempted;
- number completed;
- failure causes;
- whether failure is method-specific;
- analysis policy.

Systematic training failures are scientific evidence, not merely engineering noise.

## 17. Negative results

Retain null or adverse outcomes when they test a preregistered/primary claim, reveal a boundary, or expose a cost. Do not hide them in an unavailable supplement.

## 18. Statistical conclusion grammar

Use wording matched to evidence:

- "The paired difference was ... with 95% CI ..."
- "The interval includes effects near zero, so superiority is not established."
- "The observed gain is small relative to run-to-run variability."
- "The effect persists across ..."

Avoid "significantly better" unless a valid statistical analysis supports the phrase and practical magnitude is discussed.

## 19. Experiment pass criteria

A statistical gate should consider:

- correct unit;
- complete runs;
- appropriate uncertainty;
- matched comparison;
- multiplicity;
- effect size;
- negative results;
- practical meaning;
- consistency with claim scope.

Do not define PASS as mean(proposed) > mean(baseline).
