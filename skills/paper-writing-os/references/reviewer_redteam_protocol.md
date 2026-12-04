# Pre-Submission and Revision Reviewer Red-Team Protocol

## Contents

- Claim map
- R1 Story and central claim
- R2 Novelty and closest literature
- R3 Formalization, estimand, and access model
- R4 Theory, proof, and assumptions
- R5 Algorithm, code, and reproducibility
- R6 Experiment, baseline fairness, and leakage
- R7 Statistics and evidence strength
- R8 Cost, scalability, and domain specialist
- R9 Figures, tables, equations, and writing
- R10 Venue, citations, and final reproducibility
- Meta-review, concern standard, rebuttal, and revision

## Objective

Simulate rigorous peer reviewers prior to submission to uncover defects capable of causing rejection. Reviews must stress-test claim-to-evidence links rather than dwelling on minor stylistic preferences while scientific chains remain broken.

## 1. Prepare the Claim Map

For every major claim record:

| ID | Claim | Location | Type | Direct evidence | Scope | Reviewer status |
|---|---|---|---|---|---|---|
| C1 | | | novelty/theory/method/empirical/generalization/resource | | | |

Minimum claim types to inspect:

- novelty;
- problem significance;
- theoretical guarantee;
- mechanism/method;
- empirical performance;
- generalization/transfer;
- robustness;
- uncertainty/calibration;
- cost/scalability;
- deployment/practicality;
- quantum advantage (when claimed).

Do not rely on impressionistic reviewing before completing the claim map.

---

## 2. Reviewer R1 - Story, Problem, Central Claim, and Clarity

### Questions

- Can the problem be stated in one clear sentence?
- Is the gap concrete, rather than "prior work has not combined A+B+C"?
- Do Abstract, Introduction, Contributions, and Conclusion share the same thesis?
- Is the key idea intelligible before reading equations?
- Does Figure 1 depict actual information and control flow?
- Can a non-specialist reviewer grasp the paper within the first two minutes?
- Do contributions follow one hierarchy and map to concrete verification objects?

### Reject Triggers

- competing main stories across sections;
- framework terminology obscuring the actual scientific object;
- Figure 1 acting as an undifferentiated component list instead of a pipeline;
- feature construction only becoming clear late in Results;
- Title or Abstract overclaiming relative to evidence.

### Resolution

Repair framing first; do not add experiments before the scientific story is unified.

---

## 3. Reviewer R2 - Novelty and Closest Literature

### Questions

- What are the 3-5 closest primary works?
- Does closer work exist under the same objective in an adjacent domain?
- Does the difference lie in formulation, technical object, mechanism, or guarantee, rather than naming?
- Did the search cover terminology-equivalent formulations?
- Did `first` or unresolved-gap claims survive adversarial search?
- Does Related Work directly contrast assumptions, access models, and evaluations?
- Does every citation semantically support the sentence in which it appears?

### Reject Triggers

- surveys cited in place of closest primary papers;
- novelty consisting solely of module composition;
- missing obvious adjacent-field work;
- broad absence claims without a documented search boundary;
- valid DOIs attached to papers that do not support the cited claim.

### Resolution

Rerun literature and equivalence searches. If a genuine collision exists, reposition or redesign rather than arguing through phrasing.

---

## 4. Reviewer R3 - Formalization, Estimand, and Access Model

### Questions

- What is the population or unit of analysis?
- Are inputs, outputs, domains, and ranges explicitly defined?
- Does the target isolate the intended phenomenon?
- Are conditioning events preserved?
- Are train, validation, test, and deployment access models explicit?
- Do any features rely on future or target-derived information?
- Are few-shot or few-probe adaptations mislabeled as zero-shot?
- Are constraints, penalties, and failure labels kept distinct rather than merged under one label?

### Reject Triggers

- label mixtures creating an easier shortcut;
- objective diverging from the stated task;
- ambiguous information boundaries;
- future information leakage;
- symbols failing to map to system operations.

### Resolution

Revise the formalization and estimand before editing Results prose.

---

## 5. Reviewer R4 - Theory, Proof, and Assumptions

### Questions

- Is the theorem nontrivial and relevant?
- Are quantifiers and domains exact?
- Are assumptions complete and operationally meaningful?
- Do proofs cover boundary and degenerate cases?
- Are any inequality, expectation, or limit steps unjustified?
- Do lemmas and theorems govern the exact same variable sequence?
- Are fallback, projection, clipping, or early-stop branches covered by the theorem?
- Are empirical trends presented as theorems?

### Status per Theorem

- `VERIFIED_AT_REVIEW_LEVEL`
- `LIKELY_GAP`
- `CLEAR_ERROR`
- `UNRESOLVED`
- `NOT_ENOUGH_DETAIL`

### Reject Triggers

- theorems merely restating definitions;
- proofs skipping critical algorithmic branches;
- assumptions introduced solely to force a proof through;
- guarantees failing to apply to the implemented code;
- empirical tables contradicting theoretical predictions.

### Resolution

Correct the proof, align the algorithm/code, or downgrade/remove the theorem. Never patch a proof gap with intuitive prose.

---

## 6. Reviewer R5 - Algorithm, Implementation, and Reproducibility

### Questions

- Does pseudocode match actual code?
- Are feature slots, parameter sharing, fitting groups, and hyperparameter selection reconstructible?
- Is preprocessing strictly confined within training splits?
- Are numerical safeguards documented?
- Do headline tables/figures trace back to raw/processed outputs?
- Could an independent group reproduce the core evidence?

### Reject Triggers

- equations missing fitting or sharing semantics;
- idealized algorithm differing from implementation;
- raw internal variable names leaking in place of scientific notation;
- essential details residing only in unavailable artifacts;
- figures or tables lacking provenance.

### Resolution

Make method reconstruction complete and artifacts fully traceable.

---

## 7. Reviewer R6 - Experimental Design, Baseline Fairness, and Leakage

### Questions

- Does each RQ have a direct experiment?
- What is the strongest simple same-budget baseline?
- Were closest prior baselines tuned fairly?
- Do ablations isolate one mechanism at a time?
- Does the full method genuinely improve over subsets?
- Are negative controls and failure cases included?
- What is the independent statistical unit?
- Does the group key keep original entities intact across splits?
- Is there test-set tuning, duplication, target-derived features, or privileged metadata?
- Do comparators share parity in compute, probes, shots, and data budgets?

### Reject Triggers

- weak baselines;
- baselines receiving less information or tuning budget;
- ablations removing multiple mechanisms at once;
- entity leakage across architectures or seeds;
- unequal fallback rates confounding outcomes;
- cherry-picked seeds or settings.

### Resolution

Redesign the comparison rather than cosmetics. If final test sets were already inspected prior to material redesign, treat prior runs as development evidence and seek independent confirmation where feasible.

---

## 8. Reviewer R7 - Statistics and Evidence Strength

### Questions

- Is the statistical unit valid?
- Is paired vs. unpaired structure respected?
- Are CIs and effect sizes commensurate with sample size?
- Are positive event counts and class balances sufficient?
- Does bootstrap resampling respect clusters/units?
- Are multiplicity corrections needed?
- How are missing or failed runs handled?
- Do point-estimate gaps exceed uncertainty?
- Do ratio metrics or effect sizes rest on a valid common scale?

### Reject Triggers

- treating `mean(proposed) > mean(baseline)` as sufficient;
- row-level bootstrapping over repeated dependent observations;
- tiny hardware deltas without intervals;
- ratios across differently scaled quantities advertised as invariant effect sizes;
- p-values reported without effect sizes or practical meaning.

### Resolution

Recompute using the valid unit, pairing, and uncertainty. If support vanishes, revise all downstream claims.

---

## 9. Reviewer R8 - Cost, Scalability, and Domain Specialist

### General

- How do runtime, measurement, and communication costs scale?
- Is equal-budget fairness conflated with scalability?
- Is simulator evidence presented as deployment evidence?
- Which hardware or software constraints remain unaccounted for?

### Quantum/QML

Audit encoding/state preparation, qubits/depth/two-qubit gates, parameters, shots/settings/probes, noise/mitigation/QEC, transpilation, simulator vs. hardware, classical/dequantized challengers, physical vs. logical resources, exact advantage claims, and measurement estimator scaling. Never equate accuracy gain with quantum advantage.

### ML/DL

Audit data contamination, train/val/test splits, model selection, tuning budgets, calibration when uncertainty is claimed, compute/resources, and strongest standard baselines.

### RL/MARL

Audit MDP/POMDP/Dec-POMDP specifications, train/eval seeds, environment step parity, return distributions/CIs, communication cost, safety metric separation, and absence of best-checkpoint cherry-picking.

### Systems/Control

Audit symbol-to-component mapping, communication/timing paths, fallbacks, hard safety vs. QoS constraints, end-to-end vs. compute latency, and deployment assumptions.

---

## 10. Reviewer R9 - Figures, Tables, Equations, and Writing

### Questions

- Does every visual support a claim?
- Are axes, units, normalizations, and error bars clear?
- Are captions self-contained?
- Does prose interpret visuals rather than merely repeating numbers?
- Is `Figure`/`Table`/`Equation` naming consistent with venue convention?
- Are there notation clashes?
- Are metrics and terms defined before first use?
- Are internal workflow words (`notebook`, `version`, `checkpoint`, code variables) absent?
- Are unsupported promotional claims absent?
- Are long, convoluted sentences simplified?

### Reject Triggers

- visual exaggeration;
- unreadable fonts at print size;
- method diagrams mismatched with equations/code;
- orphan equations;
- undefined symbols;
- inconsistent acronyms;
- Conclusions introducing new claims.

---

## 11. Reviewer R10 - Venue, Citations, and Final Reproducibility

### Questions

- Are the current official template and version used?
- Are page, anonymity, reference, supplement, AI, and ethics policies satisfied?
- Does every citation exist and semantically support its sentence?
- Are DOIs and metadata verified?
- Does essential evidence remain in the main paper?
- Are compilation and packaging clean?
- Is the rendered PDF free of visual defects?

### Reject Triggers

- stale venue rules;
- fabricated or mismatched references;
- unverified quartile claims;
- essential results hidden only in a supplement;
- undefined citations or cross-references;
- violated page counts or anonymity.

---

## 12. Meta-Reviewer

After individual reviewer passes, the meta-reviewer does not average scores. The meta-reviewer asks:

> What scientifically credible reason to reject remains after all current evidence is considered?

Group concerns into:

- `BLOCKING_SCIENCE`
- `MAJOR_BUT_FIXABLE`
- `PRESENTATION_OR_FORMAT`
- `RESOLVED`
- `OUT_OF_SCOPE_WITH_JUSTIFICATION`

Assign release state:

- `READY_FOR_HUMAN_SUBMISSION_DECISION`
- `CONDITIONALLY_READY`
- `NOT_READY`

Never predict acceptance probability.

---

## 13. Concern Quality Standard

Every major concern must include:

1. exact location and claim;
2. technical issue;
3. why the issue matters;
4. supporting evidence or reasoning;
5. exact evidence or revision required to resolve it.

Never write vague critiques such as "more experiments are needed" without naming the specific claim and missing experiment.

---

## 14. Pre-Submission Mock Rebuttal

Before submission, draft mock responses for all blocking concerns covering:

1. acknowledgment of the technical concern;
2. scientific resolution;
3. new evidence or revision;
4. exact manuscript location;
5. bounded conclusion after the change.

If a blocking concern cannot be answered with evidence, revise the paper before submitting.

---

## 15. When an External Reviewer Is Right

Fix the underlying issue. If valid new evidence cannot be produced within the rebuttal window:

- narrow the claim;
- remove the unsupported claim or theorem;
- state the limitation explicitly;
- do not argue rhetorically.

## 16. When an External Reviewer Misunderstands

If the misunderstanding was reasonable given the original wording, improve manuscript clarity anyway. Answer using exact equations, tables, and protocol evidence while making the prose unambiguous.

## 17. After Revision

Rerun:

- claim-evidence audit;
- citation semantic audit;
- theorem-algorithm-code audit;
- experiment and statistics audit;
- figure/table consistency audit;
- LaTeX/cross-reference/build audit;
- text red-flag scan.

A response letter must never claim a manuscript revision was made if the manuscript itself was not updated.

## REVIEW-SEVERITY CALIBRATION (MANDATORY)

- The goal of review is to uncover scientific risks capable of invalidating or materially weakening conclusions, not to maximize fault counts.
- Before escalating any concern to a blocker, identify the explicit causal path to a central claim, novelty boundary, theory-method-experiment consistency, leakage/confounding, statistical validity, reproducibility, or a mandatory submission requirement.
- Mandatory classification: `BLOCKING`, `MAJOR-NONBLOCKING`, or `MINOR/OPTIONAL`.
- Group minor/cosmetic issues briefly at the end as optional cleanup so they do not obscure core scientific value.
- A checklist warning is not automatically a defect; verify evidence before asserting a flaw.
- Always state the strong contributions and sound evidence that should be preserved before listing concerns.
- Assign `NOT_READY` only when at least one `BLOCKING` concern is clearly established.
- Do not demand costly new experiments unless the unresolved concern is material to a core claim.
