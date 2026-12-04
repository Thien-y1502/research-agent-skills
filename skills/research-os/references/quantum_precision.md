# Quantum theory and diagram/implementation precision

## Contents
- Operator validity
- Learning and measurement
- Complexity and advantage
- Proof alignment

## Operator validity
Identify Hilbert spaces, dimensions, register ordering, tensor factors, state normalization, admissible parameters and domains. For gates claimed unitary, check U dagger U = I. For channels claimed CPTP, specify Kraus/Choi/Lindblad representation as applicable, preserve trace and complete positivity, and distinguish an ideal mathematical map from a numerically approximated implementation. Open-system models must not casually substitute pure-state unitary dynamics for physical noise or non-Markovian dynamics. Do not assert physical realizability solely from fitting results.

## Learning and measurement
Separate initial state preparation, data encoding, trainable operator, entangling pattern, observable, basis, shot process, decoder and classical optimizer. Explicitly map measured bitstring ordering, expectation estimators, sample noise and gradient rules to the actual code. If a measurement collapses state, do not draw downstream quantum flow through the same wire without valid reset/repreparation semantics. Label simulated, hardware and analytical results distinctly.

## Complexity and advantage
Account for data loading, circuit depth, gate counts/two-qubit gates, shots, repeated measurements, classical preprocessing, calibration, compilation, error mitigation and QEC overhead when the claim requires total cost. Distinguish predictive performance from computational speedup and provable quantum advantage; include strongest classical or dequantized alternatives under comparable access.

## Proof alignment
For each claimed operator guarantee: list lemma, hypotheses, branch coverage, counterexamples for small dimensions and degeneracy, and code/algorithm map. Formal proof plus explicit domain restrictions is required for PROVEN; finite numerical tests are diagnostics only. A scientific schematic is a representation of these semantics, not independent evidence.
