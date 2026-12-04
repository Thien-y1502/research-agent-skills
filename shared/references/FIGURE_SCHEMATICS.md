# Architecture, method, theory, data and quantum schematic studio

Purpose: depict **verified computational structure** so that a reader can reconstruct essential behavior, not merely admire a diagram. Use for neural networks, algorithm workflow, data pipelines, quantum circuits, optimization graphs and mathematical conceptual figures. An aesthetically rendered box is not proof of implementation.

## 1. Source-of-truth extraction protocol

Before drawing, produce a component ledger:
`Component ID | canonical code/config/equation path | exact input/output | data shape if checked | forward operation | gradients/training role | inference role | certainty`.

Independently audit edges:
`Source -> target | object carried (tensor, label, sample, gradient, control, hyperparameter) | direction | transformation | execution stage | code evidence`.

If code is provided, trace actual forward method, training step, loss computation and inference. If only method prose exists, label the draft a **conceptual schematic** with `UNVERIFIED` components. Do not insert residual, attention, normalization, multimodal fusion, entangling operations, metric heads, optimizers or losses that cannot be confirmed.

## 2. Diagram grammar (semantics before color)

- **Solid directed arrows:** forward data/information flow; arrows follow actual computation order.
- **Dashed directed arrows:** optional supervisory/control relation or training-only dependency, but define meaning in legend; do not automatically equate dashed with gradient.
- **Backward/gradient flow:** explicitly distinguish gradients and gradient reversal from forward tensor arrows. In a GRL diagram, forward identity and reversed/scaled gradient are two different semantics; show both only if code confirms.
- **Contained group with label:** verified repeated block, shared backbone, nested module or preprocessing stage. Repetition marker `x N` only when N is verified.
- **Loss nodes:** training objectives; never render as inference-time outputs.
- **Dataset/ground-truth nodes:** external supervision, not an inference feature unless truly used.
- **Optional branch:** show with a legend and exact enabling condition; do not imply active by default.
- **Tensor notation:** use shapes like `[batch, tokens, d]` only when verified; use symbolic `d` and document unknowns rather than invented numeric shapes.

Keep one consistent grammar across all schematic figures in a paper. Minimal visual units: input, transformation, state, head/readout, prediction, objective, and training-only action.

## 3. Step-by-step neural-method schematic

1. Identify inputs and preprocessing, which time/turn/context are observable to the model at inference.
2. Identify encoder/backbone and frozen/tuned parameters; if low-rank adaptation is used, specify adaptation location only if known.
3. Identify intermediate representations and whether they are cached, pooled, concatenated, or computed separately; inspect code for every operation.
4. Trace output heads, fusion, additive or multiplicative terms, masks and normalizations using correct tensor order.
5. Distinguish predictions from associated labels and losses. Show train-only losses in a separate lane, or give them their own subpanel if dense.
6. Check gradient operations, loss weights, feedback paths and optimizers against code. A link to supervised contrastive examples is training-time; not a learned inference module unless it is actually part of the forward pass.
7. Compare figure arrows against equation symbols, implementation methods and manuscript prose **line by line**.

### Example inventory for a multimodal sequence architecture (illustrative inventory only)

Potential verified units **only when source confirms them**: current input segment, preceding context, tokenization, transformer backbone with low-rank adaptation, context/current embeddings, additive branch, multiplicative fusion branch, primary task logits, transition logits, supervised contrastive loss, domain-adversarial loss and gradient-reversal operator. Do not assume joint head fusion, pooling rule, classifier location or loss connectivity without code. Use dotted pending connectors only in a private review draft, never quietly solidify them in the final scientific schematic.

## 4. Quantum circuit/quantum ML diagrams

Record:
- State preparation and input encoding: feature mapping and ordering, normalization/scaling, qubit allocation.
- Gate schedule: gate names, targets/controls, repetitions and depth exactly matching circuit source; distinguish variational from fixed gates and preserve parameter sharing.
- Measurement bases, bit ordering, shots, expectation estimation and classical post-processing.
- Classical/quantum boundary: which computation runs in hardware or simulator; whether any feedback is adaptive, differentiable or repeated.
- Noise/readout model: hardware noise/calibration only if actually measured/implemented; don't draw generic decoherence cloud as evidence of real noise.
- Cost and feasibility: show qubits/circuit width/depth/shots as *measured or verified*; avoid 'quantum advantage' badges.

If circuit art is too wide, split `(a) overview (b) one verified repeated layer (c) readout`, keeping exact mapping and repeat labels. Never copy generic circuit from another paper and claim it is the implementation.

## 5. Mathematical and algorithm figures

- **Geometric intuition:** specify function, domain, assumptions, constraints and whether illustrative parameter values are synthetic; avoid treating a rendered landscape as proof for all parameters.
- **Proof dependency graph:** state what implies what and conditions for each arrow; separate lemmas, assumptions and unproved conjectures, use visual styles for proof status.
- **Optimization flow:** separate actual iteration, update/gradient, stopping criterion, schedules, and postprocessing. Avoid omitting rejections, projections or fallback paths central to correctness.
- **Data pipeline:** distinguish train/validation/test/holdout; mark leak-prone pathways; show grouping and processing per split, data augments only where applied.
- **Graph/communications systems:** label directed vs bidirectional edges, node roles, protocol stage and packet/message meaning. Do not use unspecified 'AI block' as a mechanism.

## 6. Layout quality and source formats

- Prioritize a left-to-right high-level path, with training objective below and outputs at the right when appropriate. Avoid crossing lines, tiny text and decorative icon overload.
- Use consistent box sizing and adequate spacing; keep panel labels outside blocks; use whitespace/grouping over decorative outlines.
- For exact programmatic diagrams prefer author-owned TikZ/PGF, Graphviz DOT, Mermaid, matplotlib SVG, or a vector editor with editable originals. Output choice follows venue/tool availability. Diagram source is essential when 100% zoom clarity is required, not a raster screenshot scaled up.
- Do not claim editability for a flat PNG. A generated picture cannot substitute for TeX/DOT/SVG source when source code is explicitly requested.
- Render and inspect the **actual** generated artifact at intended paper size and zoom before declaring it clean. When rendering unavailable, supply a precise diagram specification and mark visual QA `NOT_TESTED`.

## 7. Architecture audit checklist

`Components verified? | every arrow source and semantic? | train/inference split? | equation/code parity? | label/shape verified? | repeated module count? | gradient and objective connections? | acronym caption? | no invented module? | readable at paper width?`.

If any central component lacks source support, stop and request only the affected code/range **when necessary**. Otherwise provide the best bounded conceptual figure and state what remains unknown.
