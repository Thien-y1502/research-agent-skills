# Scientific Figures, Tables, Matrices, and TikZ Standard


## Contents

- Purpose
- 1. Visual-object contract
- 2. Figure selection by scientific question
- 3. Line-plot requirements
- 4. Heatmaps and matrices
- 5. Three-dimensional plots
- 6. Axes and units
- 7. Error bars/bands
- 8. Plot source provenance
- 9. Export formats
- 10. Multi-panel figures
- 11. Conceptual diagrams
- 12. TikZ visual grammar
- 13. Quantum diagrams
- 14. Tables as scientific objects
- 15. Main result table
- 16. Decimal precision
- 17. Matrix comparison tables
- 18. Caption standard
- 19. Reference-before-object rule
- 20. Cross-reference consistency
- 21. Placement

## Purpose

Use this reference for experimental plots, conceptual diagrams, architecture flows, tables, matrices, captions, and cross-references. Visual objects are evidence-bearing parts of the scientific argument, not decoration.

## 1. Visual-object contract

Every Figure or Table must answer:

- What scientific question does this object answer?
- Which claim does it support or bound?
- What data or derivation produced it?
- What is the statistical unit?
- What uncertainty is shown?
- What interpretation is permitted?
- What common misreading must be prevented?

If none can be answered, remove the object.

## 2. Figure selection by scientific question

Prefer:

- line plot: trend over ordered variable/time/severity/scale;
- scatter: association, heterogeneity, paired behavior;
- paired dot/slope plot: paired method comparison;
- Pareto/frontier plot: performance-cost trade-off;
- heatmap: matrix/correlation/per-condition performance;
- calibration plot: reliability;
- ROC/PR: discrimination when justified;
- survival/time-to-event curve: time-to-event problems;
- box/violin/raincloud: distribution, with independent units visible when possible;
- surface/3D: only when three dimensions carry necessary scientific structure.

Do not default to bar charts when a line, dot, distribution, or paired plot reveals more structure.

## 3. Line-plot requirements

For multiple methods distinguish by at least two of:

- color;
- marker;
- line style.

Use readable, colorblind-aware colors. Avoid neon/saturated palettes. Ensure grayscale remains interpretable when practical.

For repeated experiments show appropriate uncertainty. Define it in the caption.

## 4. Heatmaps and matrices

Use light, readable palettes. For diverging quantities use a scientifically meaningful center, often zero.

For confusion matrices state whether values are:

- raw counts;
- row-normalized;
- column-normalized;
- globally normalized.

Display values inside cells only when they remain legible.

## 5. Three-dimensional plots

Use 3D only when the third dimension changes scientific interpretation. Do not use 3D bars for aesthetic effect. Prefer 2D heatmaps/contours when they communicate the same relationship more accurately.

## 6. Axes and units

Every quantitative axis should have:

- variable/metric name;
- unit when applicable;
- transformation/log scale indication;
- range chosen without misleading truncation.

Use log scale only when scientifically motivated and state it in caption/text.

## 7. Error bars/bands

Define exactly:

- standard deviation;
- standard error;
- confidence interval;
- credible interval;
- interquartile range;
- bootstrap interval.

The caption must state what unit was resampled/aggregated.

## 8. Plot source provenance

For each plot preserve:

- source CSV/JSON/parquet;
- processing script or deterministic code;
- filters/exclusions;
- aggregation;
- uncertainty computation;
- plotting parameters that affect interpretation.

A publication figure should be reproducible without reading values from pixels.

## 9. Export formats

For publication prefer vector outputs where supported:

- PDF;
- SVG converted appropriately;
- PGF/TikZ/PGFPlots when useful.

Also create PNG preview for quick inspection. Do not use screenshots of notebook plots in the manuscript.

## 10. Multi-panel figures

Use panels only when the panels jointly answer one scientific question. Each panel must be referenced in caption/text and use consistent scales/legends where comparison requires it.

Avoid tiny multi-panel grids whose labels cannot be read at final journal size.

## 11. Conceptual diagrams

Use conceptual diagrams for:

- method information flow;
- system architecture;
- theory-method relationships;
- training/inference phases;
- quantum-classical hybrid loops;
- data/control paths.

Every arrow must correspond to actual information, control, optimization, or causal direction described by the method. Do not use arrows as decoration.

## 12. TikZ visual grammar

Define a small reusable grammar, for example:

- rectangular process node;
- data/input node;
- decision node only when a true branch exists;
- solid arrow for primary flow;
- dashed arrow for optional/feedback relation;
- separate style for quantum vs classical processing when relevant.

Keep node text short. Put explanation in caption/prose, not paragraphs inside boxes.

## 13. Quantum diagrams

A hybrid quantum-classical diagram should distinguish when relevant:

- classical input/preprocessing;
- data encoding/state preparation;
- parameterized quantum circuit;
- entangling layers;
- measurement/observable;
- finite-shot estimator;
- classical loss;
- classical optimizer;
- parameter feedback;
- mitigation/QEC layer;
- hardware/simulator boundary.

Do not draw a generic circuit that hides the actual mechanism.

## 14. Tables as scientific objects

Common table roles:

- closest-work comparison;
- dataset provenance;
- assumptions;
- main results;
- ablation;
- robustness;
- cost/resource;
- quantum resource ledger;
- failure analysis.

Each column must have a defined scientific meaning.

## 15. Main result table

Prioritize a small number of decision-relevant metrics. Include uncertainty when required. Avoid dozens of columns merely because all metrics were computed.

Follow venue conventions for table emphasis; avoid bolding or italicizing overlapping or statistically indistinguishable differences as if they were decisive wins.

## 16. Decimal precision

Choose precision compatible with measurement uncertainty and metric granularity. Do not report spurious digits.

Use consistent precision within a column unless a scientific reason requires otherwise.

## 17. Matrix comparison tables

Do not use ambiguous checkmark matrices. If a cell uses yes/no/partial, define the criterion operationally.

For closest-work matrices prefer factual fields over subjective scoring.

## 18. Caption standard

A caption should normally make clear:

- what is displayed;
- experimental setting;
- metric/quantity;
- important normalization;
- uncertainty definition;
- number of independent units/seeds when material;
- bounded takeaway if needed.

Do not write a vague caption such as "Results of the experiment."

## 19. Reference-before-object rule

Introduce the scientific question and reference the object in prose before the object when layout permits. Do not insert a Figure/Table with no textual purpose.

After an important Figure/Table, interpret the pattern and bound the conclusion. Do not repeat every cell/point numerically.

## 20. Cross-reference consistency

Use a single consistent convention throughout the manuscript—either full names (`Figure`, `Table`, `Equation`) or the venue's standard abbreviations (`Fig.`, `Tab.`, `Eq.`)—without mixing conventions within the same document.

## 21. Placement

Do not force floats with aggressive manual placement unless required by the venue. Avoid widespread `[H]` use. Follow the official template and preserve readability.

Follow the target venue template's directory convention for external image files (such as `figures/` or alongside `main.tex` when flat packaging is required).
