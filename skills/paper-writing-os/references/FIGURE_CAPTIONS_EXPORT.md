# Captions, export, figure-to-manuscript integration and production QA

## 1. Complete scientific legend (caption) contract

Write an English academic caption with these elements when relevant:

1. **Lead statement:** what this figure tests or illustrates (not an overclaim of significance).
2. **Panel decoding:** `(a)... (b)... (c)...` in exact visual reading order and same symbol names.
3. **Data population:** dataset/setting/split, independent unit, sample and replicate counts, exclusions/selection policy.
4. **Methods and contrasts:** comparable methods, intervention, threshold, class/group definitions, normalizations, fixed budgets.
5. **Axes/encoding:** quantity, units, direction, color scale, marker identity, reference line and log base if ambiguous.
6. **Uncertainty:** SD/SEM/CI/IQR/range and confidence level, estimator procedure and unit when actually available; describe single-run plots as such.
7. **Statistical tests:** test, sidedness, multiple-comparison adjustment and symbol notation if actually computed.
8. **Source/provenance:** source dataset/experiment/source-code reference or supplement where venue requires; distinguish published/reproduced/adapted images when permitted.
9. **Caveat:** conceptual illustration vs observation; restricted conditions or missing comparisons that would change the interpretation.

Follow venue-specific placement and length rules; not every detail must be duplicated if the venue mandates it in Methods. A caption must not assert numbers/tests/measurements absent from the actual panel and source.

### Example template (placeholders only)

**Fig. [N] | [Neutral takeaway].** **a**, [variable/condition and plotted unit]. **b**, [comparison and metric], measured on [population/split]; each point represents [independent unit]. Error bars indicate [type, level, method] across [n and unit], if available. [Line, color, marker meanings and evaluation thresholds]. [Any disclosed normalization, filtering or simulation status]. [Scope or limitation].

If there is only a reported single estimate, remove the CI sentence entirely rather than substituting a decorative band.

## 2. Figure-to-text numerical audit

For every main result claim create a trace:
`results paragraph -> Figure id/panel -> plotted metric point -> source row and run -> computation/aggregation -> caption definition -> limitations`.

Check decimal rounding and signs (gain in percentage points vs percent), labels, dataset naming, statistical symbols, measurement time, train/validation/test, frozen result version, model ablation name, line and marker identity. Inspect captions as if figure files were separated from manuscript during production.

## 3. Output artifacts and source persistence

Preferred deliverable for authored plots/schematics where tools support it:
- **Editable source:** `.py`, `.tex`/TikZ, `.dot`, `.svg` authored with shapes/text, or native vector editor file. Filename identifies figure/panel and version; record dependencies.
- **Vector preview/final:** `.pdf` and/or `.svg` when permitted, with embedded/selectable vector text/paths where possible. Verify PDFs actually contain vectors, not merely a giant embedded JPEG.
- **Raster companion:** `.png` (or venue-approved TIFF etc.) rendered at physical size and effective resolution. A raster upscaled to 300 DPI metadata is not new detail.
- **Source manifest:** exact input artifact, hash, columns, filters/transforms, any calculation, software/command and author revisions.
- **Caption and image QA report:** text plus checks performed, venue assumptions and unchecked items.

One-column/two-column final widths, DPI, accepted formats and colorspace are venue- and stage-specific. Use official policy. Do not claim compiled/rendered when only source text was generated.

## 4. Technical export checklist

- True physical target dimensions verified; no silently stretched aspect ratio.
- All axis tick labels, panel letters, legends and callouts survive downscaling.
- No clipped glyphs, extraneous margins, partially cut error bars, overlapping annotations or missing negative signs.
- Fonts match style policy; PDF fonts are embedded or acceptable under venue rules; mathematical glyphs render.
- Vector plots keep lines/text crisp at 200-400% zoom; raster image panels have sufficient **native** pixels at reproduction size.
- Dense panels and colorbars show their normalization limits; grayscale/contrast inspected.
- RGB/CMYK, file types, dpi, line art thresholds, caption location, anonymization and supplement placement match current official guide.
- Captions are not accidentally embedded into a file that the publisher expects without legends, or omitted when initial-review PDF expects them alongside figures.
- Insert into final manuscript and visually inspect the compiled/re-exported document **at realistic page width**. Independent figure proof is not enough.

## 5. Useful read-only automation

- `python3 scripts/inspect_figure_files.py F2.pdf F3.png --width-mm 89`: inspect file kind, pixel size, optional effective DPI at supplied width, and SVG/PDF metadata. Does **not** assess statistical accuracy, accessibility or official compliance.
- `python3 scripts/validate_figure_manifest.py path/to/figure_manifest.json --handoff path/to/research_handoff.json`: check structural relationships; no source-truth proof.
- Optional cross-skill check (if `paper-writing-os` is installed): run `python3 <paper-writing-os>/scripts/audit_manuscript.py main.tex --bib refs.bib` for single-file label and graphics-path static checks (does not compile).

Report which checks actually ran and what remains manual/`NOT_TESTED`.

## 6. Official policy examples (verify current versions)

- Nature figure/legend formatting: https://www.nature.com/nature/for-authors/formatting-guide
- Nature research figures: https://research-figure-guide.nature.com/
- Nature initial submission: https://www.nature.com/nature/for-authors/initial-submission
- IEEE graphics resolution/size: https://journals.ieeeauthorcenter.ieee.org/create-your-ieee-journal-article/create-graphics-for-your-article/resolution-and-size/
- PLOS research image integrity: https://journals.plos.org/plosbiology/s/figures
- NeurIPS reproducibility/statistical information checklist: https://neurips.cc/public/guides/PaperChecklist

Examples are not fixed cross-venue rules. Do not equate a figure that passes a technical metadata audit with a submission-compliant or scientifically validated figure.
