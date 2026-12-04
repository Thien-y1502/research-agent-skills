# Architecture figure: component and edge ledger

## Contents
- Structure proof
- Training/inference separation
- Invalidation

## Structure proof
For each component record `node_id | file/function/equation | input shape and units | output shape and units | exact transform | configuration | visibility`. Every edge records `source | target | semantics | training/inference | tensor/parameter dimensions if known`. Only include inferred placeholders when explicitly labeled as hypotheses; never pass fabricated source details to a publication figure.

## Training/inference separation
Use distinct styles for forward data, loss/supervision, optimizer feedback, gradient and repeated/optional paths; do not imply information available only during training flows into inference. Show shared parameter objects and branch merging accurately. Preserve projection, early-stop and fallback branches when scientifically material. A method figure becomes invalid if code paths change; update its source mapping before caption/Results claims.

## Invalidation
Use a fidelity ledger listing preserved, collapsed and omitted components, with reasons. If essential nodes exceed an aesthetic target, use multipanel overview/detail rather than removing scientific truth. A mismatch in tensor sizes, gates, operation order or source identities is BLOCKING until resolved.
