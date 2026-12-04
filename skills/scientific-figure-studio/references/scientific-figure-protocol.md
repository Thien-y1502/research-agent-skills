# Scientific Figure Protocol — evidence-first, publication-grade

## 1. Scientific integrity gate

Before drawing, identify the **scientific purpose**, intended venue, manuscript section, research question, and exact evidence supporting each visible element. Build a brief `Figure -> Research Question -> Evidence -> Source/Computation -> Caption` ledger. A figure with missing essential evidence is not publication-ready; mark unspecified information, request the underlying files when necessary, and never guess measurements or mathematical content.

Determine the figure class: (A) conceptual architecture/schematic; (B) empirical plot; (C) mathematical or quantum circuit/theoretical construction; (D) protocol/algorithm/experimental workflow; (E) hybrid with evidence-based panel(s). Keep conceptual decoration separate from measured values. No visually plausible pseudo-data or faux experimental plots.

Check exact research semantics against source manuscript, notebook, CSV/log, equations, reference protocols, and experimental conditions when available. Do not add unobserved causal mechanisms, unsupported annotations, invented runtime/resource costs, or unseen baselines. Maintain terminology, index notation, probabilities, qubit and register order, control lines, directionality, time units, tensor shapes, phase conventions, and mathematically defined relations. Clearly distinguish theory, verified results and hypotheses.

## 2. Visual grammar and typography

Use the chart type matching the inference: trends -> line with raw observations/uncertainty when justified; distributions -> violin/box/ECDF with sample sizes; paired differences -> paired points or dumbbells; ablations -> carefully ordered comparison; calibration -> calibration plots with reference; tradeoffs -> Pareto scatter and uncertainty; circuit -> formally labeled wires/gates; system -> layered directed graph with trust/control boundary labels.

Default to restrained light background, high contrast, non-decorative shapes and sufficient whitespace. Use accessible color palettes plus marker/stroke/line-pattern redundancy; verify grayscale distinguishability. Avoid ornamental 3D, gradients, heavy shadows, excessive boxes, and meaningless icons. Use consistent font family and mathematical font rendering suitable for the manuscript. Use real glyphs for Greek letters, subscripts, bra-ket notation; for dense math, consider LaTeX/TikZ/PGFPlots/Circuitikz/quantikz with verified build. Do not turn readable text into raster art if editable text is feasible.

Preserve every required scientific entity even when exceeding an editorial node budget. Prefer coherent multipanel composition if warranted. Each panel must answer a specific related question; use labels (a), (b), etc. and consistent scales when comparisons imply comparability. Avoid deceptive truncated axes, dual axes without compelling justification, nonuniform binning without disclosure, and unmarked log axes. Show units and sample sizes and explain any normalization/aggregation.

## 3. Reproducible figure production

Preferred deliverable for each publication figure:
- `figure_name.pdf`: vector PDF suitable for LaTeX insertion.
- `figure_name.svg`: editable vector SVG with correctly embedded or safely substituted fonts.
- `figure_name.png`: >=300 dpi preview; for fine line art use >=600 dpi when demanded by the venue.
- `figure_name.py` or `.tex`: executable regeneration source with documented dependencies.
- `figure_name_source.csv` (for empirical charts) or referenced original input paths plus processed plotting table.
- `figure_name_provenance.md`: source files/hashes, metrics, filtering, aggregation, seeds, sample sizes, uncertainty estimation and plot transformations, plus changes from original source.
- `figure_name_caption.md`: English scientific caption identifying entities, experiment settings, n, statistic/error encoding and interpretation without overstating results.

For purely conceptual diagrams, source data CSV is not applicable; provide a semantic/source ledger instead. For originally interactive deliverables, HTML is optional; it does not replace the archival PDF/SVG when journal submission requires them. Verify the target journal's current figure specifications before choosing size, formats, font embedding and resolution. Where no venue is provided, prepare one-column and two-column tested variants or document dimensions clearly; do not misstate a journal-specific standard as universal.

## 4. Mandatory QA gates

**QA-0 — source/evidence:** inspect original data and manuscript where supplied; confirm definitions, units, baselines, n, confidence intervals and transformations; reject invented data. Cite or record source provenance.

**QA-1 — structural/semantic:** check all nodes/edges, equations/circuit gate semantics, labels, legend correspondence, truthful axes, panel ordering and source-to-render consistency. Validate inputs automatically where feasible; scripts should fail on NaN/Inf where unsupported, mismatched lengths, negative error widths, missing fields or inconsistent units.

**QA-2 — rendering:** generate actual PDF/SVG/PNG; inspect all panels at full scale and real intended print width. Check clipping, tiny text, line weights, overlap, tick density, subscript/symbol rendering, legend placement, colors and grayscale usability. A script check alone never suffices for visual PASS.

**QA-3 — reproducibility:** run figure regeneration script on an available environment; compare plotted data with source and rerun outputs when practical. Record dependency versions and hashes. If a tool or dependency is unavailable, report UNVERIFIED or NOT_TESTED and provide reproducible commands.

**QA-4 — manuscript consistency:** synchronize figure IDs, captions, numerical statements, RQ/experiment mapping, symbols and cross-references. Ensure no figure contradicts a table or result section.

Do not call any gate PASS unless evidence exists. Report PASS / FAIL / UNVERIFIED / NOT_TESTED with concise reasons and remediation.

## 5. Default output behavior

For scientific requests, produce files, not just a persuasive illustration. Prefer matplotlib/vector backends, LaTeX TikZ/PGFPlots/quantikz, native `.drawio`/`.svg` or validated equivalent according to scientific requirements and runtime availability. Constrain generative-image tooling to clearly labeled conceptual art, not to depict measured data, accurate circuits, quantitative results, or editable/vector requirements. Never fabricate citation content or data to make artwork appear complete.

Do not import unrelated repository trees into a distributable figure bundle. For general non-scientific editorial diagrams, install upstream `cathrynlavery/diagram-design` (MIT); scientific integrity rules always supersede editorial defaults.
