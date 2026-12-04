# Equation, Figure, Table, Matrix, and TikZ Standard

## Contents

1. Shared scientific-object rule
2. Equation presentation
3. Figure design
4. Heatmaps and matrices
5. 2D vs 3D
6. Tables
7. Captions
8. TikZ diagrams
9. Cross-reference conventions

## 1. Shared scientific-object rule

Every important Equation, Figure, and Table must answer a scientific question and participate in the argument. Do not include an object merely because a venue permits it or because the object looks sophisticated.

Follow the target venue's style guide for cross-reference naming (`Equation`, `Figure`, `Table`, or abbreviated forms like `Eq.`, `Fig.`, `Tab.` where standard) and keep the chosen convention consistent throughout the manuscript without mixing forms.

Preferred patterns include:

- `The formulation in Equation~\eqref{eq:objective} ...`
- `As illustrated in Figure~\ref{fig:architecture}, ...`
- `The comparison reported in Table~\ref{tab:main} ...`

## 2. Equation presentation

Use the sequence:

`motivation -> definition/derivation -> displayed equation -> symbol explanation -> interpretation -> later use`.

Classify equations internally as `INHERITED`, `ADAPTED`, or `PROPOSED`.

Do not leave labeled equations unused. If an Equation receives a label, later prose, theorem, or algorithm should use that object meaningfully.

Avoid displaying trivial algebra that does not improve understanding.

Keep notation stable across equations, pseudocode, code, figures, and experiments.

## 3. Figure design

Experimental figures should preserve scientific meaning before aesthetics.

Prefer line/scatter/Pareto/heatmap/calibration/ROC-PR/surface representations according to the scientific variable structure rather than defaulting to bar charts.

For trend plots:

- use distinguishable line styles and markers as well as color;
- use clear, professional, colorblind-aware palettes;
- show uncertainty when repeated runs exist;
- label axes with units;
- avoid visually exaggerated axis ranges;
- do not hide unfavorable regions;
- provide vector output (PDF/SVG) when practical and a PNG preview when needed;
- preserve source data and plotting code.

Do not use decorative 3D or perspective effects that distort comparison.

## 4. Heatmaps and matrices

Use light, readable color scales for matrix-like plots. Preserve cell-label readability.

For signed quantities, use a diverging scale only when the center has scientific meaning, for example zero correlation or zero change.

For confusion matrices state whether values are raw counts, row-normalized, column-normalized, or globally normalized.

For comparison matrices, define each row/column semantics. Avoid giant checkmark matrices whose columns have ambiguous meanings.

## 5. 2D vs 3D

Use 3D only when the third dimension communicates a real scientific variable and materially reveals structure that 2D cannot show clearly.

Prefer a heatmap, contour plot, faceted 2D plot, or multiple curves when they communicate the relation more accurately.

## 6. Tables

Common scientific table roles include:

- closest-work comparison;
- dataset/provenance description;
- main result comparison;
- ablation;
- robustness/generalization;
- computational/resource cost;
- quantum resource accounting;
- theory assumptions.

Keep the main table focused on evidence required for central claims. Do not push essential comparative evidence into a supplement when the main paper relies on it.

Use numerical precision consistent with measurement uncertainty. Do not present many decimal places that imply unsupported precision.

Follow venue conventions for table formatting (such as bolding best results only when differences are statistically meaningful or standard for the venue), and let statistics and prose explain the comparison.

## 7. Captions

A caption should be understandable without rereading several pages. Include as needed:

- what is shown;
- dataset/setting;
- metric/unit;
- what uncertainty band/error bar represents;
- number/type of independent repetitions;
- bounded takeaway needed to interpret the object.

Do not turn captions into an additional Discussion section.

## 8. TikZ diagrams

Prefer TikZ/PGF for conceptual architectures and scientific flows when it improves consistency with LaTeX.

Use a minimal visual grammar. For example:

- rectangle: deterministic process;
- rounded rectangle: learned/parameterized component;
- cylinder: stored data/state;
- diamond: branch/condition;
- solid arrow: primary data/control flow;
- dashed arrow: auxiliary/feedback/optional flow.

Every arrow must correspond to a real data, information, optimization, measurement, or control dependency. Do not use arrows merely to create visual movement.

Keep node text concise; put detailed explanation in prose/caption.

For hybrid quantum-classical methods, visually distinguish:

- classical preprocessing;
- state preparation/encoding;
- quantum circuit/process;
- measurement;
- classical optimizer/controller;
- feedback loop.

Place TikZ source inline or export a stable vector PDF according to the target venue template's file organization.

## 9. Cross-reference conventions

Use label prefixes consistently:

- `eq:`
- `fig:`
- `tab:`
- `sec:`
- `alg:`
- `thm:`
- `lem:`
- `prop:`
- `cor:`

Use:

- `Figure~\ref{fig:...}`
- `Table~\ref{tab:...}`
- `Equation~\eqref{eq:...}`

Introduce a Figure or Table in prose before the float when practical, then interpret the result after the object. Do not stack unexplained figures and tables and analyze them much later.
