# Theory, proof, and algorithm consistency

Open for mathematical formulations, new computational or quantum operators, guarantee requests, theorems, proofs, convergence or complexity claims, and theory audits.

## 1. Formalization contract

Declare the following before algebra:

- **Objects:** domain/codomain, dimensions, parameters, data-generating process, sources of randomness, observations and allowed information.
- **Task:** decision, prediction, estimation, optimization or learning objective; relevant distributions and access constraints.
- **Definitions:** symbols, units, operators, initialization, update, stopping conditions, output and loss. Distinguish discrete vs continuous variables.
- **Baseline:** exact reference method or inherited mathematical object; identify all modifications.
- **Property:** what the new mechanism purports to guarantee, improve, or measure, and under which regime.

Build a one-to-one symbol map from mathematical notation to pseudocode and any inspected code. A property of an idealized algorithm does not automatically apply to the implemented one.

## 2. Technical obstruction -> theoretical proposition

A useful proposition explains why the proposed object resolves a named obstruction or what hard boundary limits it. Candidate types: expressivity separation under defined resources, consistency or unbiasedness of an estimator, stability, convergence under assumptions, generalization bound, sample/shot complexity, approximation error, identifiability, or impossibility/counterexample.

Reject empty claims such as "the loss is nonnegative", definitions disguised as lemmas, or theorems that compare incompatible resource models. Do not force a theorem when the contribution is experimentally testable and no nontrivial guarantee follows.

## 3. Proof development protocol

1. State theorem with quantifiers, domain restrictions, randomness and probability level.
2. Explicitly label assumptions `A1, A2,...`, record which are checkable and where they might fail.
3. State dependencies on existing lemmas with verified sources. Do not silently import a theorem from an unrelated setting.
4. Derive each implication and inequality, with justified algebra and limiting cases; track constants and hidden dependencies.
5. Attack boundary cases: zero/maximum norm, singular matrices, nonconvex loss, finite samples, degenerate distribution, finite precision, unavailable gradient, noisy measurement.
6. Try a counterexample. If proof fails, mark `PROOF_GAP` or `COUNTEREXAMPLE`, not `VERIFIED`.
7. Check computational and memory complexity, fairness of compared resources and sensitivity to approximation or sampling.

Distinguish a **theorem proved for a model**, **empirical support for a predicted behavior**, and **conjecture**. Empirical plots cannot prove universal statements.

## 4. Algorithm-to-theory audit

Map all ideal-theory operations to implemented counterparts: preprocessing, normalization, gradient reversal/clipping, projection, regularization, minibatching, optimizer, precision, thresholds, fallbacks, stochastic seeds, time limits and post-processing. Mark any divergence and the claim it affects. Do not insert absent code components into an architecture figure.

For quantum/quantum-ML, also map encoding, qubit/register count, circuit depth, entangling pattern, observables, shots, measurement post-processing, noise model, analytic vs sampled expectation, optimizer access and classical data loading. Differentiate statevector simulator outcomes from hardware evidence and from asymptotic quantum advantage.

## 5. Proof audit output

Use this compact format:

`Definition -> Assumptions -> Proposition -> Dependencies -> Proof steps -> Boundary/counterexample checks -> Code mapping -> Scope verdict`.

Verdict values: `PROVED_WITHIN_ASSUMPTIONS`, `PROOF_GAP`, `FALSE_WITH_COUNTEREXAMPLE`, `EMPIRICAL_ONLY`, `NOT_TESTED`. For every gap, name the exact unsupported step and a bounded next mathematical action. Avoid papers with formally impressive but irrelevant lemmas.
