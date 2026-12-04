# Making figures reproducibly with available tools (optional automation)

Use when concrete figure files, editable plotting source, or a complete reproducible academic figure bundle are requested. Chat-only analysis and specifications work without any local code. Tool availability determines what can actually be produced.

## 1. Data intake and read-only rules

1. Identify true input artifact and exact columns. Do not auto-select a 'best' run or infer a missing value from a figure screenshot.
2. Create a data dictionary `column | type | measurement unit | independent-unit role | missing sentinel | transformations | source file`.
3. Verify distinct independent/pair IDs before paired operations. No implicit CI/SD if data have only one observed summary.
4. Choose a plot by `FIGURE_PLOT_ATLAS.md`, not a visual design trend.
5. Specify physical target, palette roles, legibility and venue requirements *before* rendering.
6. Write a figure manifest linking source to panel, then inspect saved outputs. Disclose all calculations.

## 2. Available tools, without requiring paid services

| Task | Good source/output | Caveat |
|---|---|---|
| Experimental plots from CSV | Matplotlib Python source -> SVG/PDF/PNG | Script must use genuine data; source may be uncompiled when tools missing |
| Exact network/dataflow architecture | Graphviz DOT / TikZ / authored SVG | Each edge and block must be confirmed against code/spec |
| Mathematical geometric illustration | Matplotlib/PGFPlots/TikZ with symbolic assumptions | Render does not constitute mathematical proof |
| Quantum circuit | Author's circuit SDK drawing, TikZ/Quantikz, SVG | Reconstruct from actual circuit code, never random gate sequence |
| Vector editing | Inkscape/SVG or LaTeX source, selected venue export | SVG embedded PNG is not editable geometry |
| Scientific image panels | Native resolution source + nonmisleading crop/layout recipe | Keep raw originals, record adjustments and authorship |
| Audit existing plots in PDF | Render final PDF pages and inspect; static file metadata script | Static metadata cannot validate data integrity |

## 3. Bundled plotting starter (real CSV only)

Run `python3 scripts/make_scientific_figure.py --help` for full CLI. It supports:
- `interval`: dot/interval comparison from supplied estimate, lower, upper (no CI fabrication).
- `paired`: observed paired deltas using source `pair_id`, `method`, `value` and two chosen methods; draws raw differences and zero line, not an automatic p-value.
- `curve`: ordered points with actual x coordinate; optionally display each observed run, **no smoothing by default**.
- `matrix`: observed long-form matrix with explicit missing cells and normalization handled upstream.
- `scatter`: paired resource/metric values per row (no automatic Pareto claim).

Example (columns are placeholders for a **real supplied file**, not results):

```bash
python3 scripts/make_scientific_figure.py interval --csv results.csv --label-col method --value-col macro_f1 --low-col ci_low --high-col ci_high --xlabel 'Macro-F1' --outdir figures/F2
```

```bash
python3 scripts/make_scientific_figure.py paired --csv paired.csv --pair-col pair_id --method-col method --value-col score --methods Baseline Proposed --ylabel 'Proposed minus baseline (points)' --outdir figures/F3
```

```
Outputs: figure.svg, figure.pdf, figure.png, figure-build.json (source hash/columns/command); no synthetic values or inferred confidence intervals.
```

If only a summary table is supplied and per-run errors are absent, plot just the reported estimate with no error bars. For true numerical uncertainty the author must supply legitimate interval columns or explicitly authorize a defensible computation from source data.

## 4. Rendering + inspection workflow

- Run figure script and ensure all output files open.
- Inspect SVG and PDF at target physical width and at zoom; compare measured labels against the actual CSV.
- Check PNG effective resolution using `inspect_figure_files.py` and publication target width.
- Insert into manuscript, render the entire paper, inspect page placement, font size, colors and caption adjacency.
- Record exact software/environment and file hash or a bounded declaration of what could not be run.
- Run figure manifest validator if structured provenance is available; it does not replace manual science checks.

## 5. Source preservation

Maintain `original_data/`, `figure_sources/`, `exports/`, `figure_manifest.json`, `captions/`, `qa_report.md` as a **suggested** working layout, not an enforced external drive. Do not overwrite author-owned original research data. For frozen results, derived display files get new filenames and preserve the original audit trail.

## 6. Known limits of supplied scripts

Bundled utilities are an **honest baseline**, not a publication-ready universal plotting engine. They do not compute p-values, cross-validation, confidence intervals, calibration bins or complex estimands, detect fabrication, choose correct scientific claims, reproduce experiments, access external datasets, guarantee font licensing, or verify publisher rules. Scientific and editorial review remains mandatory.
