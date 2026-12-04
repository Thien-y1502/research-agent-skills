# Top Conference Scientific Value and Decision Quality (2026 snapshot)

## Contents
1. Authority and required provenance
2. Acceptance bar versus breakthrough potential
3. Contribution-type-aware standards
4. Technical contribution forensics
5. Decisive evidence contract
6. Borderline reviewer and Area Chair reasoning
7. Decision-change triage and rebuttal planning
8. Operational gates and output contract
9. Domain-specific examples and anti-patterns
10. Official source register

## 1. Authority and required provenance

This is an OPERATIONAL RESEARCH PROTOCOL, not the official policy of any conference. Apply it to idea design, readiness review, manuscript revision, top-conference rejection analysis and rebuttal. Recheck the CURRENT official venue/year/track rules and submission policies for each project; this document captures official 2026 guidance checked on 2026-11-17. Do not transpose a scoring scale between venues or treat a paper ranking percentile as a fixed acceptance threshold.

Separate three evidence sources:
- `OFFICIAL_VENUE_POLICY`: the current venue's own instructions and rubric (include exact URL, year and track).
- `EXTERNAL_EDITORIAL_REVIEW`: identifiable actual reviewer/meta-review language supplied by the author; preserve reviewer IDs, confidence, dates and provenance where available.
- `INTERNAL_OR_AI_SIMULATION`: generated red-team reasoning, never an actual reviewer/AC decision or a calibrated acceptance forecast.

Keep these separate from `AUTHOR_RESPONSE`, `AUTHOR_CLAIM`, `VERIFIED_RAW_RESULT`, and `INDEPENDENT_VERIFICATION`. A candidate paper is never "accepted", "safe for acceptance", or "top 22%" based on simulated reviews.

## 2. Acceptance bar versus breakthrough potential

Do not equate a top-conference acceptance bar with mandatory revolutionary novelty. Evaluate independently:

1. **Scientific soundness**: correct assumptions, proofs if claimed, method and credible evidence.
2. **Originality**: a substantive, well-positioned new understanding, object, algorithm, analysis, framing, measure or informative combination.
3. **Significance**: why a target community, even a focused subcommunity, can use, build on, or learn from the contribution.
4. **Presentation/reproducibility**: enough clarity and detail to inspect the work and repeat core procedures where relevant.

Classify three distinct judgments, each backed by findings:
- `SCIENTIFICALLY_CREDIBLE`: the scoped scientific conclusion survives available checks; identify unverified areas.
- `VENUE_COMPETITIVE`: the verified contribution seems valuable for the named venue/track under its latest published guidance; not a probability.
- `HIGH_IMPACT_POTENTIAL`: unusually reusable theory, principle, failure mode, benchmark, efficiency, capabilities or new research direction, with a mechanism and bounded evidence; not required for acceptance.

Never use raw SOTA improvements, theorem count, model complexity, reference count, mock-reviewer count or an arbitrary total score as surrogates for these judgments. A modest result can be significant under meaningful real-world constraints; an ambitious theory remains invalid if proof fails. Venue fit is not the same as quality.

## 3. Contribution-type-aware standards

First identify the actual track and contribution type; never demand all evidence types simultaneously.

| Type | Central added knowledge | Decisive evidence | Invalid generic requirement |
| --- | --- | --- | --- |
| General/new method | Distinguishable mechanism, capability or design principle | Closest competitor, fair ablations, cost/robustness where claimed | Mandatory large SOTA gain |
| Theory | Nontrivial bound, abstraction, proof technique, assumption relaxation, impossibility or problem progress | Valid full proof, quantified assumptions, nearest theorems, boundary cases | Mandatory empirical benchmark |
| Use-inspired | Real use-case requirement changes framing, method, metrics or constraints; domain insights | Representative task, meaningful operational measures, domain and non-ML challengers | Must invent a wholly new backbone |
| Concept & Feasibility | Highly original, high-upside new framing beyond a single study | Rigorous support of a carefully bounded feasibility proposition | Weak speculation presented as full validated solution |
| Negative results | Surprising, generalizable failure or impossibility that changes understanding | Alternative explanations controlled, deeper analysis, proof or careful falsification | One failed run counts as discovery |
| Evaluation/benchmark | Reliable measurement or previously hidden property that changes evaluation or understanding | Data provenance, annotation/metric validity, leakage controls, representative stress and actionable insight | Simply adding dataset size is enough |

Source of venue-specific distinctions: NeurIPS 2026 Reviewer Guidelines and Main Track Handbook. Other venues may use different tracks and definitions. Do not infer category from a buzzword.

## 4. Technical contribution forensics

For each central contribution complete the chain:

`Important question -> documented prior limitation -> technical obstruction -> proposed scientific object or empirical insight -> distinguishing prediction/property -> disconfirming test -> bounded conclusion`.

Ask nine adversarial questions before endorsing:

1. **Counterfactual relevance**: what remains scientifically important if all reported headline metric gains disappear?
2. **Closest work**: what is the strongest paper that may already accomplish the same thing? Compare mathematical objects, inputs, information access, assumptions, updates, objective and cost.
3. **Equivalence**: could a reparameterization, standard operator, method from another field, or simpler classical model reproduce the claimed result?
4. **Mechanism**: which conditional property changes because of the new component rather than training budget, data, capacity, preprocessing or selection?
5. **Necessity/role**: what does each allegedly new element contribute? An element may matter for cost, robustness or formal guarantee even if removing it does not alter accuracy.
6. **Scope and assumptions**: which settings are actually covered, and what breaks if the assumptions fail?
7. **Technical nontriviality**: would a competent specialist regard the key result as an immediate restatement of a definition, or as useful new knowledge?
8. **Transferable value**: what could another group cite, reuse, test or develop without adopting the authors' exact entire system?
9. **Alternative explanation**: what is the simplest plausible comparator or confounder, and which observation would rule it out?

Produce a paragraph that can be written without promotional adjectives: `Prior work [X] solves [task] under [conditions] but does not establish [specific property]. The proposed [object/experiment] changes [mechanism or knowledge] and is supported by [specific evidence] under [conditions].` If that paragraph cannot be supported, designate novelty as `UNRESOLVED` or `REDESIGN`, not PASS.

Avoid a universal prejudice against combinations: official 2026 ICML/NeurIPS guidance allows original combinations and novel empirical insights when these are reasoned and valuable. The failure mode is *undifferentiated module stacking*, not combination per se.

## 5. Decisive evidence contract

Before expensive execution, map every central claim to:
- a rival explanation or closest baseline;
- a falsifiable expected pattern;
- a decisive proof/experiment/analysis, with relevant sample unit and uncertainty;
- exact failure/negative control and resource conditions;
- which claims remain valid if no improvement is observed;
- an artifact/figure/table with traceable evidence, planned before test evaluation.

A main-effect difference does not automatically establish mechanism, causality, robust generalization, safety, end-to-end efficiency or quantum advantage. For ML, check leakage, model capacity, training/tuning budgets, independent units, negative results and uncertainty. For quantum, check data-loading/state preparation, circuits, shots, depth, noise and classical/dequantized challengers, with the actual resource model. For theory, check novelty and validity, assumptions, counterexamples and algorithm alignment; experiments are optional unless the theory makes empirical claims requiring them.

Use a claim-to-evidence matrix and preserve `OBSERVED`, `PROVEN`, `SUPPORTED`, `PARTIALLY_SUPPORTED`, `UNVERIFIED` distinctions. Do not manufacture observations or substitute simulated data for measurements.

## 6. Borderline reviewer and Area Chair reasoning

The author-supplied score or rank is diagnostic context, never a scientific verdict. Preserve actual score definitions per venue; for illustration only, ICML 2026 overall 1-6 distinguishes Weak Reject (3) and Weak Accept (4). Do not infer that another conference uses the same scale.

A borderline synthesis must record:
- strongest substantiated contribution and its supporting evidence;
- each reviewer's recommendation, confidence, **actual technical concern** and verification status;
- whether reviewers disagree about factual premises, novelty value, or merely preferred presentation;
- whether an objection is independently corroborated and affects the central conclusion;
- what evidence would change the reviewer's or AC's evaluation;
- what remains if the strongest concern is correct;
- venue-specific significance and contribution-type fit.

Do NOT average recommendation scores or count mock reviewers as if they were independent evidence. One verified fatal mathematical or novelty defect can outweigh several positive numeric reviews. Conversely, one unsupported objection should not automatically overrule strong, verifiable work. Make a reasoned conditional meta-review, not an acceptance prediction.

Separate `BLOCKING`, `MAJOR_NONBLOCKING` and `MINOR_OPTIONAL`. A concern is blocking only when there is a **credible causal path** from the defect to invalidity of a central claim, scientific contribution, or hard venue requirement. A vague wish for more datasets, baselines, proofs or new modules is not automatically blocking. Apply the counterfactual: if an issue remains unfixed, does the core conclusion, novelty or venue relevance materially change?

## 7. Decision-change triage and rebuttal planning

Translate each serious objection into the following decision record:

| Field | Required content |
| --- | --- |
| `claim_affected` | Exact proposition whose credibility changes |
| `concern_and_location` | What reviewer said or what audit observed; cite source/location |
| `causal_impact` | How this concern could invalidate novelty, proof, empirical inference or significance |
| `evidence_status` | Actually inspected / unknown / unrun; never treat unrun as PASS |
| `decision_changer` | Specific proof, control, source comparison, reanalysis or bounded rewrite that would resolve the concern |
| `smallest_sufficient_action` | Narrowest scientifically adequate fix |
| `counterfactual_if_unfixed` | What statement becomes unpublishable/needs narrowing if unfixed |
| `resolution` | OPEN / RESOLVED / PARTIAL / CLAIM_NARROWED / NOT_TESTED |

When an actual reject/review package is submitted, reconstruct chronological external reviews before diagnosing common causes. Cluster by *causal reason*, not textual similarity. Distinguish a true scientific flaw from a reviewer's misunderstanding or unsupported preference. Rank fixes by impact on the decision, scientific necessity, feasibility, and validity under frozen data, not by number of comments.

Rebuttal is for evidence and clarification, not untested promises. For frozen experiments, prefer faithful text/reanalysis/claim narrowing; never propose silently changing empirical evidence. A later test informed by examined test data must be treated as exploratory until properly confirmed.

## 8. Operational gates and output contract

Apply gate sequence (choose the stage appropriate to the request):

- **G1 Problem**: important precise RQ and target audience; else `REDESIGN/RESCOPE`.
- **G2 Prior-art**: closest 3-5 primary works and equivalence attack; else `UNRESOLVED`.
- **G3 Mechanism**: genuine technical object, learned insight or problem reformulation and a disconfirming test; else `REDESIGN`.
- **G4 Theory**: verify if theory is claimed; else `NOT_TESTED`, no unconditional theorem claim.
- **G5 Evidence plan**: fair comparison and role-specific experiments/proofs and statistics; else `IN_PROGRESS`.
- **G6 Observed evidence**: direct raw results, code, figures and claims reconciled; else `NOT_TESTED` or `USER_EXECUTION_REQUIRED`.
- **G7 Adversarial decision review**: no unresolved material blocker; show strongest objection, strongest strength, and any remaining uncertainty.
- **G8 Venue submission**: verified track/year/ethics/format/policy, artifact level, final human judgment.

Outputs for an IDEA task: one-sentence RQ and significance, nearest comparable work, main obstruction, technical object, predicted discriminating behavior, killer alternative, decisive test, kill/pivot condition and bounded novelty status.

Outputs for REVIEW/READINESS task: strength-first summary; four criterion judgments (originality, significance, soundness, clarity); contribution-type fit; evidence/uncertainty table; top 1-3 **decision-changing** concerns with smallest sufficient remedy; `SCIENTIFICALLY_CREDIBLE`, `VENUE_COMPETITIVE`, `HIGH_IMPACT_POTENTIAL` separately with supported/unresolved labels; optional score only using current venue scale and with source; no guaranteed accept or fabricated probability.

Outputs for REJECTION task: verified editorial review provenance; contrast of actual reviewers and AC; decision-changing root-cause matrix; whether each correction is explanatory, analysis-only, new experiment, scientific redesign or claim narrowing; ranked resubmission plan; no invented external decision.

Use `assets/top_conf_gate_record.template.json` to record gate status and decision-change concerns. The template and structural validator check completeness only, never certify scientific soundness.

## 9. Domain-specific examples and anti-patterns

**Quantum-classical small-object detection (hypothetical, not an observed result):** Adding a variational quantum layer to YOLO and showing AP gains is not by itself a causal explanation or quantum advantage. Compare with a competent classical transform of similar role, information and budget; ablate encoding and circuit separately; use grouped train/test splits for related frames/scenes where applicable; report AP on the relevant target definition and resource costs. A positive result establishes only the bounded comparison measured, unless stronger claims are supported.

**Operator/theory (hypothetical):** A new symbol or bilinear form does not prove a new representation class. Check reparameterization, closest equivalent operator, domain/quantifier coverage and whether the theorem has a distinguishable consequence. A correct impossibility result may be more valuable than an incremental empirical gain.

**Anti-patterns:** giant ensemble without ablation; `first` unsupported by terminology search; decorative theorems; comparing an expensive new model with intentionally under-tuned baselines; quantum simulation accuracy declared quantum advantage; publication-readiness inferred from LaTeX compilation; reviewer count or confidence used as voting; a minor presentation flaw promoted to fatal scientific concern.

## 10. Official source register

Official primary sources inspected on 2026-11-17; these are **policy snapshots**, not citations proving the scientific content of a paper. Refresh at each submission:

- ICML 2026 Reviewer Instructions: https://icml.cc/Conferences/2026/ReviewerInstructions (four axes; score definitions; decision-changing questions; independent quality and significance).
- ICML 2026 Area Chair Instructions: https://icml.cc/Conferences/2026/AreaChairInstructions (reasoned synthesis, non-arithmetic decisions, justified rejection concerns).
- NeurIPS 2026 Reviewer Guidelines: https://neurips.cc/Conferences/2026/ReviewerGuidelines (Quality, Clarity, Significance, Originality; type-aware evidence including no mandatory experiments for Theory).
- NeurIPS 2026 Main Track Handbook: https://neurips.cc/Conferences/2026/MainTrackHandbook (contribution types, checklist and current policy restrictions).
- ICLR 2026 Reviewer Guide: https://iclr.cc/Conferences/2026/ReviewerGuide (question, motivation/literature, supporting evidence, significance; not necessarily SOTA).

Do not assume award-winning examples, prior AI-generated reviews, or selected public papers establish an acceptance algorithm. Use exemplars only as examples of mechanisms and evidence, never as a numeric acceptance standard.
