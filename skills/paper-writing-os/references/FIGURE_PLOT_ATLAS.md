# Experimental plot atlas: what to plot, what to encode, what not to claim

This is a design reference for real supplied data. Each recipe requires explicit source, denominator/unit, axis definition, transformation and uncertainty semantics. Chart choice follows the inferential question, not convenience. See `FIGURE_STATS_ETHICS.md` for inference rules and `FIGURE_DOMAIN_PATTERNS.md` for task-specific details.

## A. Comparing methods

| Plot | Data needed | Encoding | Why/when | Failure mode |
|---|---|---|---|---|
| Point + interval (forest/dot) | estimate + valid lower/upper for each comparator | estimate marker, horizontal uncertainty | Many baselines, concise ranking with uncertainty | SEM/CI unexplained or obtained from wrong unit |
| Paired delta/dumbbell | truly paired method A/B observations (same task/case/run ID) | paired endpoints or differences; zero baseline | Within-unit gain, suppress shared nuisance | Pairing methods by arbitrary seed index when runs are not matched |
| Scatter paired A vs B | paired per-dataset or per-item measurements | x=A, y=B, identity diagonal | Outlier and heterogeneity evidence | Duplicate subjects, log/linear mixed scales |
| Table with bold best | actual aggregate scores, decimal precision | columns and clearly defined ranking | Small number of scores/exact reporting | Bold 'best' interpreted as statistical superiority |
| Compact heatmap | all available model x dataset metric cells | color scale with numeric annotation | Broad method-benchmark comparison | Missing values filled with zero; unfair normalization by row |
| Grouped dot (avoid crowded bars) | method x task estimates | facets + shared legend | Several tasks and methods | 18 colored overlapping bars or line across unordered categories |

## B. Mechanism and ablation

- **Component ablation:** show baseline/full-model and ablation variants at the same metric/protocol. Prefer dot estimates with intervals if replicated; with summaries only, labels and a numeric table are legitimate.
- **Factorial interactions:** if all combinations of two factors were actually tested, interaction plot or heatmap can show nonadditivity. If no factorial design exists, do not claim synergy.
- **Hyperparameter sensitivity:** measured value vs parameter (log x if appropriate and annotated), with confidence where available; avoid a 'smooth optimum' interpolated from sparse points.
- **Capacity control:** score vs actual parameter count/FLOPs; not proof that a new operator caused a win if parameters changed concurrently.
- **Mechanistic diagnostics:** activation norms, gradient flow, head attention or feature alignment only if these signals were recorded and valid for interpretation. Attention maps alone rarely prove causality.

## C. Training and convergence

| Plot | Correct x-axis | What it can show | What it does not prove |
|---|---|---|---|
| Training metric curve | step, epoch, tokens or function evaluations (named) | Observed optimization trajectory | Generalization or convergence theorem |
| Validation curve | logged evaluation step (not assumed continuous) | Candidate overfitting/early-stop pattern | Unbiased test performance if selected on test |
| Wall-time curve | measured elapsed seconds and comparable hardware | Practical learning speed for measured setup | Algorithmic complexity class |
| Learning curve vs data size | dataset size with fixed sampling protocol | Sample-efficiency trend over sampled sizes | Asymptotic guarantee from 3 points |
| Best-so-far objective | counted function evaluations, censored trials | Empirical incumbent quality | Convergence speed of full objective, if censored |

For multiple seeds/runs, show individual faint trajectories or an explicitly calculated aggregate/band using a documented unit. Do not silently interpolate inconsistent x positions, smooth away failure, truncate warm-up or omit failed runs. If only a single curve exists, label it single run.

## D. Distributions, uncertainty, and subgroup results

- **Strip/beeswarm with summary:** small independent n, expose all observed units. Jitter only for readability; never imply extra observations.
- **Box/violin:** enough independent values and declared quantiles/kernel; use caution with small n or clustered examples. Violin shape may be misleading with fewer independent units.
- **ECDF/CDF:** compare entire outcome distributions without arbitrary histogram bins; clarify whether each item is independent and sampled the same way.
- **Histogram/density:** appropriate for counts/densities; state binning, sample size, and normalization. Density values are not probability of an exact point.
- **Subgroup forest:** effect estimates across groups with group denominators and confidence where valid; distinguish exploratory from prespecified and multiplicity.
- **Distribution by errors:** never use the same validation/test samples as apparently independent replications for statistical inference about retraining.

## E. Classification and prediction behavior

- **Confusion matrix:** absolute counts for class imbalance context; if row/column normalized, say denominator and show support where possible. Never mix counts and percentage under one unmarked colorbar.
- **Precision-recall curve:** actual thresholds/probability outputs and positive prevalence; especially useful for rare positives. Include operating threshold when operational claim depends on it.
- **ROC:** positive class, AUROC and held-out evaluation; accompany with prevalence-sensitive view for heavily imbalanced deployment claims where relevant.
- **Reliability diagram:** predicted confidence and outcomes, binning scheme, counts/bins and sample size; calibration intervals only when valid; ECE is dependent on binning/choices.
- **Risk-coverage or accuracy-rejection:** confidence/risk ranking with explicit abstention threshold and coverage; do not imply selective prediction deployed if not evaluated.
- **Per-class dot chart:** macro vs micro averaging and all class supports; complements aggregate metric.

## F. Robustness, generalization and stress tests

- **Perturbation severity vs metric:** x = exact measured noise level/intensity/shift. Keep all actually tested levels, missingness visible and baseline coherent.
- **Cross-domain transfer matrix:** trained domain vs evaluated domain, disclose overlap and labels. Do not call it OOD if test distribution was used for tuning.
- **Shift small multiples:** facet by dataset/device/group and match scales when comparing directly.
- **Worst-group and average:** show both only when groups have the correct identity and sample counts; do not silently privilege a favorable group.
- **Adversarial / security operational curve:** false positive rate/precision/recall against threshold or attack setting; report base rate and threat model.

## G. Cost, resources and Pareto analysis

- **Performance vs latency/FLOPs/parameters/memory/energy/shots/circuit depth:** scatter per method with unambiguous metric units and measured vs theoretical resources separated.
- **Pareto front:** compute nondominance only after declaring objective directions and comparable hardware/regime; do not draw a frontier connecting arbitrary sorted dots.
- **Stacked time/energy component plot:** only if breakdown sums and measurement boundaries were captured; avoid comparing one model's setup time against another model's pure inference time.
- **Accuracy vs budget:** all methods at matched budgets and clearly document unavailable budgets rather than interpolating imaginary points.

## H. Dimensionality reduction and qualitative visualizations

- **UMAP/t-SNE/PCA:** label algorithm, fitted population, seed, hyperparameters, feature normalization, sample selection and any labels used for coloring. Projection preserves selected relationships, not necessarily actual cluster separability, and is not proof of learned mechanism.
- **Attention/attribution:** show source token/image alignment and actual attribution method; distinguish exploratory explanation from causal importance.
- **Error-case gallery:** provide sample ID or traceable source, selection policy, correct label, prediction and failure type; never claim frequency from a curated gallery.
- **Spatial/temporal heatmap:** state coordinate resolution, interpolation and normalization; preserve physical/pixel scale; do not make smooth structure from sparse unsupported measurements.

## I. Plot selection algorithm

1. **Only aggregate means?** Dot chart/table; no inferred error bars or p-values.
2. **Paired observations?** Delta/paired scatter; pairing must come from recorded identity, not visual alignment.
3. **Replicate distribution?** Dot+interval or transparent raw observations; use correct independent units.
4. **Ordered x/time/budget?** Raw line with observed points; no smoothing by default.
5. **Actual matrix?** Heatmap with annotated missing values and normalization.
6. **Multiple simultaneous objectives?** Performance-vs-cost scatter and state direction; claim Pareto only with verified rule.
7. **No data, just verified method?** Diagram; label as schematic rather than result.

## J. Axis and visual honesty checklist

- Every axis and colorbar has quantity + unit + direction/normalization.
- For bars encoding absolute magnitude, zero baseline is normally expected; for dot/line with restricted domain, cropped range must be disclosed/visually obvious so tiny gains are not exaggerated.
- Comparable panels have comparable scale when a reader is expected to compare magnitudes. Log axis labeled including base where needed.
- No 3D or optical effects that change apparent values; no missing-as-zero; no unlabeled interpolation; no stars without computed tests; no arbitrary 'SOTA' arrow absent a valid benchmark.
- Use exact digits consistent with source precision and remove false decimal places. Round in captions/text without changing actual plotted coordinates.
