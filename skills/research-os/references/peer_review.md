# Adversarial Manuscript Review and External Peer Review

## Contents

1. Two review modes
2. Confidentiality
3. Claim map
4. Reviewer lenses
5. Citation review
6. Theory/proof review
7. Experiment/statistics review
8. Figure/table review
9. Writing review
10. Quantum review
11. Review-report structure
12. Internal release review

## 1. Two review modes

### Internal red-team mode

Attack the author's own manuscript before submission. The goal is to find rejectable weaknesses early, not to praise the draft.

### External peer-review mode

Prepare an evidence-bounded review of a manuscript the reviewer is authorized to evaluate. The goal is a precise, fair, actionable scientific assessment for the human reviewer.

Do not confuse the two modes. Internal status labels must never be copied into an external review unless they are rewritten as normal reviewer concerns.

## 2. Confidentiality

Treat unpublished manuscripts, reviews, reviewer identities, and editor communications as confidential.

Do not reveal unique unpublished claims in public search queries. Search using public citation metadata and generic technical concepts unless disclosure is explicitly authorized.

## 3. Claim map

Before reviewing details, extract central claims with manuscript locations:

- novelty claim;
- theoretical claim;
- method/mechanism claim;
- performance claim;
- generalization claim;
- robustness claim;
- efficiency/resource claim;
- practical/deployment claim;
- quantum-advantage claim when present.

For each claim record the evidence the manuscript says supports it.

A review should attack claim-evidence links, not merely list stylistic dislikes.

## 4. Reviewer lenses

Run distinct passes:

1. Problem significance and scope.
2. Literature/novelty.
3. Formal formulation and assumptions.
4. Method mechanism and technical differentiation.
5. Mathematics/proofs.
6. Data quality and leakage.
7. Experimental design and baseline fairness.
8. Statistics and uncertainty.
9. Robustness/generalization/failure cases.
10. Computational/resource cost.
11. Figures/tables/equations.
12. Citation existence and semantic support.
13. Writing, organization, and terminology.
14. Reproducibility.
15. Domain specialist pass (ML/DL/quantum/security/etc.).

## 5. Citation review

Check especially:

- novelty/absence statements;
- original source of formulas/theorems;
- dataset provenance;
- claimed SOTA/baseline status;
- factual technical statements;
- cited limitations;
- journal/preprint version relationship;
- references used to justify broad generalization.

For each suspect citation state:

- manuscript claim/location;
- cited source;
- what the source actually establishes;
- mismatch or limitation;
- correction needed.

Search for important missing closest work outside the bibliography.

## 6. Theory/proof review

For each central result check:

- statement precision;
- definitions;
- assumptions;
- quantifiers;
- dimensions/indexing;
- dependency on lemmas;
- boundary cases;
- existence/uniqueness issues;
- unsupported inequalities;
- circular reasoning;
- hidden assumptions;
- whether algorithm/code actually satisfies theorem conditions;
- whether the theorem is nontrivial and relevant.

Do not write "the proof is unclear" when a precise defect can be identified. Cite the exact step and explain what is missing. Provide a counterexample when defensible.

If the proof cannot be fully verified, say `unresolved from the provided material` rather than inventing certainty.

## 7. Experiment/statistics review

Audit:

- task and target definition;
- dataset provenance/license;
- split validity;
- leakage/confounding;
- baseline choice;
- hyperparameter budget fairness;
- number and independence of repetitions;
- statistical unit;
- metric appropriateness;
- effect size/uncertainty;
- multiple testing;
- ablations;
- negative controls;
- robustness/OOD;
- missing negative results;
- compute/resource accounting;
- reproducibility details.

Distinguish a method that is genuinely better from one that was given more information, tuning, or compute.

## 8. Figure/table review

Check whether every object:

- supports a specific claim;
- uses appropriate axes/scales;
- reports uncertainty where necessary;
- has readable labels;
- avoids visual exaggeration;
- is explained in prose;
- has a self-contained caption;
- agrees numerically with text and tables;
- can be regenerated from described data/protocol.

Check matrix normalization and color interpretation explicitly.

## 9. Writing review

Assess:

- whether the problem is clear early;
- whether the gap follows from prior work;
- whether the method can be understood without decoding marketing language;
- whether terminology is stable;
- whether equations are motivated and reused;
- whether results answer the research questions;
- whether Discussion distinguishes evidence from speculation;
- whether Conclusion overclaims;
- whether internal/report language remains;
- whether references to Figure/Table/Equation are consistent.

Do not reduce writing review to grammar correction.

## 10. Quantum review

For any quantum manuscript, apply `quantum_ai_standard.md` and explicitly test:

- access model realism;
- encoding/state-preparation cost;
- finite shots and measurement cost;
- noise/hardware regime;
- trainability/barren plateaus;
- classical frontier/dequantization;
- physical vs logical resources;
- QEC/mitigation overhead;
- scalability;
- exact meaning of advantage.

## 11. Review-report structure

A strong external review draft should normally contain:

- concise summary of what the paper attempts;
- scientifically grounded strengths;
- major concerns ordered by importance;
- minor concerns;
- questions requiring author clarification;
- citation/reference concerns;
- reproducibility concerns;
- presentation concerns when material.

Each major concern should include:

1. exact issue;
2. why it matters;
3. evidence/location;
4. what evidence or revision could resolve it.

Avoid vague statements such as "novelty is weak" or "experiments are insufficient" without technical explanation.

## 12. Internal release review

For the author's own paper, run multiple reviewer personas and a meta-review that groups overlapping concerns.

Do not predict acceptance probability or assign a fake Q1 score. The release outcome is one of:

- ready for human submission decision;
- not ready: blocking scientific issues remain;
- conditionally ready: bounded non-scientific cleanup remains.

No release state overrides unresolved central science.

## Severity calibration and anti-nitpicking rule

- Start by identifying the strongest scientifically supported contributions that should be preserved.
- Classify concerns as BLOCKING, MAJOR-NONBLOCKING, or MINOR/OPTIONAL.
- A BLOCKING label requires a concrete impact path to central validity, novelty, theory/experiment consistency, leakage/confounding, statistics, reproducibility, or a mandatory submission rule.
- Do not convert cosmetic, stylistic, local, or speculative edge-case issues into major defects. Group minor items into one concise optional-cleanup section.
- Checklist findings are hypotheses to inspect, not automatic errors.
- Do not recommend costly new evidence unless it is necessary to resolve a material concern about a core claim.
