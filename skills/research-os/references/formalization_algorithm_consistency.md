# Formalization, Notation, Algorithm, and Code Consistency


## Contents

- Purpose
- 1. Formal problem record
- 2. Symbol ledger
- 3. Formula provenance
- 4. Equation contract
- 5. Algorithm contract
- 6. Formula-to-code map
- 7. Theorem-to-algorithm consistency
- 8. Metric-to-guarantee consistency
- 9. Complexity accounting
- 10. Dimensional/unit audit
- 11. Reproducible pseudocode
- 12. Consistency decision

## Purpose

Use this reference when moving from a conceptual method to mathematical formulation, pseudocode, implementation, and experiments. The central requirement is one scientific object represented consistently across all layers.

## 1. Formal problem record

Define explicitly:

- instance/sample/system index;
- input space;
- output/target space;
- latent state when relevant;
- observed variables;
- decision variables;
- uncertainty/random variables;
- access model;
- constraints;
- objective;
- time/index structure;
- resource/cost model;
- evaluation target.

Avoid symbols that do not map to an observable, variable, state, decision, or rigorously defined latent quantity.

## 2. Symbol ledger

Maintain a symbol table with:

- symbol;
- meaning;
- type/dimension;
- domain/range;
- unit;
- index set;
- first definition;
- code representation;
- whether inherited or introduced.

A symbol may not change meaning across Method, Algorithm, Figure, Table, and code.

## 3. Formula provenance

Classify every important formula as:

- INHERITED;
- ADAPTED;
- PROPOSED.

For INHERITED formulas, cite the primary origin or an authoritative source.

For ADAPTED formulas, state exactly what changed and whether inherited guarantees still apply.

For PROPOSED formulas, state the design motivation and prove only those properties actually claimed.

## 4. Equation contract

Before an equation:

- state why it is needed;
- state the object being defined/optimized/measured;
- state required assumptions.

After an equation:

- define symbols not already defined;
- give domain/range and unit where relevant;
- explain orientation when it is a metric;
- explain operational interpretation;
- explain computational/measurement cost when material;
- connect to algorithm and experiment.

Do not create orphan equations.

## 5. Algorithm contract

Pseudocode for a method should include when relevant:

- inputs;
- initialization;
- preprocessing;
- update/evaluation loop;
- stochastic sampling;
- constraints/projection/clipping;
- stopping criteria;
- invalid-state handling;
- numerical stabilization;
- fallback branch;
- outputs;
- computationally dominant operations.

Do not omit branches that materially change theorem scope or empirical behavior.

## 6. Formula-to-code map

For every central formula map:

- equation ID;
- code file/function/cell;
- input variables;
- output variables;
- implementation approximation;
- numerical stabilizer;
- unit/range check;
- test case;
- known deviation.

A manuscript description of the ideal formula is invalid if executed code implements a materially different approximation without disclosure.

## 7. Theorem-to-algorithm consistency

Audit these failure modes:

- theorem covers only the main branch while algorithm uses fallback;
- lemma analyzes a sequence different from the implemented sequence;
- proposition bounds a variable that the update does not use;
- theorem assumes exact projection while code uses clipping;
- theorem uses deterministic gradients while code uses finite-shot/noisy estimates;
- theorem assumes fixed hyperparameter while code adapts it;
- theorem assumes normalized inputs while preprocessing does not guarantee normalization;
- theorem requires independence that the sampling procedure violates.

## 8. Metric-to-guarantee consistency

Do not claim a theorem about one quantity is validated by an unrelated metric.

Example checks:

- a safety guarantee requires safety-related observables, not only accuracy;
- a convergence guarantee requires the convergence quantity, not final score alone;
- a calibration theorem requires calibration evidence;
- a quantum resource bound requires resource measurements/estimates, not accuracy.

## 9. Complexity accounting

When efficiency is a claim, specify:

- input-size variables;
- time complexity;
- memory complexity;
- number of model calls;
- communication cost;
- circuit executions/shots when quantum;
- preprocessing cost;
- data-loading/state-preparation cost;
- optimizer iterations;
- constants or regimes that dominate practical behavior.

Do not call a method efficient from asymptotic notation alone when hidden setup costs dominate the tested regime.

## 10. Dimensional/unit audit

For physical, systems, security, or scientific-computing quantities:

- verify units;
- verify normalization;
- verify dimension consistency;
- verify thresholds use the same units as metrics;
- distinguish rates, counts, probabilities, and percentages.

## 11. Reproducible pseudocode

A competent reader should be able to implement the method without guessing a branch that changes scientific behavior. Hyperparameters may be listed in Experimental Design, but algorithmically essential constants and control logic belong in the method description.

## 12. Consistency decision

Return PASS only when the same scientific object is represented consistently in formulation, theorem, pseudocode, implementation, experiment, and manuscript. Otherwise return a precise mismatch list and required correction.
