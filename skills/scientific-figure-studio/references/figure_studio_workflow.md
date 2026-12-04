# Scientific Figure Studio Workflow

## Contents
- Mode router
- Figure type router
- Scientific source gate
- Figure pipeline
- Reviewer and delivery gate

## Mode router
For journal, research, quantum, theorem, experimental, or paper figures, apply `references/scientific-figure-protocol.md` as governing authority. These workflow guides refine but never weaken its evidence-first, source-to-figure, vector output, and visual QA requirements. For general non-scientific editorial diagrams (non-research posts, slide graphics, or editorial flowcharts), install upstream `cathrynlavery/diagram-design` (MIT) separately; editorial branding, strict node budgets, and HTML-only defaults do not govern scientific publication figures.

## Figure type router
- **Editable schematic / vector master**: `references/editable-scientific-figures.md`, `assets/template-scientific-editable.drawio`, and `scripts/audit_editable_master.py`.
- **Empirical plot**: `references/FIGURE_PLOT_ATLAS.md`, `references/FIGURE_STATS_ETHICS.md`, and `references/FIGURE_IMPLEMENTATION.md`.
- **Algorithm / method / system**: `references/FIGURE_SCHEMATICS.md` and `references/code_fidelity.md`.
- **Quantum / theoretical**: `references/FIGURE_SCHEMATICS.md`, `references/quantum_diagram_checks.md`, and actual equation or circuit source.
- **Multi-panel / visual story**: `references/FIGURE_STORYBOARD.md`, `references/FIGURE_VISUAL_SYSTEM.md`, and `references/FIGURE_MANIFEST.md`.
- **Venue / figure audit and caption**: `references/FIGURE_CAPTIONS_EXPORT.md` and `references/FIGURE_REVIEW_RUBRIC.md`.
- **Domain patterns**: `references/FIGURE_DOMAIN_PATTERNS.md` and `references/FIGURE_CASE_STUDIES.md`.

Load only the selected type's references. Do not draw when a table or concise paragraph would better preserve scientific meaning.

## Scientific source gate
Classify each figure as conceptual, empirical, theory/quantum, protocol/workflow, qualitative, literature, or hybrid. For each panel identify RQ, claim, source path/hash or verified code, field definitions, statistical unit, transformation, and allowed/disallowed interpretation. If only a narrative description exists, design a labeled conceptual diagram, not a measured experimental plot. Never infer invisible code branches or fabricate sample size, confidence intervals, gate sequences, axis units, or uncertainty.

## Figure pipeline
Stage 1: source intake -> Stage 2: Figure--RQ--Evidence panel storyboard -> Stage 3: scientific type selection -> Stage 4: implement as `.drawio` editable master / matplotlib / PGFPlots / TikZ / quantikz / native `.svg` -> Stage 5: render PDF/SVG/PNG where appropriate and include regeneration source -> Stage 6: inspect real one/two-column print-size output and scientific correctness -> Stage 7: record hashes, caption, `figure-manifest/v1`, QC, and deliver. Use `scripts/make_scientific_figure.py` only for supported real-CSV inputs, with no synthesized data; use `scripts/inspect_figure_files.py` as a narrow technical metadata check; use `scripts/audit_editable_master.py` to check native editability on `.drawio`/`.svg` masters.

## Reviewer and delivery gate
Separate `EVIDENCE_PASS`, `STATISTICS_PASS`, `METHOD_PASS`, `VISUAL_PASS`, and `VENUE_PASS` with explicit `NOT_TESTED` when checks were unrun. A structural script only validates file shape or links. Preserve source CSV for plots or exact equations/code for theory. The final package should normally contain the authoritative editable master or regeneration source, vector PDF/SVG, inspected PNG preview, caption, provenance, and QA report; do not force irrelevant empirical CSV onto conceptual figures. Use `references/shared_contract.md` and `scripts/audit_contract.py` when linked to a `research-handoff/v1` research handoff. Never let decorative colors or arbitrary node budgets delete essential scientific components.
