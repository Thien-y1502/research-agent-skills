# Detailed figure redesign cases: from weak exhibits to defensible figures

The following are **workflows/templates, NOT empirical findings**. No quantitative values, model components or experimental outcomes are asserted by these examples.

## Case A. A paper has only aggregate baseline scores

**Inputs:** author-supplied table with method, benchmark, metric and measured aggregate score; no per-run raw values or uncertainty columns.

**Weak figure:** large 3D grouped bars with narrow vertical range and arbitrary significance stars.

**Defensible design:** panel (a) dot chart showing exactly the author-supplied estimates for comparable methods; (b) compact number table for exact values across datasets if needed. The figure's caption calls these `reported aggregate scores` and defines the metric scale and direction. The Results sentence says 'the reported score is higher under this evaluation protocol' rather than 'statistically significant and robust'.

**What cannot be made:** CI/SD/SEM, p-value, speed curve, cross-validation or per-class failure distribution. To add those, real existing source data and an authorized analysis are necessary. Redesign alone can still dramatically improve legibility and prevent overclaim.

**Figure audit:** check split, benchmark parity, metric orientation, rounding and source path. Use strong contrast plus labels, but no fake error bars.

## Case B. Repeated experiments with matched runs

**Inputs:** author supplies a tidy table with `dataset`, `run_id`, `method`, `score`, and evidence that pair IDs are truly shared experimental conditions.

**Figure:** paired-difference strip plot `proposed - comparator` by real paired run; optionally add a separately specified valid inferential interval if already reported/authorized. Zero is meaningful in differences. Show sample size as number of **paired independent units** rather than raw prediction count. If pairs are not genuinely matched, use independent group distributions, not arbitrary pairs.

**Must verify:** multiple runs under identical split/budget, seed meaning, missing runs and exclusions, whether model training randomness vs dataset sampling is the inferential target.

**Caption:** 'Points represent [verified independent paired units]; differences are [metric point definition]. No inferential interval is shown' if not computed. This can be a high-quality figure without stars.

## Case C. Multimodal fusion classifier methodological schematic

**Context:** a method may include context/current representations, a transformer backbone with low-rank adaptation, additive and multiplicative fusion paths, multi-task classification heads, a contrastive objective, and a gradient-reversal adversarial objective. This is a **component checklist only**: none of these edges or module locations should be considered verified unless actual supplied code confirms them.

**Panel (a):** inference flow with verified input, encoder outputs, representation combination, task outputs. Require an arrow manifest for every edge and tensor shape if stated.

**Panel (b):** training-only losses and labeled target connections. Show gradient reversal in a separate gradient lane so the sign of the backward gradient is unambiguous; do not imply the discriminator is an inference output. If loss source is unverified, show the loss as pending in the working spec, not as a final block.

**Panel (c) optional:** ablation differences derived only from actual conducted variants, not from the schematic's architectural inventory.

**Reviewer challenge:** does the diagram imply architectural fusion or parameter sharing that is absent from inspected implementation? Remove it or mark appropriately. A model figure demonstrates construction, not empirical superiority.

## Case D. Quantum neuron / variational circuit

**Inputs:** exact circuit code, parameter-binding method, feature encoding, measurement observable, shot count and simulator/hardware mode if available.

**Figure 1:** draw state preparation, verified parameterized gates, measured observables and downstream classical function. Dimension, qubit count, depth and parameter sharing come from code inspection, not visual guesses.

**Figure 2:** if actual experiments exist, show measured performance and classical comparison; if none, leave a `HYPOTHESIZED` figure plan only. A simulator learning curve does not prove quantum advantage.

**Figure 3 optional:** shot/noise/compute relationship only for collected evidence. Distinguish shot variance from optimizer seed variation.

**Reviewer challenge:** does data encoding/measurement overhead erase the claimed resource benefit? Depict available resource records honestly; leave unknown cost `NOT_TESTED`.

## Case E. Computer vision / YOLO backbone-neck modification

**Inputs:** actual network graph, configuration and forward code, feature map scales, training/evaluation logs and test images.

**Method figure:** verified backbone, neck and head, skip connections, tensor shapes if checked, and input resolution. Avoid generic 'quantum neck' labels if code does not implement quantum processing.

**Evaluation figures:** PR curve/per-class AP under a declared IoU convention; matched latency-vs-accuracy scatter with actual hardware/batch size; qualitative gallery with raw images, ground truth and predictions using the actual confidence/NMS settings.

**Reviewer challenge:** is the comparison fair in compute and model size, and is the illustrated gallery representative? If not verifiable, narrow the claim instead of adding a showpiece heatmap.

## Case F. Review manuscript or survey without new experiments

**Inputs:** verified included primary works and explicit selection protocol.

**Figures:** evidence taxonomy, methodological evolution, conceptual gap map, or literature comparison matrix. Counts only if the screened corpus is real and documented; an unverified field timeline is a conceptual overview rather than a systematic trend.

**Reviewer challenge:** can each node and relation be tied to an inspected source? Do not imply causal progress or global publication frequency without a true systematic search.

## Common export lesson

All cases need `(1) exact source -> (2) figure spec -> (3) reproducible edit source -> (4) SVG/PDF/PNG as supported -> (5) caption -> (6) final-size and scientific QA report`. An image generated from a prompt alone is not source-code verification or scientific evidence.
