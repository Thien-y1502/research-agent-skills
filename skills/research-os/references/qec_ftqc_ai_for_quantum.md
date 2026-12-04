# QEC, FTQC, Resource Estimation, and AI-for-Quantum Standard


## Contents

- Purpose
- 1. Distinguish physical layers
- 2. QEC experiment record
- 3. Threshold claims
- 4. Decoder studies
- 5. AI-for-control/calibration
- 6. Security and adversarial calibration
- 7. FTQC resource estimation
- 8. EFTQC/budget-aware design
- 9. Hardware architecture neutrality
- 10. QEC + ML reproducibility
- 11. Error mitigation vs QEC
- 12. Compilation/synthesis studies
- 13. Claim boundaries

## Purpose

Use this reference for quantum error correction, fault tolerance, logical resource estimation, neural/ML decoders, quantum control/calibration, compilation, error mitigation, and AI-assisted quantum systems.

## 1. Distinguish physical layers

Always distinguish:

- physical error rate;
- logical error rate;
- code distance;
- syndrome/detection events;
- decoder latency;
- leakage;
- code cycle;
- logical qubits;
- physical qubits;
- fault-tolerant gate construction;
- magic-state/factory resources when relevant.

Do not report a physical metric as if it were a logical-computation metric.

## 2. QEC experiment record

Record:

- code family;
- distance;
- noise model;
- syndrome extraction schedule;
- decoder;
- number of rounds;
- logical observable/error definition;
- boundary conditions;
- leakage model;
- correlated error assumptions;
- decoder runtime/latency;
- confidence interval/statistical unit;
- baseline decoder.

## 3. Threshold claims

A threshold claim requires:

- code family/noise assumptions;
- scaling across code distance/system size;
- definition of logical failure;
- statistical uncertainty;
- finite-size caveats;
- comparison with accepted baselines/literature.

One below-threshold point is not a general threshold theorem.

## 4. Decoder studies

For ML/neural decoders compare against appropriate classical decoders such as MWPM/union-find or domain-standard baselines when applicable.

Audit:

- training data source;
- train/test noise mismatch;
- decoder latency;
- adaptation/calibration;
- hardware drift;
- generalization across code distance;
- correlated errors;
- failure under out-of-distribution noise;
- classical compute cost.

High decoding accuracy alone is not enough if latency violates the control-cycle budget.

## 5. AI-for-control/calibration

Define the physical control objective, not merely ML loss. Possible metrics:

- gate fidelity;
- calibration error;
- drift tracking;
- control latency;
- leakage;
- logical error impact;
- spectroscopy/model error.

Evaluate against classical control/system-identification baselines.

## 6. Security and adversarial calibration

For adversarial AI-for-Quantum studies define threat model:

- attacker capability;
- read/write access;
- telemetry access;
- calibration-service compromise;
- supply-chain assumptions;
- timing;
- detectability;
- realistic constraints.

Compare malicious perturbations against benign drift/noise controls. Do not claim security significance for an attacker model equivalent to full device takeover unless that is the intended scenario.

## 7. FTQC resource estimation

Record assumptions about:

- target algorithm error;
- physical error rate;
- code family;
- code distance;
- cycle time;
- logical gate times;
- T count;
- T depth;
- magic-state factories;
- routing/lattice surgery;
- logical qubits;
- physical qubits;
- runtime;
- architecture.

Resource estimates are conditional. Perform sensitivity analysis over uncertain hardware parameters.

## 8. EFTQC/budget-aware design

When studying early fault-tolerant regimes, evaluate utility under a fixed logical-resource envelope rather than asymptotic complexity alone.

Analyze trade-offs among:

- truncation/approximation error;
- repetitions;
- logical depth;
- logical qubits;
- factory throughput;
- error correction overhead;
- classical alternatives.

## 9. Hardware architecture neutrality

Do not assume every conclusion transfers between superconducting, trapped-ion, neutral-atom, photonic, or bosonic platforms. State architecture-specific assumptions.

## 10. QEC + ML reproducibility

Persist:

- generated syndrome data parameters;
- decoder training configuration;
- code simulator version;
- random seeds;
- noise parameters;
- logical-error calculation;
- latency benchmark method.

## 11. Error mitigation vs QEC

Do not conflate error mitigation with fault tolerance. Count mitigation overhead separately. If an algorithm claim assumes QEC, state logical-resource assumptions rather than presenting a noisy NISQ simulation as equivalent evidence.

## 12. Compilation/synthesis studies

For AI-assisted compilation report system metrics such as:

- T count/T depth;
- two-qubit gate count;
- circuit depth;
- routing cost;
- compilation latency;
- fidelity estimate;
- hardware constraints.

Compare against strong compiler/synthesis baselines with equal input circuits and constraints.

## 13. Claim boundaries

Avoid:

- "fault tolerant" when only error mitigation is used;
- "logical error reduction" when only physical gate fidelity is measured;
- "real-time decoder" without latency relative to cycle budget;
- "hardware scalable" without resource scaling;
- "secure" without threat model and attack evaluation.
