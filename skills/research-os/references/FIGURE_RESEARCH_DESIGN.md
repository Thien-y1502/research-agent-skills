# Figure-first scientific evidence design (research stage)

## Contents

- 0. Operation modes and immutable boundaries
- 1. Figure storyboard by inferential role
- 2. Evidence-to-chart decision matrix
- 3. Design the smallest decisive figure suite
- 4. Figure-specific planning contract
- 5. Domain-sensitive figure checks
- 6. Evidence/provenance handoff
- 7. Acceptance gates

Load for choosing experimental displays, drafting a study's figure plan, refining research questions, designing measurable testable properties, or deciding whether a figure belongs in the main paper. Read this **before** a visualization request is delegated to `paper-writing-os` or `scientific-figure-studio` (if installed). A scientific figure is an evidence instrument, not a decoration.

## 0. Operation modes and immutable boundaries

- **PRE-EXPERIMENT:** design a figure storyboard, metrics, units, and intended estimands; every example or anticipated outcome is `HYPOTHESIZED`. Never draw a predicted trend as if observed.
- **RESULTS AVAILABLE:** inspect real logs/tables/code; populate panels only from accessible measurements, with verification scope attached. Missing data must not be hallucinated.
- **EXPERIMENT FROZEN:** preserve the existing data, results, comparisons, protocols, and declared limits. Reformatting/replotting *existing* data is a writing/display operation; a newly computed measure, new statistical analysis, or reanalysis that changes interpretation requires the author's agreement if their freeze disallows it. Never auto-add seeds/baselines/ablations.
- **REVIEW-ONLY:** diagnose information gaps and misleading visual encodings without altering figures or experiments.

## 1. Figure storyboard by inferential role

For each RQ/claim, complete:

`Claim_ID | precise falsifiable question | inferential target | independent unit | source type | intended figure/panel | observable result | strongest alternative explanation | interpretation allowed | missing evidence | status`.

Ask in this order:
1. What is the exact claim: association, superiority, robustness, efficiency, mechanism isolation, calibration, causality, interpretability, theorem illustration, or architecture description?
2. What data level exists: raw predictions, per-example rows, paired differences, per-run scores, summaries, training logs, images, simulator output, proofs, or only prose?
3. Is an uncertainty estimate valid at the independent unit? Are methods truly paired? Are comparisons matched for data and budget?
4. What can the proposed panel actually refute? Define a null/negative appearance and a competing explanation.
5. Which figure must be in main text to let a skeptical reviewer evaluate the central claim in minutes? Which subordinate evidence belongs in supplement or tables?

## 2. Evidence-to-chart decision matrix

| Question / inferential target | Minimum evidence | Appropriate visual | Cannot infer from this alone |
|---|---|---|---|
| Performance difference | Same protocol + metric; per-unit/per-run scores if uncertainty claimed | Paired deltas or point estimates with appropriately defined intervals | Causality, universal superiority |
| Comparison across many methods | Common benchmark and budgets, definitions | Dot interval plot; compact numeric table for exact ranks | Significance from rank alone |
| Component importance | Ablation variants actually run, matched budgets | Connected paired differences, dot estimates, interactions | Isolated causal mechanism if other factors change |
| Convergence | Logged metric vs equal compute/time/step, same x definition | Raw learning curves, multiple runs visible if supplied | Convergence guarantee or stable superiority from one run |
| Robustness | Predefined perturbation/shift and measured regime | Metric-vs-shift line, small multiples with uncertainty | Robustness outside sampled shifts |
| Calibration | Probabilities + outcomes at example level | Reliability diagram + bin counts + scalar metric | Good calibration from accuracy alone |
| Heterogeneity | Per-group observations, denominators, meaningful groups | Forest/dot-interval by group, faceted distributions | Population fairness without sampling design |
| Failure modes | Error-case inventory, selection policy | Error taxonomy and representative cases | Population frequencies from cherry-picked examples |
| Compute-performance | Measurement for all systems under comparable hardware | Scatter with compute/cost axes; Pareto only after direction specified | Efficiency advantage from FLOPs alone if wall time differs |
| Classification structure | Held-out predictions and labels | Confusion matrix with counts/normalization declared | Accuracy with no prevalence context |
| Dataset composition | Audited counts, split provenance | Stacked distribution with denominators, dataset flow | Data independence from aggregate class counts |
| Architecture or algorithm | Code/config/spec inspected | Typed diagram with evidence-backed edges | Experimental improvement, proof |
| Formal property | Formal definitions/proofs or exact numerical examples | Concept/function/circuit schematic; carefully labeled simulation | Proof from an illustrative plot |

Use a table instead of a figure when there are too few values, exact numerics dominate, or an additional plot does not support a distinct inference.

## 3. Design the smallest decisive figure suite

1. **Fig. 1, problem and technical object:** one compact input-to-output architecture, operator, or conceptual schematic with exact source status.
2. **Fig. 2, principal evidence:** strongest fair comparator at the preregistered metric, with independent units and honest uncertainty if available.
3. **Fig. 3, mechanism:** selected ablation/controlled experiment testing the core obstruction rather than arbitrary modules.
4. **Fig. 4, boundaries:** actual robustness, failure, generalization, or cost evidence consistent with claim scope.

This is an *illustrative role map*, not a four-figure requirement. For a theorem paper, replace empirical panels by theorems/counterexamples or precise computational illustrations. For limited experiments, one defensible multi-panel figure plus a table can be better than fabricated completeness.

## 4. Figure-specific planning contract

Before running any experiments record:
- `RQ_ID`, `claim_id`, figure/panel proposal and whether essential or optional.
- Data capture needed **and already authorized**: metric logs, run IDs, sample groups, time/step/compute, hardware, split IDs, prediction IDs, input provenance and exact aggregation rule.
- Axis/scale, expected independent unit, number of planned independent trials, uncertainty procedure, exclusion/missing-data policy, multiplicity policy, negative-result rule.
- Statistical estimand separate from stylistic decisions; if a metric is bounded or skewed, select a compatible interval.
- Which comparison is critical, what would falsify the mechanism, and what deviations from the plan will require disclosure.
- Storage and figure generation requirements, including semantic CSV/Parquet, raw artifacts and source-code version.

Do not add hypothetical fields to already completed source logs. A figure plan is not permission to run an experiment.

## 5. Domain-sensitive figure checks

### AI/ML and NLP
- Identify unit: dataset item, conversation, speaker, patient, session, independently trained model, or random seed. Do not plot utterance-level bootstrap intervals as independent when speakers cluster.
- State micro/macro/weighted average, threshold and excluded classes. For emotion/shift tasks, inspect class supports and conversation grouping.
- Training curves: show actual logged x units and run coverage; no inventing missing epochs; no post-hoc smoothing without explicit annotation.
- Model diagram: distinguish training losses and gradients from inference outputs; add only components visible in code/config.
- Qualitative output: describe selection policy; separate illustrative evidence from population-level rates.

### Quantum / QML
- Distinguish simulator vs quantum hardware; noiseless/noisy assumptions; shot count, circuits, depth, qubits, encoding and measurement, and classical overhead.
- Shot error, seed variation, optimizer noise, device drift, and dataset sampling are **different uncertainty sources**. Do not pool them under one unexplained error bar.
- Show depth/shot-cost/accuracy or noise sensitivity if efficiency/robustness is central and data exist; do not call an empirical performance gain 'quantum advantage' without the requisite comparator and regime.
- Quantum circuit schematic must trace measured observables, classical feed-forward and differentiability assumptions where actually implemented.

### Vision and security
- Vision detections/segmentations: preserve original images, thresholds, coordinate calibration and annotation origin; selected examples are not a precision-recall estimate. Label noncomparable image sizes and scale bars.
- Cybersecurity: report dataset/traffic/host/time units, base rates, false-positive burden and operational threshold. ROC alone can mask severe class imbalance; PR views need positive-class prevalence disclosed.
- Optimization: use equal-function-evaluation or wall-time budgets, algorithm restarts, feasibility constraints and censored timeouts. Monotone-looking best-so-far traces are not convergence proofs.

## 6. Evidence/provenance handoff

Produce a `figure-manifest/v1` from `assets/figure-manifest-template.json`, using `scripts/validate_figure_manifest.py` for **structural** checks when execution is available. Link its figure IDs to `research-handoff/v1` claim/evidence IDs; the original handoff schema remains unchanged. Use `assets/figure-storyboard-template.md` for human review.

For each panel explicitly tag:
- **Source**: file/hash, sheet/range, run ID, script or exact code block, audited table, or official publication.
- **Computation**: filters, grouping, normalization, smoothing, ranking, interpolation, and confidence interval method. If none, say none.
- **Scope**: what was inspected vs author-reported; uncertainty and exclusions; inferred vs measured variables.
- **Reproducibility**: exact script and environment if executed; `NOT_TESTED` if not executed.
- **Allowed claim**: one sentence that remains true with the acknowledged uncertainty, plus at least one prohibited overclaim.

## 7. Acceptance gates

- F0 question and primary claim fixed.
- F1 independent unit and estimator identified.
- F2 panel draws from actual evidence or is conspicuously conceptual.
- F3 plots do not upgrade uncertainty or significance beyond available source.
- F4 no omitted negative condition materially changes interpretation.
- F5 methods match implemented operators and data flow.
- F6 figure-specific data, transformations, captions, and manuscript wording can be linked.

Each gate is `PASS`, `PARTIAL`, `BLOCKED`, or `NOT_TESTED` with exact reason. A failed gate cannot be offset by visual polish.
