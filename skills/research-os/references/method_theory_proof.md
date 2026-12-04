# Method, Mathematics, and Proof Standard

## Contents

1. Formal problem lock
2. Method invention contract
3. Mathematical necessity test
4. Assumption ledger
5. Theorem nontriviality gate
6. Proof construction
7. Proof adversary
8. Theory-algorithm-code-experiment contract

## 1. Formal problem lock

Before finalizing a method, define:

- input space;
- output/decision space;
- state or representation;
- observed and latent variables;
- information-access model;
- decision variables;
- objective(s);
- constraints;
- stochasticity/randomness;
- costs/resources;
- target property;
- evaluation regime.

Do not let implementation details define the scientific problem after the fact.

## 2. Method invention contract

A candidate method should satisfy:

`technical obstruction -> new technical object -> new mechanism -> algorithmic consequence`.

For each step, answer:

- What precisely fails in the closest methods?
- What new object/state/representation/operator/criterion is introduced?
- Why can the closest formulation not express the same capability?
- What mechanism changes the solution behavior?
- What algorithm follows from that mechanism?
- What property should become observable if the mechanism is correct?
- What result would falsify the proposed mechanism?

Reject novelty arguments based solely on module composition, renaming, or implementation convenience.

## 3. Mathematical necessity test

For every equation or theoretical object, state its role:

- inherited foundation;
- adapted formula;
- proposed definition;
- objective;
- estimator;
- constraint;
- bound;
- convergence/stability result;
- identifiability result;
- complexity result;
- impossibility/boundary result;
- bridge from theory to algorithm;
- bridge from theory to experiment.

If no role can be named, remove the mathematics.

## 4. Assumption ledger

For each assumption record:

- exact mathematical statement;
- role in each proof/result;
- physical/domain meaning;
- whether it is observable/testable;
- plausibility in the target setting;
- what fails when it is violated;
- experiment/stress test that probes the violation;
- whether the assumption can be relaxed;
- closest prior work using the same assumption.

Do not hide a strong assumption in prose.

## 5. Theorem nontriviality gate

A theorem is not a contribution merely because it is formally true.

Reject or demote a theorem if it is primarily:

- a restated definition;
- a direct one-line consequence of clipping, normalization, sigmoid range, norm non-negativity, or another construction that makes the result immediate;
- a renamed standard theorem with no new consequence;
- a property the algorithm does not use;
- a property not tested or interpreted anywhere;
- an artifact of an assumption so strong that the result has no meaningful regime.

Ask:

1. Does the method need this result?
2. Does the result establish a property not already obvious from construction?
3. Would a technically competent reviewer care?
4. Does it distinguish the method from the closest formulation?
5. Does it change algorithm design, analysis, or experiment?

If not, remove it or present it as a simple property rather than a theorem-level contribution.

## 6. Proof construction

Build proofs through an explicit dependency chain:

Definitions -> Assumptions -> Lemmas -> Proposition/Theorem -> Corollaries -> Algorithmic implication -> Empirical implication.

Use only the minimal number of lemmas needed to expose the logic. Do not create artificial lemma chains for appearance.

For each main result:

- state all quantifiers and domains;
- state assumptions by reference;
- define all symbols before use;
- identify whether the statement is deterministic, probabilistic, asymptotic, finite-sample, or conditional;
- separate existence, uniqueness, convergence, and rate claims;
- explain why the result matters for the method.

## 7. Proof adversary

Attempt to break every central proof using:

- zero/empty cases;
- one-element cases;
- degenerate rank;
- singular matrices;
- boundary constraints;
- extreme parameter values;
- small and large limits;
- assumption removal;
- sign changes;
- dimension mismatches;
- index/quantifier swaps;
- branch incompleteness;
- hidden dependence between random variables;
- unjustified interchange of expectation/limit/derivative;
- unsupported inequalities;
- circular reasoning;
- existence/nonexistence and uniqueness/nonuniqueness;
- numerical approximation vs exact mathematical statement.

When a proof cannot be checked completely, mark `UNRESOLVED`. Never convert an outline into a proof by confident prose.

## 8. Theory-algorithm-code-experiment contract

Create a mapping for each central object:

| Scientific object | Equation/theorem | Algorithm operation | Code representation | Experiment/diagnostic |
|---|---|---|---|---|

Verify:

- same inputs;
- same outputs;
- same update rule;
- same assumptions;
- same constraints;
- same stopping/fallback behavior;
- same metric/observable.

Any material mismatch requires code correction, theory correction, experiment redesign, or claim downgrade. Do not repair a mismatch only in manuscript wording.
