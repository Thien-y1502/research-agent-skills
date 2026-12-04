# Figure evidence audit for existing or frozen results

Load when charts, tables, scripts, logs, or manuscript results are supplied to assess whether a figure is valid, compelling, or ready for publication. Do not require additional experiments when frozen.

## A. Read-only audit sequence

1. Inventory received files: original source, graph-rendered artifact, code/config, raw data, aggregation script, caption, manuscript sentence, and file provenance. Mark genuinely unavailable items `NOT_TESTED` rather than assuming they are wrong.
2. Identify every plotted mark: which data column/transform/seed/unit generated it. Mark any curve, point, error bar, heatmap cell or annotation with no traceable origin.
3. Verify axis semantics: metrics, bounded range, linear/log scale, denominator, class and group definitions, sample count, ordinal/time ordering, missing values, pairing.
4. Verify statistics only to the degree source permits: reported CI/SD/SEM/quantiles, method and units. Single aggregate scores cannot support a seed-variance bar or p-value.
5. Cross-check table, source, text and caption. Disagreement is `BLOCKING` for the affected inferential claim until reconciled; do not silently overwrite numbers.
6. Check presentation fidelity and publication venue only after science/provenance issues are resolved.
7. Suggest the **least invasive** repair: relabel error bar; restore zero/scale context; show supplied paired points; add legend; weaken prose; move an extra panel; retain negative case. Do not substitute unseen data.

## B. Typical review traps

| Observed issue | Scientific risk | Correct bounded action |
|---|---|---|
| One run, '95% CI' added | Invented uncertainty | Remove CI or obtain valid existing source; label single run |
| Best seed plotted as method's typical score | Selection bias | Identify it as selected best run; avoid 'average' |
| SEM across test examples but claim across independent models | Unit mismatch | Name unit; narrow claim and omit unsuitable inference |
| Paired comparison plotted as two unrelated independent bars | Loses paired structure | Use paired differences if actual pairs exist |
| Two x axes with different scales made to look matched | Misleading comparison | Match or disclose scales in caption |
| Missing model variant replaced by zero | Invented failure point | Mark missing; never encode NA as measured zero |
| UMAP cluster plot described as proof of class separability | Method and subsampling artifact | Label illustration and disclose seed, projection and sampling |
| PR/ROC display without prevalence/threshold | Operational ambiguity | Disclose definitions and avoid deployment inference |
| Learning curve smoothed without original or window | Conceals volatility | Show raw or clearly disclose smoothing and retain source |
| Circuit diagram adds qubit or entangling gate absent from code | Method falsification | Remove unverified component and compare actual circuit |

## C. Rubric and severity

Score each axis 0-4 where 0 = wrong/missing, 1 = blocking weakness, 2 = partially supported, 3 = sound with small caveat, 4 = independently checked: (1) evidence linkage, (2) inferential target, (3) sampling/statistics, (4) axis/data fidelity, (5) negative/alternative explanation coverage, (6) figure-to-claim alignment. **Never sum scores to conceal a blocking integrity failure.**

Issue grades: `BLOCKING` (false central inference/data distortion), `MAJOR_NONBLOCKING` (material ambiguity), `MINOR` (clarity or styling), `NOT_TESTED` (unavailable check). State concrete figure/panel/location and remedy for every criticism.

## D. Deliverable

Return (1) audit table by panel; (2) verified source and transformation scope; (3) allowable and disallowed claims; (4) corrections that require no additional experiment; (5) an optional revised figure specification, **not** invented updated results; (6) manuscript handoff status.

For **frozen** studies, distinguish `DISPLAY_ONLY` changes, `READ_ONLY_RECALCULATION` that requires consent when inferential interpretation may change, and `NEW_EXPERIMENT` which is prohibited without authorization. Report what was actually done.
