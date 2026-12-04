# Adversarial Scientific Peer Review Protocol


## Contents

- Purpose
- 1. Confidentiality and authorization
- 2. Review preparation
- 3. Claim map
- 4. Novelty review
- 5. Citation review
- 6. Formalization review
- 7. Proof review
- 8. Algorithm/code-method review
- 9. Data review
- 10. Experimental review
- 11. Statistical review
- 12. Figure/table review
- 13. Writing/logic review
- 14. Reproducibility review
- 15. Quantum-specific review
- 16. Concern quality standard
- 17. Review report structure
- 18. Revision/rebuttal audit

## Purpose

Use this mode when reviewing an authorized manuscript, preprint, proposal, or revision. The task is evidence-bounded technical review, not generic summarization or stylistic proofreading.

## 1. Confidentiality and authorization

Treat unpublished material as confidential. Do not expose manuscript text in public searches. Search only generic technical claims, cited work, or bibliographic metadata when needed.

## 1A. Top-conference and Area-Chair-style judgment

For a top-conference target, load `references/top_conference_decision_quality.md`. Use the current official venue/year/track rubric, identify the intended contribution type, and independently assess originality, significance, soundness and clarity. Write the strongest case *for* acceptance before raising concerns. For each central objection, state the causal path to the claim and what evidence would alter the evaluation. When reviewer scores conflict, analyze the evidence behind the disagreement; never average scores or count simulated reviewers. Keep `scientifically credible`, `competitive for venue` and `high-impact potential` separate; all are conditional and no mock review predicts an editorial decision.

## 2. Review preparation

Extract:

- target venue and review form;
- manuscript structure;
- central problem;
- claimed gap;
- claimed contributions;
- main theorems;
- main experiments;
- main figures/tables;
- conclusion claims.

Build a claim map before writing the review.

## 3. Claim map

For every major claim record:

- claim text;
- location;
- claim type;
- supporting equation/theorem/experiment/citation;
- reviewer verification status;
- scope mismatch if any.

## 4. Novelty review

Search current prior art when substantive novelty is at issue. Compare the paper against nearest works at the level of formulation, object, objective, update, access model, theorem, and evaluation.

Do not write "novelty is weak" without identifying the overlap.

A strong concern states:

- nearest work;
- exact overlapping mechanism;
- claimed difference;
- why the difference may or may not be substantive;
- evidence/authors' clarification needed.

## 5. Citation review

For important citations verify:

- source exists;
- metadata is correct;
- source supports the sentence;
- source is primary where appropriate;
- cited result is not overstated;
- closer omitted work is not obviously missing.

Pay special attention to "first", "state of the art", "guarantees", foundational definitions, dataset claims, and theorem attribution.

## 6. Formalization review

Check:

- variables defined before use;
- domain/range/dimension;
- assumptions explicit;
- objective matches described task;
- constraints complete;
- access model realistic;
- notation consistent.

## 7. Proof review

For each central theorem classify:

- VERIFIED_AT_REVIEW_LEVEL;
- LIKELY_GAP;
- CLEAR_ERROR;
- UNRESOLVED;
- NOT_ENOUGH_DETAIL.

Inspect:

- quantifiers;
- branch coverage;
- hidden assumptions;
- index consistency;
- inequality direction;
- expectation/limit/derivative interchanges;
- existence/uniqueness;
- degenerate cases;
- theorem-to-algorithm consistency.

Do not say "the proof looks reasonable" if the critical steps were not checked.

## 8. Algorithm/code-method review

If code or pseudocode is available, compare:

- update rule;
- clipping/projection;
- stopping;
- fallback;
- preprocessing;
- stochastic estimator;
- hyperparameters that alter method behavior.

A theorem about an ideal algorithm may not justify the implemented variant.

## 9. Data review

Check:

- source/provenance;
- license/appropriateness when relevant;
- labels;
- split;
- duplicates;
- leakage;
- temporal/entity overlap;
- population representativeness;
- preprocessing scope;
- class counts.

## 10. Experimental review

Check:

- RQ-to-experiment mapping;
- strong/closest baseline;
- tuning fairness;
- compute fairness;
- statistical unit;
- seeds/repetitions;
- ablations;
- negative controls;
- robustness/OOD;
- cost/scalability;
- failure cases;
- reproducibility.

## 11. Statistical review

Check:

- correct unit;
- paired/unpaired structure;
- intervals;
- effect sizes;
- test assumptions;
- multiplicity;
- failed/missing runs;
- test-set selection/tuning;
- practical significance.

## 12. Figure/table review

Check:

- readable at final size;
- axes/units;
- uncertainty definition;
- misleading scales;
- normalization;
- source consistency;
- captions;
- whether prose interprets rather than repeats;
- whether visuals support the stated claim.

## 13. Writing/logic review

Ask:

- can the problem/gap/method be stated accurately after one read?
- do contributions match evidence?
- is Related Work technically positioned?
- are equations explained?
- are limitations concrete?
- does Conclusion stay within evidence?
- are terms consistent?

Do not focus on grammar while ignoring scientific incoherence.

## 14. Reproducibility review

Assess whether a competent group could reproduce the core evidence from the described data, code, hyperparameters, seeds, hardware, and protocol.

Distinguish unavailable artifact from incomplete method description.

## 15. Quantum-specific review

Additionally check:

- classical vs quantum-native input;
- data loading/state preparation;
- qubits/depth/gates/shots;
- finite-shot gradients;
- noise;
- mitigation/QEC;
- simulator vs hardware;
- physical vs logical resources;
- classical/dequantized comparator;
- exact advantage type;
- end-to-end resource accounting.

## 16. Concern quality standard

Every major concern should contain:

1. location/claim;
2. technical issue;
3. why it matters;
4. evidence or reasoning;
5. what clarification/experiment/proof/revision would resolve it.

Avoid vague remarks such as "more experiments are needed" without specifying which claim lacks which evidence.

## 17. Review report structure

Use:

- Summary of contribution as understood;
- Major strengths;
- Major concerns M1, M2, ...;
- Minor concerns;
- Questions for authors;
- Reproducibility assessment;
- Citation/reference concerns;
- Presentation/writing concerns;
- Evidence required for a convincing revision.

Map to the venue's official form when available.

## 18. Revision/rebuttal audit

When reviewing a revision, map each prior concern to:

- author response;
- manuscript change;
- evidence added;
- whether the concern is resolved, partially resolved, or unresolved.

Do not accept a rhetorical response when the original concern required evidence.

## Severity calibration and anti-nitpicking rule

- Start by identifying the strongest scientifically supported contributions that should be preserved.
- Classify concerns as BLOCKING, MAJOR-NONBLOCKING, or MINOR/OPTIONAL.
- A BLOCKING label requires a concrete impact path to central validity, novelty, theory/experiment consistency, leakage/confounding, statistics, reproducibility, or a mandatory submission rule.
- Do not convert cosmetic, stylistic, local, or speculative edge-case issues into major defects. Group minor items into one concise optional-cleanup section.
- Checklist findings are hypotheses to inspect, not automatic errors.
- Do not recommend costly new evidence unless it is necessary to resolve a material concern about a core claim.
