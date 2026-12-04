# Usage Examples

## Example 1 - Write a new top-conference paper from evidence

Input: venue template/guidelines, code/scripts, stored result package, figures, references, project instructions.

Expected workflow: source audit -> venue compliance -> closest-work/novelty audit -> formalization/access/estimand -> claim-evidence ledger -> theory/code audit -> RQ-experiment/statistics audit -> manuscript map -> draft -> red-team -> LaTeX/PDF release.

## Example 2 - Audit an existing manuscript before submission

Input: `.tex` package/PDF plus experiment outputs and target venue.

Expected output: blocking scientific concerns ordered by severity, claim-evidence mismatches, missing closest work, theorem-code inconsistencies, leakage/statistics/baseline issues, writing/figure/table/venue issues, and a release state. Do not return a numerical score as the final verdict.

## Example 3 - Respond to external reviews

Input: manuscript, reviews, available evidence, rebuttal constraints.

Expected workflow: concern ledger -> classify each issue -> provide evidence/change -> revise manuscript -> downgrade unsupported claims -> rerun audits -> draft concise evidence-first rebuttal.

## Example 4 - QML paper

Additionally audit access model, data/state preparation, qubits, depth/two-qubit gates, parameters, shots, measurement settings, noise/mitigation/QEC, hardware vs simulator, classical/dequantized challengers, finite-shot estimator cost, and the exact meaning of any advantage claim.
