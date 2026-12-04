# Scientific Figure Studio: routing and release contract

A figure is a visual scientific argument backed by data, code, theory or an explicit illustration. Never improve a weak argument by making an exaggerated graphic. Use this control sheet, then open **only** the detailed reference needed for the current task. Use clear, consistent academic English for publication-ready figure legends and captions.

## Task -> specialized playbook

| Request | Open first | Follow with |
|---|---|---|
| 'Which figures should my paper contain?' | `FIGURE_STORYBOARD.md` | `FIGURE_PLOT_ATLAS.md`, `FIGURE_DOMAIN_PATTERNS.md` |
| Plot actual results / improve experimental chart | `FIGURE_PLOT_ATLAS.md` | `FIGURE_STATS_ETHICS.md`, `FIGURE_IMPLEMENTATION.md` |
| Confusion, calibration, learning curves, ablation, robustness, cost | `FIGURE_DOMAIN_PATTERNS.md` | `FIGURE_PLOT_ATLAS.md`, `FIGURE_STATS_ETHICS.md` |
| Draw/check model architecture, quantum circuit, loss or mathematical object | `FIGURE_SCHEMATICS.md` | `FIGURE_VISUAL_SYSTEM.md` |
| Make academic journal figures readable and polished | `FIGURE_VISUAL_SYSTEM.md` | `FIGURE_CAPTIONS_EXPORT.md` |
| Caption or multi-panel layout | `FIGURE_CAPTIONS_EXPORT.md` | `FIGURE_STORYBOARD.md` |
| Figure wrong/misleading / referee audit / frozen result | `FIGURE_REVIEW_RUBRIC.md` | `FIGURE_STATS_ETHICS.md` |
| Generate editable plotting code, source, PNG, PDF, SVG | `FIGURE_IMPLEMENTATION.md` | `FIGURE_CAPTIONS_EXPORT.md` |
| Venue/style/official formats | `FIGURE_CAPTIONS_EXPORT.md` | `FIGURE_VISUAL_SYSTEM.md`, `VENUE.md` (if installed) |

## Mandatory stages (figure work only)

1. **Classify:** method schematic, mathematical conceptual drawing, experimental result, qualitative example, dataset plot, synthesis/review illustration, graphical abstract, or supplement; do not conflate them.
2. **State one dominant claim:** specify what the figure demonstrates, what it does **not** show, and if observed vs conceptual. Capture `claim_id` and intended manuscript sentence.
3. **Check source authority:** use inspected code/config for arrows, real source numbers for plots, documented image provenance for photographs. Missing source = `UNVERIFIED` / `NOT_TESTED`, not invented. Respect `experiment.frozen`.
4. **Write a panel storyboard:** `id | question | source | measurement/unit | encoding | uncertainty | supported claim | limitation | location`.
5. **Make the visual:** scientific correctness precedes graphic polish. A vector illustration does not establish that depicted component exists. Prefer reproducible SVG/PDF/plot source when suitable.
6. **QA three scales:** original source accuracy, panel-level statistics/semantics, reduced final page size. Also review grayscale/color deficiencies and official venue requirements.
7. **Integrate:** cross-check manuscript Results, equations, captions, table and `research-handoff/v1` claim/evidence IDs. Emit a provenance record (`figure-manifest/v1`) when an actual figure set is requested.

## Figure verification gates

- **F0 Source:** actual data or implementation checked? Inspected scope reported?
- **F1 Inference:** chart type and units match what the claim needs?
- **F2 Integrity:** missing entries, uncertainty, sampling, image processing, scale and annotations truthful?
- **F3 Method:** every block/arrow/operator actually present in provided source or explicitly conceptual?
- **F4 Composition:** each panel has a role; no unreadable micro-panels or redundant duplicated tables?
- **F5 Accessibility:** text/line weight/contrast/legend usable when downsized and printed?
- **F6 Export:** true editable vector where possible, clean raster where necessary, official venue instructions checked?
- **F7 Cross-document:** exact numbers and wording aligned with paper and evidence ledger?

Each gate: `PASS`, `PARTIAL`, `BLOCKED`, `NOT_TESTED`, with short evidence and minimal fix. `BLOCKED` scientific integrity is never resolved by a higher aesthetic score.

## Minimum figure-spec deliverable when files cannot be drawn

Provide: figure purpose and caption thesis; panel order; exact data columns or method components; axis/edge meanings; source/verification status; recommended design dimensions/size **subject to venue**; provisional caption; predicted reviewer question; accepted/rejected interpretations; source-code/asset recipe. State `NOT_TESTED` for rendering or compilation not performed.

## Strong constraints

- Never invent sample size, variance, error bar, p-value, model block, quantum gate, colorbar mapping, effect size or missing trajectory.
- Do not auto-run an additional experiment, seed, model or metric just to fill a figure. With frozen data, improve **presentation**, not evidence.
- Do not copy third-party figures without permission; derive new author-owned diagrams, state adaptations and license checks.
- Synthetic demonstration data are allowed for **testing code only**, conspicuously marked and never placed in paper-ready outputs as research findings.
- Do not apply Nature specs to all journals: official venue, article type, submission stage and date override generic defaults.

## Files and utilities in this Skill

- `assets/figure-storyboard-template.md`, `assets/figure-spec-template.md`, `assets/figure-caption-template.md`: writing contracts.
- `assets/figure-manifest-template.json`: empty cross-figure evidence manifest compatible with the research Skill.
- `assets/figure-plotting-dictionary.csv`: data dictionary to prevent axis/aggregation confusion.
- `scripts/validate_figure_manifest.py`: JSON schema/referential structural lint, not truth check.
- `scripts/make_scientific_figure.py`: optional data-driven plots from **provided CSV** with multiple formats, no invented values.
- `scripts/inspect_figure_files.py`: optional local file/format/DPI metadata inspection, not visual proof.
- `tests/FIGURE_SCENARIOS.md`: positive and red-team situations.

Use chat-only specification/figure audit when file execution tools are unavailable; do not require paid APIs or external CLI.
