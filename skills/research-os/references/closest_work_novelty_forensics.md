# Closest-Work Forensics and Novelty Falsification


## Contents

- Purpose
- 1. Closest-work decomposition
- 2. Compare at the right level
- 3. Novelty collision classes
- 4. Weak novelty patterns
- 5. Stronger novelty classes
- 6. Required novelty chain
- 7. Adversarial questions
- 8. Reviewer-2 attack
- 9. Novelty matrix
- 10. Gap taxonomy
- 11. Differentiator test
- 12. Novelty status decision

## Purpose

Use this reference after the broad literature landscape and before method invention. The goal is to attack the proposed novelty until the remaining contribution is technically precise, testable, and distinguishable from prior work.

## 1. Closest-work decomposition

For every closest paper create a structured record with:

- scientific problem;
- unit of analysis;
- inputs and outputs;
- access model;
- state/representation;
- decision variable;
- objective;
- constraints;
- assumptions;
- technical object;
- mechanism;
- algorithm/update rule;
- theory/proof dependencies;
- complexity;
- data;
- evaluation regime;
- strongest baseline;
- result;
- failure modes;
- limitations;
- implementation details relevant to equivalence.

## 2. Compare at the right level

Do not compare only named modules. Compare:

- mathematical object;
- information available to the method;
- invariances;
- objective landscape;
- update operator;
- optimization dynamics;
- constraints;
- guarantee;
- cost model;
- evaluation falsifier.

Two architectures may be different in appearance but equivalent in operative mechanism.

## 3. Novelty collision classes

Classify collisions:

### Exact collision

Same core formulation and mechanism.

### Reparameterization collision

Same method after an invertible or trivial variable change.

### Objective collision

Different architecture but effectively the same optimized objective and information.

### Update collision

Same iterative map/update rule with renamed quantities.

### Representation collision

Same representational object under alternate terminology.

### Application-only collision

Method exists; only domain/dataset differs.

### Evaluation-only collision

Method exists; only benchmark or stress test differs. This may still be a valid evaluation contribution but not a method contribution.

### Theoretical-extension collision

Method exists, but the proposed theorem genuinely extends guarantees. Novelty must then be positioned as theory, not as method invention.

### Mechanism collision with implementation variation

Implementation differs but the causal mechanism is unchanged.

## 4. Weak novelty patterns

Treat these as weak by default:

- "no one used method X on dataset Y";
- combining familiar modules without a technical obstruction;
- changing a loss weight without a new principle;
- replacing one backbone with a stronger backbone;
- adding attention/transformer/RL/quantum circuit as a generic component;
- renaming an existing score or certificate;
- reporting a new dataset only;
- adding more experiments without a new evaluation principle.

These can support a paper only when the scientific contribution is clearly elsewhere.

## 5. Stronger novelty classes

Potentially substantive novelty can arise from:

- new problem formulation exposing an ignored constraint or interaction;
- new technical object enabling a previously unavailable operation or guarantee;
- new estimator/objective/algorithmic mechanism;
- new identifiability result;
- new access-model result;
- new robustness/failure characterization;
- new lower/upper bound;
- new impossibility/collapse result;
- new evaluation protocol that falsifies claims prior benchmarks cannot test;
- new end-to-end resource formulation changing the conclusion;
- a transferable principle spanning multiple instantiations.

Each still requires evidence and prior-art survival.

## 6. Required novelty chain

For method novelty require:

technical obstruction -> why prior methods cannot resolve it under the target assumptions -> new technical object -> mechanism -> algorithmic consequence -> property or empirical consequence -> discriminating test.

If any arrow is missing, the novelty story is incomplete.

## 7. Adversarial questions

Ask:

1. What is the nearest mathematical equivalent?
2. Could a reviewer describe the method as "X with Y renamed"?
3. Does the proposed component change the information set or only parameterization?
4. Is the gain explainable by more compute, more parameters, stronger preprocessing, or extra data?
5. Does the claim survive if module names are removed?
6. Is the new object operationally measurable or only rhetorical?
7. Could a classical/dequantized method reproduce the same effect?
8. Does the theorem distinguish the method or merely restate construction?
9. If the application is removed, is anything scientifically new left?
10. If the strongest baseline is properly tuned, what contribution remains?

## 8. Reviewer-2 attack

Write the strongest skeptical description of the project before experiment:

- "This is equivalent to ..."
- "The only difference is ..."
- "The theorem is immediate because ..."
- "The evaluation cannot distinguish ..."
- "The quantum component contributes only ..."
- "The result may be explained by ..."

Then design the smallest decisive evidence that would answer each objection.

## 9. Novelty matrix

For each nearest paper compare at least:

- setting;
- access model;
- technical object;
- assumptions;
- objective;
- mechanism;
- guarantee;
- resource model;
- evaluation protocol;
- identified failure;
- proposed differentiator.

Do not use checkmarks unless each column has one unambiguous operational definition.

## 10. Gap taxonomy

Classify the surviving gap as one or more of:

- representation gap;
- observability gap;
- identifiability gap;
- optimization gap;
- access-model gap;
- scalability/resource gap;
- robustness gap;
- transfer/generalization gap;
- theory/guarantee gap;
- impossibility gap;
- unmodeled interaction;
- unrealistic assumption gap;
- evaluation blind spot.

Avoid the vague label "research gap" without type.

## 11. Differentiator test

A valid differentiator should be expressible without adjectives:

"Prior work assumes A and optimizes B. The proposed formulation observes C and enforces D, which changes E."

If the differentiator requires words such as novel, comprehensive, intelligent, adaptive, advanced, or powerful to sound meaningful, rewrite it technically.

## 12. Novelty status decision

Possible decisions:

- SURVIVES_DOCUMENTED_SEARCH_BOUNDARY;
- REDESIGN;
- RESCOPE;
- MERGE with an existing direction;
- DROP;
- UNRESOLVED due to inaccessible or ambiguous prior art.

No project is entitled to a novelty-positive outcome.
