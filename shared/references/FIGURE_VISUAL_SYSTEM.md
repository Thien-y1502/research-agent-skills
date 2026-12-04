# Publication visual design system for scientific figures

Open for visual refinement **after** scientific source checks. The goal is professional, calm, high information density without clutter, full-resolution legibility and cross-figure consistency. The visual system may be adapted to the target venue, not vice versa.

## 1. Establish a figure design token sheet before drawing

Record and reuse in every figure:
- **Final physical width:** venue-verified single/double-column width, plus allowable height. If unknown, use a clearly labeled **working** width, not a claim of compliance.
- **Font:** one readable permitted family; MathText/TeX font choices consistent with main manuscript; sizes checked *after placement*.
- **Hierarchy:** figure's panel letters > panel/axis label > ticks/legends > secondary footnotes; use font sizes perceptible at final reduction.
- **Palette roles:** proposed method, comparators, ablation, measurement, target, uncertainty; colors carry the same meaning across figures.
- **Line styles and markers:** add non-color redundancy for category and model identity, including grayscale and color-vision deficiencies.
- **Strokes:** adequate thickness after downscaling; do not use faint thin error bars or microscopic confidence bands.
- **Geometry:** consistent figure margins, panel gap, axis proportions, legend position and corner treatments.
- **Export:** render vector axes/lines/text as genuine vectors; use rasters for photographs or very dense heatmaps when justified; protect labels from clipping.

Example role mapping (a *starting point*, not a mandated color code): proposed method = strongest emphasis; baselines = neutral contrasting shades/styles; ablations = distinct dashed lines/markers; uncertainty = muted translucent band with strong edge; not tested = explicit text, not a numerical zero.

## 2. Information hierarchy and editorial restraint

- Main message should survive a five-second scan: what is compared, on which metric, in which direction, and what uncertainty is visible.
- **Direct labeling** is often stronger than a distant legend for 2-4 series. For crowded legends, group meaning logically, never use unlabeled 12-color palettes.
- Use gridlines sparingly, lower contrast than data, and only if they improve value reading. Avoid rounded 'dashboard cards' and decorative gradients in scholarly plots.
- Align panels and baseline/zero reference lines deliberately. Use shared labels only when axes genuinely match.
- Do not pack 12 figures into a single multipart plate to save figure count at the expense of readability.
- Reserve highlight/emphasis for the contribution; avoid rendering every baseline in saturated bright colors.
- Keep numerical annotations to decisions reviewers actually need: uncertainty, thresholds, meaningful differences, support or definition of units.

## 3. Multi-panel layouts

- Begin with a panel storyboard specifying why (a), (b), (c) belong together.
- Prefer balanced rows/columns and aligned plots. For method+result plates, use independent spatial lanes; do not squeeze schematic typography to fit a plot.
- Panel labels consistently outside content, in a position predictable across the paper; caption order matches reading order.
- Reuse x/y limits across directly compared panels; different limits require explicit visual signaling and caption explanation.
- Share legends and colorbars only if all panels use identical mappings/normalizations.
- A single colorbar for differently normalized heatmaps is misleading; use separate scales or renormalize with documented intent.
- Leave enough space for Unicode math subscripts, negative tick labels, long method names and annotation arrows when exported.

## 4. Accessibility and visual stress tests

Mandatory when possible:
1. **Final-size test:** place PDF/SVG/PNG into intended one-/two-column width and inspect all labels, error bars, and distinguishable series.
2. **Grayscale test:** method identities still distinguished by line/marker/labels and contrast.
3. **Color-vision test:** problematic red-green or similar reliance avoided; consult a simulator if available rather than claiming simulator checked.
4. **Sparse-ink test:** remove backgrounds/icons/frames and confirm meaning survives; decorative content earns no scientific space.
5. **Panel deletion test:** each panel adds distinct evidence.
6. **Caption-free scan:** axis and legend semantics should be broadly identifiable; precise definitions then come from caption.
7. **Zoom test:** vectors remain crisp. A raster screenshot embedded in SVG/PDF does not become vector.
8. **Printing test:** no accidental transparency/blending changes when rasterized or converted by publisher.

## 5. Method figures vs experimental figures

- **Methods:** spatial grouping, clear flow, consistent primitives and verified arrow semantics. Avoid stock icons masquerading as implementation details.
- **Experiment:** data-to-ink fidelity, units, uncertainty, clean axis scaling and chart choice. The exact data values cannot change during 'redesign'.
- **Qualitative/photo:** preserve original data, document cropping/adjustments, use panels and scale bars as discipline requires; do not sharpen/resample to create fake detail.
- **Theory:** equation-to-figure symbol consistency, assumptions, function/domain definition and separate illustrative/verified status.

## 6. Visible output specification

For high-quality production, provide:
`panel layout -> width/height at target scale -> font family and legibility check -> color+marker mapping -> source file -> figure code/diagram source -> final PDFs/SVGs/PNGs -> legend -> QA report`.

A pretty figure with `FIGURE_STATUS=NOT_TESTED` is a draft, not an approved scientific exhibit. If a venue guide is unknown, report styling as a consistent working design and leave compliance unchecked.

## 7. Venue-dependent sizing examples (non-universal)

The verified IEEE graphics reference describes one/two-column widths and distinguishes vector from raster; Nature uses its own editorial figure requirements. Use official guidance from the **actual** venue and submission stage. The exact publisher instruction may differ for review vs final artwork; do not hardcode 89 mm/183 mm, Arial, 300 DPI or a color mode across all publishers. See `FIGURE_CAPTIONS_EXPORT.md` for checks and source URLs.
