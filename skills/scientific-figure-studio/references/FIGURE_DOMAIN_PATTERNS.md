# Domain-specific figure patterns and reviewer questions

Use for specialized selection and semantics; consult `FIGURE_PLOT_ATLAS.md` and `FIGURE_STATS_ETHICS.md` for detailed encodings and uncertainty.

## A. NLP, dialogue, LLM and multimodal systems

**Candidate displays:** verified context/current input schematic; per-class performance dot plot and confusion matrix; state-transition counts/matrix; ablation of additive/multiplicative fusion representations; inter-domain transfer matrix; calibration, error examples or efficiency if actual data exist.

**Risk controls:** shared conversation/speaker IDs can cluster observations; train/test turn leakage; macro vs micro vs weighted metrics and class supports; incomplete labels; model input may include future context only if actually allowed; no invented backbone layers, low-rank adapter placements or attention operations; contrastive and adversarial losses are normally training nodes, not extra inference steps.

**Reviewer question:** does the figure show a genuine mechanism contribution or only end-to-end classification differences? A learned embedding projection cannot independently prove a fusion branch's causal contribution.

## B. Quantum computing and quantum machine learning

**Candidate displays:** actual encoding/circuit/readout diagram; shot-/noise-/depth-vs-performance where measured; parameter variation/expressivity illustration; simulator/hardware side-by-side if comparable; performance vs total resource cost; spectral/operator intuition for theory.

**Risk controls:** compare same data/problem and budget; distinguish ideal simulator, noisy simulator and real hardware; record qubits/gates/depth/shots/readout map, initialization and compiler; report stochastic source separately; account for classical preprocessing/optimizer costs; circuit schematic must match implementation and operation order; no quantum advantage claims from one simulator comparison.

**Reviewer question:** is the plotted performance a statistical property of this evaluated setting or a proven algorithmic/complexity separation? The figure cannot bridge that gap.

## C. Computer vision (YOLO, detection/segmentation, generative models)

**Candidate displays:** exact backbone/neck/head with feature strides/channels if verified; PR curves and per-class AP; speed-accuracy trade-offs with hardware; qualitative bounding boxes/masks (matched input/scale); failure cases, domain-shift sensitivity and memory trade-offs.

**Risk controls:** verify actual backbone/neck modules, input size, NMS/threshold, inference batch, mixed precision, class definitions, evaluation convention (IoU/AP range), native image pixels and crop policy. A gallery of 'nice detections' is illustrative, not an accuracy estimate.

**Reviewer question:** does the claimed new neck/backbone really change representation or just the parameter/compute budget? A schematic alone cannot establish accuracy.

## D. Optimization / control / RL

**Candidate displays:** objective vs function evaluations, wall-clock with identical hardware and deadlines, regret vs step, feasibility violations, return distributions over independently trained policies, stability/cost frontier, counterexamples illustrating assumptions.

**Risk controls:** timeouts and failed runs are censored, not silently excluded; best-so-far curves differ from objective sequence; x-axis comparability depends on actual resource. A convergence theorem requires assumptions and proof, not a curve.

**Reviewer question:** which apparent speed advantage survives a comparison under matched compute or evaluation calls?

## E. Cybersecurity / networking / telecom

**Candidate displays:** attack/defense dataflow with explicit threat boundary; PR/FPR vs threshold at known class prevalence; latency distribution and tail quantiles; detection accuracy by attack class, topology, packet rate, interference condition; cost-vs-detection tradeoff.

**Risk controls:** train/test contamination across hosts/sessions/packet bursts, realistic base rate, deployment thresholds and false alarms per time unit; avoid exposing sensitive personal traces; distinguish simulated traffic from real traces and measured from nominal throughput.

**Reviewer question:** do plotted false-positive rates translate to operational workload under the claimed deployment prevalence?

## F. Human subjects, biomedicine and scientific imaging (if relevant)

**Candidate displays:** sampling flow, paired measurements, individual participant traces, effect sizes with valid cluster/subject inference, raw scientific images with scale/controls and nonmisleading enhancements.

**Risk controls:** patient is not the same as image patch; independent unit, ethics and consent, cohort exclusions, uncertainty at participant-level, raw image preservation, selective region choice, and regulatory venue-specific standards.

## G. Literature/review work

**Candidate displays:** concept taxonomy, evidence coverage map, verified publication timeline, method-family comparison and research-gap matrix. **Never** imply a systematic review if source selection/protocol is not systematic; no fake synthesis metric or study count.

## H. Figure package priority under constraints

If paper has restricted figure/page space, prioritize: (1) exact technical object when genuinely complex; (2) main fair result; (3) one mechanistic/control comparison actually supported; (4) failure/robustness or cost only if central; (5) rich but secondary plots in supplement. Under frozen results, use only existing evidence and reduce claim scope. Do not invent a panel for aesthetic symmetry.
