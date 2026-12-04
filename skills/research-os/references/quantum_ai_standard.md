# Quantum AI, QML, QDL, and AI-for-Quantum Standard

## Contents

1. Route the quantum problem correctly
2. Quantum claim boundary
3. Classical-data QML/QDL
4. Quantum-native learning
5. AI-for-Quantum and QEC/FTQC
6. Quantum scientific computing
7. Quantum security
8. Quantum resource ledger
9. Quantum advantage audit
10. Required quantum reviewer attacks

## 1. Route the quantum problem correctly

Do not collapse all Quantum AI into one category. Identify the track:

- classical-data QML;
- QDL/QNN/variational learning;
- quantum kernels;
- quantum-native learning / learning quantum systems;
- AI-for-Quantum computing;
- AI for QEC/FTQC/control/calibration/compilation;
- quantum scientific computing/sensing/inverse problems;
- quantum-inspired classical methods/dequantization/tensor networks;
- quantum security / security of quantum systems.

Apply the track-specific evidence standard.

## 2. Quantum claim boundary

Distinguish:

- mathematical/theoretical advantage;
- query/sample complexity separation;
- simulator performance;
- hardware proof-of-concept;
- task utility;
- practical quantum advantage;
- operational deployment.

Never infer a higher level from a lower level without explicit evidence.

## 3. Classical-data QML/QDL

Audit at minimum:

- data encoding/feature map;
- state-preparation/transduction cost;
- input dimensionality and precision;
- qubit count;
- trainable parameter count;
- circuit depth and two-qubit-gate count;
- shot count;
- parameter-shift or gradient estimator;
- gradient variance/trainability;
- barren plateau risk;
- kernel concentration when applicable;
- noise and finite-shot effects;
- error mitigation;
- transpilation/backend;
- optimizer/classical-loop cost;
- end-to-end runtime/calls;
- strongest classical models;
- tensor-network or other dequantized/classical challenger where relevant.

A small accuracy improvement over a weak classical baseline is not quantum advantage.

## 4. Quantum-native learning

Explicitly define:

- quantum state/channel/process being learned;
- number of copies/queries;
- measurement model;
- whether coherent access is assumed;
- whether quantum memory is assumed;
- oracle model;
- output form;
- classical comparator access model;
- lower-bound assumptions;
- sample/query/measurement complexity;
- noise assumptions.

Do not describe a classical CSV encoded into qubits as quantum-native data.

## 5. AI-for-Quantum and QEC/FTQC

Evaluate AI against a physical/system objective, for example:

- logical error rate;
- decoder latency;
- calibration drift;
- fidelity;
- circuit depth;
- T-count/T-depth;
- compilation quality;
- control stability;
- resource overhead.

An abstract ML loss is not enough when the scientific claim concerns a quantum system.

Separate physical and logical qubits/errors. State QEC assumptions, decoder regime, syndrome information, code distance, noise model, and timing constraints when relevant.

## 6. Quantum scientific computing

For chemistry/materials/sensing/inverse problems, state:

- physical/scientific model;
- Hamiltonian/operator/problem structure;
- mapping/encoding;
- classical frontier;
- precision target;
- state preparation;
- measurement strategy;
- fault-tolerance/error assumptions;
- validation against scientific ground truth or domain evidence.

Answer "why quantum?" using problem structure/resources rather than the application label.

## 7. Quantum security

Distinguish:

- quantum threat to classical cryptography;
- post-quantum cryptography;
- QKD/quantum-network security;
- security of the quantum computing stack;
- quantum-enhanced analytics;
- AI-assisted quantum/PQC security.

Do not use generic quantum terminology to claim a security contribution without a threat model, assets, adversary capability, attack surface, and security objective.

## 8. Quantum resource ledger

Use `assets/quantum_ledger.template.json` and `scripts/validate_quantum_ledger.py`.

Track where applicable:

`C_total = C_encode + C_state_prep + C_quantum + C_shots + C_mitigation_or_QEC + C_classical + C_IO`.

Also record:

- access model;
- qubits physical/logical;
- depth;
- entangling gates;
- shots;
- measurement bases;
- noise model;
- mitigation/QEC;
- transpilation;
- backend/simulator;
- queue/calibration metadata if hardware is used;
- classical optimizer calls;
- memory/runtime;
- precision/quality target.

## 9. Quantum advantage audit

Before any advantage wording ask:

1. Advantage in which resource?
2. Against which best-known classical competitor?
3. Under the same task and quality target?
4. Are data loading/state preparation and output/readout included?
5. Are finite-shot, mitigation, QEC, and classical optimization costs included?
6. Can tensor networks, classical shadows, kernels, low-rank approximations, or another classical/dequantized method challenge the result?
7. Is the claim theory-only, simulation-only, hardware-level, or practical?
8. Which assumptions are required for the separation?

If these questions are not closed, remove or narrow the advantage claim.

## 10. Required quantum reviewer attacks

A quantum reviewer must explicitly challenge:

- unrealistic access model;
- hidden state-preparation cost;
- ignored measurement/shot cost;
- noise-free conclusions presented as hardware evidence;
- simulator timing used as hardware runtime;
- barren plateau/trainability;
- kernel concentration;
- dequantization/classical simulability;
- weak classical baseline;
- physical/logical resource confusion;
- mitigation/QEC overhead omission;
- small-system scaling extrapolation;
- missing classical frontier refresh;
- ambiguous source of the claimed quantum resource.
