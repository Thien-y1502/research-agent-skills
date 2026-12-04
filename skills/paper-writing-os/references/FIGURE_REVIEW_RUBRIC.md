# Reviewer-grade red-team audit of scientific figures

Load when evaluating whether a diagram, plot or figure set is publication-grade. Judge evidence and clarity separately. A beautiful figure can fail on scientific integrity; a simple figure may be scientifically sufficient.

## 1. Eight independent axes (0 to 4 each)

0 = incorrect, absent or unverifiable; 1 = severe weakness; 2 = partial; 3 = supported with minor issues; 4 = inspected and strong at the stated scope.

| Axis | High-score observable criteria | Frequent 0/1 failures |
|---|---|---|
| **S1 Claim fit** | One dominant inference, matches figure type and data | Mechanism/causality claimed from a leaderboard |
| **S2 Provenance** | Every mark maps to inspected source, traceable calculation | Invented bars, unsourced numbers, unverified 'best' results |
| **S3 Statistical validity** | n, unit, pairing, estimand, CI/test truthfully represented | Pseudo-replication, p-values from means, CI from one run |
| **S4 Representation** | Correct axes, scale, denominator, negatives and missingness | Selective axis crop, missing-as-zero, switched color mapping |
| **S5 Method fidelity** | Verified components/edges, train vs inference honest | Generic model blocks added to code-derived architecture |
| **S6 Explanation** | Labels/legends/caption independently intelligible | Ambiguous class name, unreadable or unexplained panel |
| **S7 Professional design** | Hierarchy, alignment, final-size readability, accessibility | Clipped axes, dense tiny text, color-only identity |
| **S8 Reproduction/venue** | Source/editable artifact and actual checked venue guide | Raster-only screenshot, 'Nature compliant' without guide |

**No total-score pass** when S2, S3, S4 or S5 has a blocking defect. Report per-axis findings rather than collapsing failures into average aesthetics.

## 2. Scientific integrity stop signs

- Claimed error bars or asterisks lack underlying computation.
- Data points, training losses, quantum gates or model heads are invented/filled in for visual symmetry.
- Evidence file is a single summary but narrative claims independent replication.
- Matched data are plotted in unpaired form while caption claims paired inference.
- Image contrast/compositing hides meaningful features or presents generated images as measured raw observations.
- Plot contradicts manuscript, raw data, verified protocol or stated frozen experiment.

When detected, identify exact panel/mark, source checked, how inference changes, and least invasive fix. Never assert manipulation or dishonesty when evidence is merely unavailable; status `NOT_TESTED` or `UNVERIFIED` is different from proven fabrication.

## 3. Visual engineering failure classes

- **Visual encoding:** 3D bars, false area/volume encoding, misleading baseline, arbitrary dual axes.
- **Structure:** panel order at odds with text, redundant panels, crossed edges, overlong model pipeline, tiny subplot grids.
- **Typography:** inconsistent font/Greek symbols, minuscule tick text, long rotated labels, broken Unicode/math rendering.
- **Accessibility:** insufficient contrast, indistinguishable grayscale, color-only category identity.
- **Output:** SVG containing screenshot, upscaled low-resolution raster, clipped PDF canvas, unexpected colorspace, overprint/transparent blending artifacts.
- **Context:** colorbar normalization different between compared heatmaps, no class support, no sample-selection policy.

## 4. Three-stage figure remediation

- **P0, Scientific correction:** fix data/claim mismatch, wrong axes/units, statistics or non-existent schematic components. Change manuscript inference or figure only within authorized evidence scope.
- **P1, Communicative redesign:** change chart type, panel grouping, label/legend, visibility of comparisons and negative findings without changing values.
- **P2, Production finish:** fonts, vector exports, final-size layout, color-vision/grayscale tests, captions, venue-specific compliance.

Do not prioritize P2 over a remaining P0.

## 5. Reviewer simulation with concrete locations

For each figure provide:
`Figure.panel and issue | inspected source | claim at stake | severity | minimal fix | new experiment required? | post-fix status`.

Example **diagnostic only**: 'Fig. 2b: the legend says 95% CI; the supplied source contains a single metric per method and no uncertainty calculation. The CI cannot be validated (`BLOCKING` for an inferential statement). Retain the point scores with no bar, or supply an already existing valid CI source. No new experiment is demanded.'

## 6. Output of the Figure Studio review

1. Decision: `READY_FOR_LAYOUT`, `REQUIRES_SOURCE_RECONCILIATION`, `READY_FOR_VENUE_QA`, or `NOT_TESTED`, grounded by what was inspected.
2. Panel audit table and 8-axis scores without hiding blocking issues.
3. Exact remediation specification: panels to keep/delete/split, chart choices, annotations and caption edits, source file paths.
4. Data/provenance and experiment-freeze declaration; avoid adding tests as obligatory remedies.
5. A final QA list distinguishing machine checks, render checks, and untested scientific checks.
