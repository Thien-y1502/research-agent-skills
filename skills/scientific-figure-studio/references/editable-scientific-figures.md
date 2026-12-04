# Research-paper figure design: evidence, visual narrative, and author-controlled editing

Load this reference whenever creating, revising, replacing, or reviewing a figure for an academic article, survey, research presentation, technical report, or journal/conference submission. It supplements `scientific-figure-protocol.md`, which remains authoritative for evidence and scientific integrity. For general non-scientific editorial diagrams, install upstream `cathrynlavery/diagram-design` (MIT); scientific deliverables override HTML-only defaults, branding gates, ornamental layout budgets, and manual-export rules.

## 1. Read the paper and protect the scientific meaning

- Pair with **Research OS** (`research-os`, if installed) whenever available and relevant. Research OS owns evidence extraction, source hierarchy, equations/algorithm semantics, experiments, limitations, and claim/novelty verification. This skill owns the visual encoding, editable construction, and release QA. Neither role may override the paper with plausible-sounding but unverified content.
- Inspect the supplied manuscript and relevant equations, algorithms, evidence tables/plots, diagrams, appendices, and experimental artifacts *before* choosing the picture. If a document is inaccessible or incomplete, clearly mark the affected visual decisions `UNVERIFIED`; request missing inputs for evidence-dependent panels. Do not reconstruct unknown measurements from adjacent prose.
- Determine the exact question and reading path: problem and obstruction; research object; mathematical or physical mechanism; algorithm and information flow; experimental evidence and limitations; distinction from a baseline. Never assume the paper's domain alone determines the diagram.
- Inventory existing figures/captions/cross-references and proposed insertion places. Do not duplicate a source figure or change its semantic role without specifying the proposed replacement and corresponding caption/text modifications.
- Treat reference-paper images as examples of visual grammar, not scientific evidence for the present study. Do not trace or copy copyrighted scientific panels verbatim.

## 2. Freeze a figure-purpose ledger before illustration

Make one record for each proposed figure:

| Field | Exact content |
| --- | --- |
| Figure ID / proposal | Proposed filename and existing figure being replaced, if any |
| Location | Section/subsection, preceding paragraph/equation, and proposed citation point |
| Reader question / research question | What becomes understandable *because* of this visual? |
| Figure class | A conceptual; B measured plot; C formal math/circuit; D procedure; E mixed |
| Exact evidence | Manuscript page/equation/algorithm/figure/table, raw data/hash if empirical |
| Semantic objects | Only supported components, their identities, symbols, and boundaries |
| Typed relations | Directed edges for telemetry, control, quantum channel, feedback, measurement, dependence, etc. |
| What not to imply | Causal effect, deployment, advantage, certainty, performance, or security not established |
| Caption contract | English explanatory caption, panel definitions, assumptions or units where needed |
| Approval state | `PROPOSED` / `TO_REVISE` / `APPROVED` / `INSERTED`; author approval is distinct from QA |

Give a short figure-placement plan before the drawing; for a paper with several candidates, prioritize explanatory value over figure count. Avoid a graphic when a table or concise formula conveys the same information more faithfully.

## 3. Make the science visible with restrained, meaningful pictograms

- Prefer *domain-native objects* over repetitious text boxes: for wireless/network architectures use nodes, base stations, controllers, radio links, and control interfaces when supported; for quantum systems use specific qubits, gate symbols/wires, photonic channels, atomic arrays, levels, spin, noise/QEC subsystems, readout, and classical controllers **only when they represent the actual method**. A generic atom-orbit icon is not a scientifically faithful substitute for all quantum ideas.
- Draw a visual mechanism, not a label catalog: show source of information, where transformation occurs, which component acts, how a decision reaches the environment, and what feedback closes the loop. Add enough spatial/physical cues to let a reader follow the sequence without a paragraph inside each box.
- Reduce in-image prose to essential terminology and notation; move precise explanation and caveats to the English caption and body. Do not remove scientifically indispensable symbols, parameters, controls, gate semantics, or branches simply to make a sparse image.
- Make each arrow a real relationship. Mark data/telemetry vs commands/decisions vs feedback vs quantum transport as appropriate using labeled strokes, line styles, or arrows. Distinguish a fallback *condition* from a drift *scenario*: in a drift-aware runtime controller, high drift can reduce trust and widen uncertainty, but fallback is not automatically triggered by drift alone; adhere to the manuscript's precise runtime check.
- Use native drawing primitives for device icons: independent path/line/shape elements with meaningful groups where necessary. Keep logos, artistic backgrounds, and embellishments out of scientific diagrams unless needed as scientific context.
- Use publication-appropriate typography, flat fills, stroke weights, a white/light background, a small color-accessible palette, and grayscale/print redundancy. Avoid saturated rainbow panels, gradients, glow, shadow, ornamental 3D/cityscapes, over-rounded cards, neon legends, pseudo-plots, and an overly promotional appearance.
- For conceptual drift or mechanism cartoons, label schematic states as **qualitative/conceptual**. No synthetic trend, density, error band, gauge, or probability is to be mistaken for an observed curve. If the shape itself communicates a numerical result, source and compute the actual values.
- Inspect author-supplied reference figures for specific positive lessons (visual grammar, device-icon construction, multipanel storytelling), without carrying irrelevant hardware elements, false measured traces, or reference-specific semantics into the new paper.

## 4. Source-first and fully editable masters: mandatory for scientific diagrams

**Primary requirement:** The author must be able to repair a wrong word, change a symbol, recolor a component, move an arrow, or alter the diagram hierarchy independently, using common software, without relying on assistant regeneration of a raster image.

- Prefer a native `.drawio` / diagrams.net master for architecture, method, protocol, and explanatory schematics. Represent shapes, icons, texts, boundaries, and edges as native `mxCell` objects (or meaningful editable groups). Labels must remain editable values and connections must remain individually adjustable. SVG inserted as one draw.io image, embedded PNG/JPEG, HTML screenshot, and data-URI background **do not** meet this requirement.
- An independently editable native SVG master is acceptable when `.drawio` would destroy geometry or math fidelity: retain `<text>` / `<tspan>` nodes rather than turning every glyph into path outlines. Keep lines, symbols, and shapes independently targetable with stable IDs. Preserve a documented font fallback and the regeneration source. Do not claim that an SVG with one giant raster `<image>` is editable.
- For equations/quantum circuits where LaTeX/TikZ/quantikz is the scientifically authoritative edit source, include that source and export PDF/SVG, and document what can or cannot be edited interactively. For empirical plots, the canonical editable source is the actual plotting script with source CSV/data and traceable transformations; do not force noisy plotting primitives into draw.io.
- SVG is not automatically a fully editable diagrams.net file. A `.drawio` containing the SVG as an image object is insufficient, even if the SVG has vector pixels. If both formats are supplied, construct both from native vector primitives or show that the source conversion preserves independent objects and text.
- Every deliverable must have a single clearly identified **authoritative editable master**; all PDF/SVG/PNG previews must match that master. If editing one exported format will not synchronize to the others, explain how to regenerate exports from the master.
- Never use image-generation output as the canonical scientific figure source. A generated PNG is a preview at most and cannot replace editable shapes, true data, correct notation, and structural consistency. A decorative generated illustration must not be silently passed off as an author-editable diagram.
- Ship color labels and graphic components as editable items whenever technically possible. Do not bundle third-party fonts in a distributable skill/figure ZIP.

## 5. Figure production and export

Default deliverables for a schematic:

```text
figure_id.drawio             # preferred editable master, when suitable
figure_id.svg                # independent vector elements, text preserved
figure_id.pdf                # publication-ready vector export
figure_id.png                # >=300 dpi review preview, not the source
figure_id_caption_en.md      # accurate and self-contained English caption
figure_id_plan.md            # purpose, section, evidence, visual mapping
figure_id_provenance.md      # source locations/hashes, no invented data
figure_id_source.py|tex      # regeneration source, if used
figure_id_QA.json|md         # structure, manual visual, editability, uncertainty
```

For plots, additionally include plot-ready CSV, statistical unit, aggregation/uncertainty choices, experimental provenance, plotting code, and per-dataset hashes as required by the governing scientific protocol. Check current venue artwork rules before treating any dimensions as mandatory. Provide both a print-size preview and the normal resolution; 183 mm is not a universal width.

Construct all labels with consistent notation and provide an English caption containing: what is depicted; panels (a), (b), etc.; meaning of key lines/icons and assumptions; any use of conceptual geometry; limits on inference. Prefer a caption that helps the reader reconstruct the full method without duplicating prose inside the figure.

## 6. Quality gates and actual editor control

1. **Evidence gate:** Reconcile the figure ledger against the paper (equations, algorithms, signals, protocol branches, claims). Identify unsupported pieces; never auto-mark unverified source inputs `PASS`.
2. **Structure gate:** Parse `.drawio` XML and SVG XML; count native editable vertices, separate text labels and connectors; reject a single-page raster image masquerading as a diagram. Check unique IDs and, where meaningful, relation endpoints and arrow types.
3. **Editability gate:** Make a copy, change a label value and independently move a shape/connector in the *source representation*, and verify that those changes are structurally possible. If diagrams.net / Inkscape is available, actually open and edit/export to inspect round-trip behavior; otherwise mark GUI test `NOT_TESTED`, even if XML and vector validations `PASS`.
4. **Export gate:** Check that the vector PDF is not a full-page embedded screenshot, that SVG still contains text nodes, and that the preview is derived from the same master. Do not claim PDF alone allows convenient object-level editing.
5. **Visual gate:** Render and manually inspect the actual diagram, including grayscale, at the target one/two-column dimensions; inspect arrowheads, labels, stroke weights, icon recognition, margins, missing Unicode/math glyphs, and captions. Machine checks never prove aesthetics or lack of overlap.
6. **Manuscript gate:** Confirm planned section placement, number/cross-references, caption/text compatibility, and no misleading causal or experimental suggestion; integrate only after explicit approval unless final insertion was already requested.

Use `scripts/audit_editable_master.py` as a deterministic structural auditor for native `.drawio`, `.svg`, and optional PDF/PNG. That script does *not* certify design taste, GUI operation, or scientific correctness. Report every gate as `PASS` / `FAIL` / `UNVERIFIED` / `NOT_TESTED` with reason; never replace a real test by a plausible assertion.

## 7. Reader-facing handoff

Show the picture as a review preview, identify the authoritative editable master, and provide direct files/ZIP. Describe in one paragraph what the visual reveals and why it belongs in its proposed section. Mention scientific assumptions, any missing source data, and checks that could not run. Give practical diagrams.net / Inkscape edit instructions: labels can be changed independently, shapes dragged, and connections rerouted, then PDF/PNG must be re-exported. Do not insert approved-looking artwork into the source manuscript until the author accepts the figure (unless final insertion was explicitly requested).
