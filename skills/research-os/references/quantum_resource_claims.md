# Quantum AI, QML/QDL, Quantum-Native Learning, and Resource Claim Standard


## Contents

- Purpose
- 1. First classify the research regime
- 2. Quantum ledger
- 3. End-to-end cost
- 4. Classical-data QML
- 5. Quantum kernels
- 6. Variational QNN/QDL
- 7. Barren plateaus and trainability
- 8. Finite shots
- 9. Noise
- 10. Error mitigation
- 11. Quantum-native learning
- 12. Advantage taxonomy
- 13. Advantage evidence ladder
- 14. Classical frontier
- 15. Dequantization audit
- 16. Resource-ablation experiment
- 17. Simulator vs hardware
- 18. Scalability
- 19. Quantum generative models
- 20. Quantum optimization primitives
- 21. Claim wording

## Purpose

Use this reference for classical-data QML, quantum deep learning, variational quantum models, quantum kernels, quantum-native learning, quantum generative models, quantum-inspired methods, and any claim involving quantum advantage or quantum resources.

## 1. First classify the research regime

Do not use "QML" as one undifferentiated category. Identify at least one:

- classical-data QML: classical samples encoded into quantum states/circuits;
- quantum-native learning: inputs are genuinely quantum states/channels/processes;
- AI-for-Quantum: classical/ML methods improve quantum control, calibration, decoding, compilation, characterization, or experiment design;
- quantum-inspired classical methods: tensor networks, sampling/optimization methods, or structures motivated by quantum theory but executed classically;
- hybrid scientific computing: quantum subroutine embedded in a classical workflow.

Evaluation requirements differ across categories.

## 2. Quantum ledger

Record:

- task;
- data type;
- access model;
- encoding;
- state preparation;
- number of qubits;
- logical vs physical qubits;
- circuit depth;
- two-qubit gate count;
- trainable parameter count;
- measurement observable/bases;
- shots;
- backend/simulator;
- noise model or hardware noise;
- mitigation;
- QEC assumptions;
- transpilation settings;
- gradient estimator;
- optimizer;
- quantum calls;
- classical preprocessing/postprocessing;
- state-preparation/data-loading cost;
- runtime/cost estimate;
- strongest classical comparator;
- dequantized/tensor-network comparator where relevant.

## 3. End-to-end cost

Use an end-to-end accounting principle such as:

C_total = C_encode + C_stateprep + C_quantum + C_shots + C_mitigation_or_QEC + C_classical + C_IO.

The exact units can differ, but omitted terms must be explicit.

Do not compare only circuit execution time against full classical training time.

## 4. Classical-data QML

For classical data, explicitly analyze:

- encoding dimension;
- preprocessing compression;
- cost to load features;
- whether amplitude/state preparation assumes QRAM or unrealistic oracle access;
- number of repeated encodings during training;
- finite-shot estimation cost;
- whether classical feature maps/kernels can approximate the same representation.

An apparent asymptotic speedup can disappear after data loading.

## 5. Quantum kernels

Audit:

- feature map;
- kernel estimation method;
- number of circuit evaluations;
- shot complexity;
- kernel concentration;
- train/test kernel construction;
- PSD/numerical correction if applied;
- classical kernel baselines with fair tuning;
- kernel-target alignment or diagnostic only when scientifically justified.

Do not claim benefit from a small benchmark without checking whether a classical kernel or random-feature approximation explains the result.

## 6. Variational QNN/QDL

Record:

- ansatz structure;
- depth;
- entanglers;
- data re-uploading;
- initialization;
- parameter-shift or other gradient estimator;
- shot count per gradient;
- total circuit calls;
- optimizer;
- gradient variance;
- barren-plateau diagnostics where scale/depth makes them relevant;
- expressibility/trainability trade-off;
- noise sensitivity.

A larger circuit is not automatically more expressive in a useful trainable sense.

## 7. Barren plateaus and trainability

If trainability is part of the contribution, analyze:

- gradient magnitude/variance vs qubits/depth;
- initialization dependence;
- local vs global cost;
- data dependence;
- noise-induced effects;
- whether trainability coincides with classical simulability in the studied regime.

Do not infer absence of barren plateaus from successful optimization on a tiny circuit alone.

## 8. Finite shots

Distinguish:

- statevector/exact expectation;
- finite-shot simulator;
- noisy finite-shot simulation;
- hardware execution.

Report shot count and how shot noise affects:

- prediction;
- gradients;
- training stability;
- confidence intervals;
- total cost.

Do not present statevector performance as hardware-realistic without qualification.

## 9. Noise

Define noise physically and mathematically where relevant:

- depolarizing;
- amplitude damping;
- phase damping/dephasing;
- readout error;
- coherent error;
- correlated error;
- device-derived noise model.

Report severity/parameters and whether noise is inserted before/after transpilation.

Noise may regularize or alter expressivity; an improvement under noise is not automatically hardware robustness.

## 10. Error mitigation

Record:

- mitigation method;
- additional circuits/shots;
- bias/variance trade-off;
- calibration overhead;
- assumptions;
- whether the comparator receives equivalent postprocessing opportunity.

Count mitigation overhead in resource claims.

## 11. Quantum-native learning

When input is a quantum state/channel/process, define access precisely:

- number of copies;
- destructive measurements;
- coherent query access;
- controlled access;
- quantum memory;
- collective measurements;
- oracle model;
- preparation access.

Compare against the strongest classical strategy under the same physically meaningful access restrictions.

Do not call CSV data encoded into qubits "quantum-native data".

## 12. Advantage taxonomy

Never use "quantum advantage" as an unqualified phrase. Specify the claimed advantage:

- asymptotic computational complexity;
- query complexity;
- sample/copy complexity;
- memory;
- wall-clock;
- energy;
- accuracy under fixed resource;
- scientific fidelity;
- domain-specific operational metric.

Then state the assumptions and comparator.

## 13. Advantage evidence ladder

Classify evidence level:

- E0: theory;
- E1: classical simulation;
- E2: hardware proof of concept;
- E3: realistic task;
- E4: domain validation;
- E5: practical advantage;
- E6: operational deployment.

Do not describe E1/E2 evidence as E5/E6.

## 14. Classical frontier

For a serious QML claim include strong classical challengers appropriate to the problem:

- linear/logistic baseline;
- tree ensemble;
- tuned neural network;
- optimized classical kernel;
- tensor network;
- low-rank approximation;
- random features;
- dequantized algorithm;
- classical simulation when feasible.

The relevant frontier depends on the technical object, not on what is easiest to implement.

## 15. Dequantization audit

Search explicitly for:

- classical simulation of the proposed circuit family;
- tensor-network approximations;
- randomized linear algebra analogues;
- dequantized versions of the claimed speedup;
- classical shadows/feature approximations;
- regimes where low entanglement makes the method classically tractable.

A quantum resource story must survive the strongest known classical counterattack in the claimed regime.

## 16. Resource-ablation experiment

When claiming a quantum resource causes performance, design matched interventions such as:

- remove entanglement while matching parameter count;
- reduce depth while matching training budget;
- replace quantum feature map with classical surrogate;
- randomize phases/entanglers;
- measure a resource monotone only when operationally meaningful.

Do not infer a resource mechanism from architecture labels alone.

## 17. Simulator vs hardware

Report exactly which results come from:

- ideal simulator;
- finite-shot simulator;
- noise model;
- hardware.

Do not merge them in one narrative as equivalent evidence.

Hardware results require backend/date/calibration/transpilation metadata when available.

## 18. Scalability

At minimum analyze relevant scaling against:

- qubits;
- depth;
- shots;
- dataset size;
- parameter count;
- circuit calls;
- state-preparation complexity;
- classical simulation cost.

A four-qubit success does not establish scalable usefulness.

## 19. Quantum generative models

For QCBM/QGAN/generative QML evaluate:

- mode coverage;
- sample quality;
- training stability;
- finite-shot cost;
- classical generative baselines;
- total sampling cost;
- memorization/overfitting;
- resource-performance frontier.

## 20. Quantum optimization primitives

For QAOA/VQE-like components separate:

- approximation/energy quality;
- optimizer effort;
- circuit depth;
- shots;
- initialization;
- instance structure;
- classical heuristic baseline;
- scaling.

A small toy solution does not establish computational advantage.

## 21. Claim wording

Permitted examples:

- "The simulated quantum model achieved ... under ..."
- "The finite-shot results support ... within ..."
- "The resource accounting indicates that ... dominates in the studied regime."

Avoid:

- "quantum advantage" without type and comparator;
- "hardware feasible" from ideal simulation;
- "noise robust" from one synthetic noise level;
- "scalable" from fixed tiny qubit counts.
