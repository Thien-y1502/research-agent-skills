# Quantum/circuit scientific figure checklist

## Contents
- Inputs and registers
- Physical and algebraic semantics
- Learning and measurement arrows
- Evidence and QA

## Inputs and registers
Read actual circuit code, symbolic diagram specification or verified manuscript definitions. Record register/qubit indexing, ordering/endian convention, Hilbert space dimensions, gate type/parameter and explicit layer sequence. Preserve physical input preparation, data encoding, trainable gates and entangling connections. Use correct bra-ket, tensor and subscript notation, with clearly distinct quantum/classical wires.

## Physical and algebraic semantics
A unitary gate must have the proper target wire(s) and control markers. For open-system maps, explicitly distinguish CPTP channels, stochastic noise, Kraus evolution and ideal gates, with claims checked against mathematical source. Never draw a state copy/fanout that violates no-cloning or treat repeated measurements as equivalent to an unmeasured state continuation. A non-unitary operation requires a meaningful label such as measurement, reset, channel or postselection.

## Learning and measurement arrows
Represent training-only supervision, classical optimization, gradients, parameter updates and feedback separately from inference. Do not draw gradients as physical backward quantum wires. State whether classical decoding occurs from bit strings, shot-based expectation values or simulated state vectors. For resource plots identify depth, two-qubit gate count, shots, state-preparation cost and omitted classical expenses.

## Evidence and QA
Map each gate/symbol to source line or equation identifier, then verify a minimal circuit case when tools exist. Render vector, inspect at final print width and grayscale, ensure no gate/control wire overlap or ambiguous arrow. Label theory-only constructions explicitly. A checked graphical structure does not constitute an experimental run or theorem proof.
