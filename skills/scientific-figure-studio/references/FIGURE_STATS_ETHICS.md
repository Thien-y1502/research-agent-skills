# Statistical integrity, provenance, and ethical visual transformation

Scientific plots can mislead without changing a single data value. Use this reference before rendering error bars, inferential labels, heatmaps, image crops or qualitative comparisons.

## 1. Decide which population the claim concerns

Record three units explicitly: **assignment/randomization**, **measurement**, and **inference**. E.g. 15,000 utterances from 200 conversations do not automatically yield 15,000 independent speaker-level replications. Repeated random seeds measure optimizer/train variation, not variability in future subjects. A bootstrap over examples is not interchangeable with a bootstrap over patients/speakers/organizations.

- If clustered: use valid cluster-aware estimator or present descriptive summaries only. If no raw cluster IDs, mark cluster-aware uncertainty `NOT_TESTED`.
- If paired: calculate method-differences per verified pair, not a difference in means with arbitrary pairing.
- If hierarchical: data/source nested in subjects/tasks/runs may need hierarchical uncertainty; show which level the CI covers.
- For multiple datasets: report whether 'n' counts datasets, independently trained runs, benchmark instances or repeated evaluation on same model.

## 2. Error bars and intervals: legend contract

Always state **quantity**, **level**, **estimator**, **unit**, **n**, **procedure**, and **whether intervals are across seeds, cases, bootstrap samples, or a hierarchy**. Distinguish:
- **SD:** spread of observed values; not a confidence interval of a mean.
- **SEM:** estimated precision of mean under assumptions; not the raw dispersion. Avoid if unit misclassified.
- **CI:** a coverage procedure over a defined inferential target; name confidence level (e.g., 95%) and method (bootstrap percentile, normal, paired, etc.) only when actually applied.
- **Quantile/IQR:** descriptive distribution of observed values; not automatically an inferential uncertainty interval.
- **Bayesian credible interval:** posterior probability statement conditional on model/prior; not a frequentist CI.
- **Range/min-max:** extremes actually observed, not model uncertainty.
- **Shot/noise CI:** condition on simulator/hardware measurement setting, readout and shot protocol; not uncertainty of generalization.

Never compute a p-value or CI from mean-only summary. If n=1 run, plot a single score without an error bar. If raw data exist and the author authorizes read-only reanalysis, document formulas/procedure exactly.

## 3. Hypothesis tests and multiple comparisons

- Require test name, pre/post hoc choice, comparison pair, statistical unit, sidedness, statistic or p-value source, correction family and effect size when available.
- Do not replace inferential analysis by arbitrary stars; report p-values precisely only if available; asterisks require explicit definition.
- Overlapping or non-overlapping marginal 95% CIs do not universally determine a paired hypothesis test.
- If many models/tasks/hyperparameters were tested, distinguish confirmatory from exploratory conclusions and account for selection/multiplicity as appropriate.
- If analysis is frozen, an uncomputed test stays `NOT_TESTED`. Caption can use accurate descriptive language.
- Equivalence/non-inferiority claims require correct margins and tests; non-significance is not evidence of equivalence.

## 4. Effect size and significance are not one concept

Prefer `absolute difference + uncertainty` with relevant metric baseline. A 0.3-point improvement on a 0-100 scale may be practically meaningful or trivial depending on problem context; do not visually enlarge it by axes or rhetoric. Relative percentage changes require a nonzero sensible denominator and explicit definition. Distinguish accuracy in percentage points vs percentage relative change.

## 5. Invalid transformations and honest visual encodings

| Transformation/choice | Permissible when | Disclose / avoid |
|---|---|---|
| Axis limits | Chosen to illuminate meaningful variation | For bars with absolute magnitude, normally zero; for cropped axes, disclose clearly |
| Log scaling | Positive domain or documented signed transform | Label base and zeros/nonpositive treatment |
| Smoothing | Method/window declared and raw data retained | Never silently hide volatility, divergence or dropped runs |
| Interpolation | Actual method and assumptions documented | Do not invent intermediate observations or extrapolate results as measured |
| Normalizing heatmaps | Denominator and reference group known | Keep scale and denominator explicit; missing != zero |
| Outlier exclusion | Prespecified, justified and recorded | Never silently remove poor runs or rare classes |
| Subsampling qualitative examples | Reproducible, documented selection | Never imply selected cases are representative without design |
| Jitter | Display-only, deterministic or recorded | Do not imply extra counts or change numeric values |
| Cropping/contrast/color | Consistent, lawful and nonmisleading | Keep originals; never erase or fabricate evidence |
| Dual axes | Strong scientific reason and disclosed scales | Avoid creating visual correlation through rescaling |

## 6. Raw scientific image integrity

Keep raw input files unchanged; retain transformations in a sidecar recipe (crop box, resample algorithm, intensity range, threshold, normalization, color map and software version). For microscopy/blots/medical images, apply publisher- and discipline-specific image integrity rules; avoid selective enhancement, deletion, compositing of unrelated regions, or undisclosed splicing. For computer vision result galleries, preserve ground truth, original dimensions, processing threshold, algorithm and selection policy. Distinguish ground truth, prediction, model explanation and synthetic illustration with clear visual labels.

If using generative imaging, never depict a model output, measured specimen or observed sample as an authentic experimental observation. Do not fabricate representative failure or success cases. Copyright/license rules apply to reused third-party figures and photos.

## 7. Reproducible figure lineage

Minimum record per panel:
`raw source path/URL + hash when possible -> filters/exclusions -> normalization/aggregation -> estimator -> visual encoding -> generated artifact -> caption -> claim_id`.

Use `assets/figure-manifest-template.json` and optional validator; record only checked fields. If a manuscript is frozen and a plot cannot be rederived from supplied records, state the limitation and retain the reported value as author-reported, not independently validated.

## 8. Immediate stop conditions

Stop promoting the affected claim when: figure scores differ from source table beyond rounding; unsupported bars or significance annotations appear; a schematic adds nonexistent model operations; plotted example is synthetic but presented as observational; x/y units silently differ; selective deletion hides counterevidence; a displayed figure is swapped with another experiment or dataset. Other unrelated drafting can proceed with status notes.

## 9. Official primary-source anchors (check target venue and submission stage)

- Nature primary-research figure guide: https://research-figure-guide.nature.com/
- Nature formatting and legends (journal-specific): https://www.nature.com/nature/for-authors/formatting-guide
- PLOS Biology figure integrity guidance: https://journals.plos.org/plosbiology/s/figures
- IEEE graphics size/resolution guide: https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-graphics-for-your-article/resolution-and-size/
- NeurIPS checklist for uncertainty/reproducibility: https://neurips.cc/public/guides/PaperChecklist

These are *examples of authoritative venue-specific guidance*, not interchangeable requirements or permanent publication policies. Verify the actual current target journal/article type/year before claiming compliance.
