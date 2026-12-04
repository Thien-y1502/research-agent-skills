# Manuscript Architecture and Scientific Logic

## Contents

1. Article identity
2. Argument graph
3. Section contracts
4. Cross-section traceability
5. Claim freeze
6. Page-budget discipline
7. Appendix and Supplementary Material policy

## 1. Article identity

Write a scientific article, not a laboratory report, project report, notebook narrative, progress note, or implementation diary.

The manuscript must discuss the scientific problem, method, theory, evidence, and implications. It must not discuss internal workflow, validation gates, notebook versions, packages, handoffs, checkpoint mechanics, or how the assistant produced the paper.

## 2. Argument graph

Before drafting prose, create an internal graph:

`Problem -> importance -> prior capability -> precise limitation -> technical obstruction -> new insight -> formulation -> method -> theory -> experiment -> evidence -> bounded conclusion`.

Every central contribution must have a trace through that graph. If the chain breaks, repair the science before polishing prose.

## 3. Section contracts

### Title

Treat the title as a claim. Avoid words such as universal, optimal, guaranteed, practical quantum advantage, real-world, robust, or superior unless the evidence directly supports the scope.

### Abstract

Use a compact scientific chain:

- problem;
- precise gap;
- method/technical idea;
- evaluation setting;
- strongest evidence-backed quantitative result when available;
- bounded implication.

Avoid citation unless the venue requires it. Avoid marketing adjectives and module-name overload.

### Introduction

Develop:

1. concrete scientific problem;
2. why the problem matters technically;
3. what existing method families can do;
4. the exact unresolved limitation;
5. why that limitation matters;
6. the proposed technical insight at concept level;
7. evidence preview;
8. concise contributions.

Do not start with generic trend statements such as "AI has attracted increasing attention" or "quantum computing is rapidly developing" unless they are directly needed and specifically evidenced.

### Related Work

Synthesize by technical axes, not by paper-by-paper chronology. Useful axes include representation, information access, optimization, assumptions, robustness, complexity, data regime, and resources.

Each family should establish what is known, what limitation remains, and why that limitation matters to the present problem.

### Problem Formulation

Introduce notation in order of use. Define symbols before use. Avoid large symbol tables unless they materially improve readability.

State assumptions explicitly and distinguish inherited problem assumptions from new method assumptions.

### Method

Write in `why -> what -> how` order.

For each component explain:

- technical need;
- input;
- transformation/mechanism;
- output;
- connection to equations/algorithm;
- expected property;
- experiment or theorem that tests the property.

Do not expose code variables or notebook organization.

### Theory

Only include meaningful theory. Connect each theoretical result to method design and, where applicable, empirical diagnostics. Do not present obvious construction properties as central theorems.

### Experimental Design

Describe datasets, splits, baselines, implementation settings, tuning fairness, statistical unit, repetitions, uncertainty, metrics, ablations, robustness, and compute/resource accounting in scientific terms.

Do not mention cells, notebook stages, Drive, checkpointing, package names, or internal validators.

### Results

Organize around research questions or scientific hypotheses.

For each result block:

`question -> observation -> quantitative evidence -> uncertainty/statistics -> mechanism interpretation -> boundary`.

Do not narrate every number in a table.

### Discussion

Separate:

- what the data establish;
- plausible mechanism interpretation;
- unresolved alternative explanation;
- where the method works;
- where it fails;
- scientific and computational tradeoffs;
- generalization boundaries.

### Limitations

State concrete validity boundaries: assumptions, data/population, hardware, scale, measurement, external validity, computational cost, and untested settings. Avoid generic future-work filler.

### Conclusion

Do not introduce new evidence or claims. Summarize only what the paper established within its scope.

## 4. Cross-section traceability

For every main claim establish:

`Introduction claim -> Method/Theory object -> Experiment -> Result -> Discussion -> Conclusion`.

A contribution listed in the Introduction that has no direct result is a defect. A strong result never positioned in the Introduction may indicate a missing contribution or scope inconsistency.

Maintain an internal artifact/claim map during drafting, but do not expose internal labels such as PASS/FAIL in the manuscript.

## 5. Claim freeze

Before drafting the final Abstract, Introduction contributions, and Conclusion, validate the claim ledger.

Only `PROVEN` or appropriately scoped `SUPPORTED` claims may be stated strongly. `PARTIALLY_SUPPORTED` claims must be narrowed. `HYPOTHESIZED`, `UNVERIFIED`, or `UNRESOLVED` items must not be written as established findings.

## 6. Page-budget discipline

The page limit is project-specific and determined by the target venue's official guidelines or author instructions. Never assume a generic page count.

When space is tight:

- remove redundancy;
- compress repeated explanations;
- merge overlapping figures/tables;
- prioritize main claim evidence;
- tighten notation;
- narrow scope if necessary.

Do not preserve an overbroad claim by hiding essential evidence outside the paper.

## 7. Appendix and Supplementary Material policy

Follow the target venue's official guidelines and explicit author instructions regarding Appendices and Supplementary Material.

All evidence essential to evaluate the core paper must appear in the main article. When the venue permits an Appendix or Supplementary Material, use it for supporting proofs, extended tables, reproducibility details, or secondary analyses rather than omitting core comparisons from the main text.
