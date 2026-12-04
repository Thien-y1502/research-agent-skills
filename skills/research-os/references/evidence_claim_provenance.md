# Claim, Evidence, and Provenance Discipline


## Contents

- Purpose
- 1. Claim classes
- 2. Evidence requirements by claim
- 3. Claim-evidence ledger
- 4. Number provenance
- 5. Figure/table provenance
- 6. Citation provenance
- 7. Contradiction handling
- 8. Claim scope discipline
- 9. Abstract discipline
- 10. Conclusion discipline
- 11. Evidence strength vocabulary
- 12. Source-of-truth conflict resolution

## Purpose

Use this reference whenever claims, numbers, tables, figures, citations, or conclusions are created. Every important statement must be traceable to a source, derivation, proof, or verified experiment.

## 1. Claim classes

Classify each important claim as:

- descriptive;
- comparative;
- causal;
- theoretical;
- algorithmic;
- complexity/resource;
- robustness/generalization;
- deployment/practicality;
- novelty/positioning;
- mechanism/explanation.

Different claim classes require different evidence.

## 2. Evidence requirements by claim

### Descriptive

Requires verified source or direct observation.

### Comparative

Requires a fair comparison under the stated metric and uncertainty.

### Causal

Requires intervention, randomized design, valid quasi-experimental identification, or a clearly justified causal model. Correlation, ablation, or association alone does not establish causality.

### Theoretical

Requires a checked proof under explicit assumptions.

### Complexity/resource

Requires a defined cost model including omitted terms and asymptotic/finite-size regime.

### Robustness/generalization

Requires prespecified or well-justified stress/OOD/shift evidence, not a single in-distribution test.

### Deployment/practicality

Requires evidence at the relevant deployment layer. Simulator runtime is not end-to-end deployment latency.

### Mechanism

Requires a discriminating experiment that rules out plausible rival explanations. Performance gain alone is not mechanism evidence.

## 3. Claim-evidence ledger

For each claim store:

- claim_id;
- exact wording;
- claim class;
- scope;
- assumptions;
- evidence source IDs;
- evidence strength;
- contradicting evidence;
- statistical uncertainty if empirical;
- proof reference if theoretical;
- permitted sections;
- stronger prohibited wording;
- final status.

## 4. Number provenance

Every number used in Abstract, Results, Discussion, or Conclusion should trace to:

raw result -> processing step -> statistical output -> table/figure -> manuscript sentence.

Do not type final result numbers manually when they can be generated from source data.

## 5. Figure/table provenance

For each figure/table record:

- source files;
- filters;
- exclusions;
- aggregation;
- statistical unit;
- uncertainty calculation;
- plotting/table script or deterministic generation step;
- output filename;
- claims supported;
- limitations.

## 6. Citation provenance

For each citation-bearing sentence store:

- sentence or claim ID;
- source paper;
- exact result/section/page if available;
- semantic support status;
- whether the source is primary or secondary;
- publication status;
- bibliographic verification status.

## 7. Contradiction handling

Do not hide contradicting evidence. Classify it as:

- non-comparable setting;
- weaker evidence;
- stronger evidence;
- unresolved disagreement;
- boundary condition;
- genuine contradiction.

Reflect genuine unresolved disagreement in the manuscript rather than choosing one result silently.

## 8. Claim scope discipline

Always bind claims to the population/setting actually tested.

Avoid transitions such as:

- simulation -> real-world deployment;
- one dataset -> general domain;
- few qubits -> scalable quantum advantage;
- empirical convergence -> mathematical guarantee;
- observed association -> causal mechanism;
- one benchmark -> universal superiority.

## 9. Abstract discipline

Every quantitative Abstract statement must appear in verified Results evidence. Do not include numbers copied from an intermediate experiment that is no longer the frozen result.

## 10. Conclusion discipline

Conclusion cannot introduce:

- a new claim;
- a new number;
- a new citation-dependent premise;
- a stronger scope than Results;
- an untested future guarantee.

## 11. Evidence strength vocabulary

Prefer precise wording:

- "was observed" for direct measurements;
- "is consistent with" for non-exclusive explanations;
- "supports" for scoped empirical evidence;
- "establishes" only for sufficiently strong empirical or theoretical evidence;
- "proves" only for mathematical proof;
- "suggests" for weaker patterns.

## 12. Source-of-truth conflict resolution

When source files disagree:

1. stop manuscript update;
2. identify which file is canonical;
3. reproduce the derivation if possible;
4. document the discrepancy;
5. update downstream artifacts;
6. re-run validators.

Never choose the more favorable number without a scientific reason.
