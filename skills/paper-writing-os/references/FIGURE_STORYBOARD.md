# From paper argument to a coherent figure narrative

Open when planning Figure 1...N, choosing panels, ordering displays, deciding main vs supplementary, or auditing whether the paper can be understood from figures and legends alone.

## 1. Plan backward from bounded scientific claims

Construct a claim graph, not a collection of pretty plots:
`Problem/obstruction -> technical object -> method identity -> main effect -> mechanism test -> boundary/cost -> bounded implication`.

Assign claims to displays:
- `METHOD` figures explain **what is implemented**, not its efficacy.
- `RESULT` figures compare observed behavior on a stated evaluation population; uncertainty needs source and unit.
- `MECHANISM` panels distinguish one hypothesized explanation from alternatives only if experiment design isolates it.
- `ROBUSTNESS` panels probe specified shifts, noise/perturbations or alternate contexts without generalizing to unseen settings.
- `QUALITATIVE` displays illustrate individual observations with a transparent selection rule; they rarely establish prevalence.
- `THEORY` panels visualize definitions, geometry, counterexamples or proof structure; a plot cannot prove a theorem.
- `CONTEXT` tables/diagrams describe cohorts, workflow and data preparation; do not use a data-flow chart as evidence of fairness.

## 2. Storyboard columns (required for serious multi-figure work)

`Figure | dominant scientific question | claim_id | panel | role | exactly inspected data/code | independent unit | encoding and dimensions | statistical annotation | allowed conclusion | reviewer challenge | main/supplement`.

One panel should answer one question. A multi-panel figure should converge on one coherent dominant claim, not be a junk drawer. Each subplot must be worth its space in the reduced paper width.

## 3. Practical figure ordering patterns

### AI/ML empirical paper
- **F1** task / information access / verified pipeline, separating training from inference.
- **F2** principal fair baseline comparison, including direction of improvement and uncertainty if valid.
- **F3** ablations that address the distinguishing technical mechanism; actual tested variants only.
- **F4** failure regimes, sensitivity, generalization or cost evidence if central.
- **Supplement** hyperparameter detail, per-dataset full tables, additional cases (never bury counterexamples necessary to interpret headline claims).

### Proof-heavy / optimization paper
- **F1** mathematical object, feasible geometry or counterexample schema.
- **F2** algorithm flow / invariant trace or visual intuition labeled conceptual.
- **F3** numerical illustration, if actually tested, aligned with hypotheses and resource budget.
- **F4** boundary conditions or cases where assumptions break, if evidenced.

### Quantum / QML paper
- **F1** exact circuit/operator, input encoding and output readout; simulator/hardware status explicit.
- **F2** main comparison at matched problem/data/measurement resources.
- **F3** depth/shot/noise or ablation only when observed; note stochastic source.
- **F4** cost vs performance or predicted/observed regimes, clearly separating theoretical bound from experiment.

### Dataset/review paper
- **F1** cohort/source taxonomy and selection flow; **F2** coverage/quality distributions; **F3** evidence map or structured synthesis. No fake empirical 'ours vs SOTA' panel in a review.

Not every project needs four figures. Honor page limits, evidence availability and whether a small table or concise text is better.

## 4. Deliberate composition

- Layout order: left-to-right / top-to-bottom matches the actual causal or processing order. Use panel letters `a`, `b`, ... consistently with legend and manuscript.
- Group panels sharing units and inference; use a shared scale only when semantically valid and avoid invisible cross-panel normalization differences.
- Align labels, legends and panel rectangles; preserve breathing space. Avoid over-dense Figure 1 with every dataset, loss and metric.
- Place most important question in the most visible position, not necessarily visually largest if the venue width constrains it.
- Each figure's title/legend can be understood without searching another figure; abbreviations and transformations still require explanation.
- Use figure-to-table separation: exact main values in a table if many decimals matter; show shape/uncertainty/relationships visually instead of duplicating a table as a bar chart.

## 5. Case: 'many experimental tables but weak figures'

If results consist solely of aggregate benchmark score tables:
- Make one well-designed dot/rank chart or compact heatmap of **only measured** values, retaining exact metric/benchmark labels.
- Do **not** add confidence intervals, seed distribution, significant stars, calibration curves or training dynamics unless the requisite source exists.
- Use text labels or table for subtle differences; avoid a compressed y-axis exaggerating their size.
- If multiple metrics compete, separate panels or use Pareto/scatter only where trade-offs share a coherent interpretation.
- A clear figure need not introduce a new experiment. Label a figure derived from the supplied summary table as `author-reported aggregate`, not an independent verification of runs.

## 6. Deliverable format

For each figure write:
`One-line takeaway; why this figure exists; a/b/c panel map; exact source; statistical unit; visual design sketch; caveat; preliminary English caption; mandatory/optional status; manuscript placement; evidence status`.

Then conduct a **redundancy test**: removing each panel, does the paper lose a distinct and necessary inference? If not, delete it or move it to supplement. A figure should support the manuscript, not force the manuscript to justify the graphic.
