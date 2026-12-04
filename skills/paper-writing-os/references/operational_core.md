# Operational Core: Research-First Manuscript Writing and Review Protocol

## Contents

- 0. Authority and conflict order
- 1-3. Scientific principles, research-first workflow, and 16 core rules
- 4. Twelve mandatory manuscript integrity gates
- 5-9. Formalization, theory, experiments, statistics, and scaling
- 10-14. Manuscript architecture, style, figures/tables, references, and LaTeX
- 15-19. Reviewer simulation, release states, rebuttal, and final gates

**Goal:** Provide a unified, evidence-first operational protocol for researching, writing, auditing, reviewing, rebutting, and packaging manuscripts for top conferences and peer-reviewed journals with high scientific accuracy and minimal preventable errors.

**Manuscript language:** Natural academic English (unless the target venue specifies otherwise).

---

## 0. Authority and Conflict Order

Apply rules in this order when conflicts arise:

1. **Scientific integrity and verifiability.** Never fabricate data, theorems, citations, DOIs, results, or experiment executions.
2. **Explicit author/user instructions for the active project.**
3. **Current official venue, track, and template requirements.** The venue governs page limits, anonymity, bibliography format, layout, supplements, ethics, and AI disclosures.
4. **Research OS discipline** (`research-os` or `research-os-core`, if installed): research-first execution, novelty falsification, theory-code consistency, experiment freeze, claim freeze, and adversarial review.
5. **This operational protocol.**
6. **General academic convention.**

Examples:

- If a venue requires IEEE format, follow IEEE format rather than a generic external bibliography convention.
- Follow the active venue policy and explicit author decisions on whether an Appendix or Supplement is permitted, while keeping essential problem, method, and core result evidence in the main manuscript.
- Maintain one consistent cross-reference style (`Figure` or `Fig.`, `Equation` or `Eq.`, `Table` or `Tab.`) within the manuscript aligned with the target venue.

---

## 1. Supreme Scientific Objective

A strong paper is not the paper with the most theorems, modules, figures, or metrics. A strong paper closes **one defensible logical chain**:

`Problem Gap -> Technical Obstruction -> Technical Object -> Method -> Guarantee/Testable Property -> Experiment -> Bounded Conclusion`

If any link is missing or inconsistent, the paper is not ready.

### 1.1. One Central Question

The entire manuscript addresses one central scientific question. Abstract, Introduction, Contributions, Method, Results, Discussion, and Conclusion must answer that same question at compatible levels of specificity.

Do not allow competing main stories across sections (for example, an Abstract claiming a general framework, an Introduction emphasizing a narrow predictor, and Contributions elevating a separate side theorem as the main thesis).

Organize the narrative hierarchy as:

`Problem -> why prior representation/methods are insufficient -> method -> direct evidence -> boundary`.

### 1.2. Claim-Evidence Discipline

Every substantive claim requires direct evidence:

- a theorem or proposition with a checked proof;
- a controlled experiment;
- a figure or table traceable to verified source data;
- a verified primary citation;
- a counterexample or negative control;
- cost and resource analysis whenever practicality or scalability is claimed.

Do not use a single aggregate score (such as one AUROC value) to claim calibration, causal explanation, robustness, scalability, and deployment readiness simultaneously.

Do not credit a full framework using results obtained solely by a narrower submodule unless the full method is separately demonstrated.

---

## 2. Mandatory Research-First Workflow

- **Phase 0 - Intake and source audit:** Read the official template/guidelines, active LaTeX sources, code/scripts, raw and processed results, tables, figures, configs, seeds, logs, previous reviews, and required references before writing. Never write numbers from memory when result files exist.
- **Phase 1 - Problem forensics:** Separate the surface idea, real scientific problem, technical obstruction, intended claim, broader opportunity, hidden assumptions, and possible trivializations. If the problem is weak or merely cosmetic repackaging, redesign or rescope rather than forcing a manuscript.
- **Phase 2 - Literature landscape:** Build a foundations map, recent frontier coverage, terminology-equivalence map, closest-work matrix, negative-evidence search, and backward/forward citation chain. Include flagship conferences alongside journals whenever they represent the closest primary technical work.
- **Phase 3 - Novelty falsification:** Dissect at least 3-5 closest primary works (expanding toward 20-40 nearest works for high-stakes or fragmented topics). Compare formulation, assumptions, access model, representation, objective, update/mechanism, guarantees, resource model, evaluation, and limitations. Never state `PROVEN_NOVEL`; novelty survives a documented search boundary.
- **Phase 4 - Freeze RQs and formal problem:** Define input/output, population/system, independent statistical unit, variables/observables, randomness, access model, target/estimand, constraints, objective, resource model, and evaluation horizon/severity.
- **Phase 5 - Method and theory:** Ground method design in `technical obstruction -> technical object -> mechanism -> algorithmic consequence -> testable property`. Reject decorative math or theorem padding.
- **Phase 6 - Domain-specific checks:** Apply domain checks (AI/ML, RL/MARL, Quantum/QML, systems/control, security) as appropriate. Never equate accuracy gain with quantum advantage or correlation with causality.
- **Phase 7 - Data, leakage, and baseline design:** Audit data provenance, license, population, labels, duplicates, preprocessing, splits, leakage, entity overlap, statistical unit, shift, and bias. Ensure fair parity across baselines in information, data, tuning opportunity, compute, model calls, probes/shots, and test protocol.
- **Phase 8 - Freeze experiment contract:** Lock RQs, falsifiers, dataset splits, estimand, independent unit, baselines, budgets, metrics, seeds/repetitions, uncertainty/statistical tests, ablations, negative controls, robustness tests, cost accounting, and success/failure criteria before final test evidence. `mean(proposed) > mean(baseline)` alone is insufficient.
- **Phase 9 - Execute or retrieve evidence:** Never report an experiment as executed when only scripts were written. External hardware or remote cluster runs remain `USER_EXECUTION_REQUIRED` / `NOT_TESTED` until actual outputs are returned and verified.
- **Phase 10 - Result forensics:** Audit missing runs, NaNs, failed seeds, baseline parity, statistics, cost, RQ answers, and claim support. If final-test evidence was inspected and used to redesign the method, treat that split as development evidence and seek independent confirmation where feasible.
- **Phase 11 - Claim freeze:** Do not draft strong prose while core claims remain `HYPOTHESIZED`, `UNVERIFIED`, or `UNRESOLVED`.
- **Phase 12 - Venue architecture:** Verify current official venue rules, track requirements, and page limits; never guess limits from memory.
- **Phase 13 - Manuscript drafting:** Write a scientific article, not a workflow progress report.
- **Phase 14 - Figures and tables:** Every visual must answer a scientific question and trace to verified provenance.
- **Phase 15 - Citation audit:** Verify both bibliographic identity and semantic support for the cited sentence, not merely BibTeX syntax.
- **Phase 16 - LaTeX and package verification:** Compile, visually inspect the rendered PDF, and verify cross-references, citations, page count, anonymity, figures, and package cleanliness.
- **Phase 17 - Multi-reviewer red team:** Run specialized reviewer lenses and a meta-reviewer check before submission.
- **Phase 18 - Revision and rebuttal:** Resolve concerns via evidence, proof, experiment, clarification, or claim reduction rather than rhetoric.

---

## 3. Sixteen Core Research and Writing Rules

1. Reconstruct the scientific problem before accepting initial framing.
2. Search foundations, recent frontier, and closest technical work before making novelty claims.
3. Attempt to falsify novelty via terminology, historical, mathematical, objective, update, representation, and cross-domain equivalence searches.
4. Permit `REDESIGN`, `RESCOPE`, `MERGE`, `DROP`, parity outcomes, and negative results.
5. Ground novel methods in `obstruction -> object -> mechanism -> algorithmic consequence`.
6. Remove decorative mathematics.
7. Maintain mutual consistency across theory, pseudocode, code, experiments, figures, tables, and claims.
8. Freeze experimental design before final test evidence.
9. Prohibit test-set tuning, seed cherry-picking, selective metric removal, and budget asymmetry.
10. Never report unexecuted experiments as run.
11. Audit returned evidence before drafting Results prose.
12. Freeze claims before writing strong conclusions.
13. Ensure the manuscript reads as a scientific article, never an internal workflow log.
14. Use authoritative primary references that semantically support their assigned claims.
15. Preserve material negative results and boundary cases.
16. Fail closed: missing evidence, parser/runtime failure, or unresolved contradiction is never `PASS`.

---

## 4. Twelve Mandatory Manuscript Integrity Gates

- **G1. One central claim:** Abstract, Introduction, Contributions, Results, and Conclusion align on the same goal, method, and claim specificity.
- **G2. Claim-evidence attribution:** Headline performance of a submodule or downstream stage does not automatically establish the full framework.
- **G3. Strong simple baseline:** Always test the simplest plausible heuristic with the same information budget. If a simple score or slope approaches the complex method, report and quantify the incremental gain.
- **G4. Target/estimand validity:** Target definitions must isolate the intended phenomenon. If induced failure is only meaningful on clean-correct inputs, report conditional analysis or justify broader mixtures explicitly.
- **G5. Independent-unit split:** Stating "grouped split" is insufficient. Specify the exact group key and keep every original entity intact across derived rows/architectures/seeds when claiming unseen-unit generalization.
- **G6. Information boundary:** Explicitly separate training, calibration, validation, and deployment/test information, permitted probes, forbidden future signals, and adaptation/refitting rules.
- **G7. Ablation attribution:** When proposing `A+B+C+D`, isolate marginal contributions rather than assuming every component is equally helpful.
- **G8. Statistics:** Small differences or small sample sizes require paired uncertainty and effect sizes rather than raw point-estimate ordering.
- **G9. Resource/scaling:** Equal-budget fairness at one configuration is not scalability. Discuss scaling with problem size, resource budget, and error tolerance.
- **G10. Closest-objective literature:** Search by endpoint, objective, and access model across adjacent fields, not solely by domain keywords.
- **G11. Reconstructible fitting:** Equations alone are insufficient; specify parameter sharing, fitting partitions, label sources, hyperparameter selection, freeze points, and inference procedures.
- **G12. 30-second reader comprehension:** Title, Abstract, Figure 1, and Contributions must quickly communicate input, available information, method, target, evidence, and boundary to an informed non-specialist.

---

## 5. Formalization and Target-Definition Rules

Freeze each target/estimand as:

`Population + Conditioning + Event + Horizon/Severity + Metric`

For every important symbol, specify domain/range/unit, mathematical role, system/physical meaning, observation time, estimator, and source. Distinguish hard safety constraints, soft QoS constraints, objective penalties, diagnostic metrics, and failure labels rather than conflating them under one label.

---

## 6. Formula, Theorem, Algorithm, and Code Consistency

- **Formula provenance:** Classify each formula as inherited (cite primary source), adapted (state inherited part, modification, and rationale), or study-defined (justify design and prove claimed properties).
- **Theorem existence test:** Every theorem must answer why the method is needed, why the method works, or when the method works. Remove decorative theorems.
- **Consistency matrix:** Verify identical input, update rule, output, assumptions, estimator, metric, and fallback/clipping/early-stop behavior across Theory, Algorithm, Code, and Experiment. Any mismatch must be fixed or the claim narrowed.

---

## 7. Experimental Design Rules

Build an RQ-experiment matrix mapping each RQ to an experiment, baseline, metric, statistical unit, test/CI, and figure/table. Include relevant baseline roles (naive/simple same-budget heuristic, closest prior method, strong modern baseline, same-backbone ablation, negative control, and oracle upper bound when meaningful).

Audit confounders (fallback rate differences, extra data, stronger backbone, extra calls/probes/shots, privileged features, preprocessing differences, selection rules, target-derived features) and leakage (train/test, temporal/future, global preprocessing, duplicates, entity overlap, severity/channel identity, row pseudo-replication, test-set tuning).

---

## 8. Statistics Rules

Define the independent statistical unit before analysis. Where applicable, report effect size, confidence interval, paired/unpaired structure, resampling unit and count, confidence level, multiplicity correction, positive event counts/prevalence, failed/missing runs, and practical significance. Do not promote a descriptive ratio between differently scaled quantities into an invariant effect size without a justified common scale.

---

## 9. Cost, Scalability, and Practicality

Separate fixed-budget fairness, scaling with problem size or resource budget, and deployment feasibility. Do not call simulator compute time end-to-end deployment latency.

For Quantum/QML studies, audit qubits, encoding/state preparation, depth, two-qubit gates, parameters, shots, measurement settings, probes, noise/mitigation/QEC, transpilation, hardware calls, classical compute cost, and strong classical/dequantized challengers. Never equate accuracy gain with quantum advantage.

---

## 10. Section-by-Section Writing Architecture

- **Title:** Technical object and problem; avoid unsupported universal, guaranteed, or deployment-ready claims.
- **Abstract:** Problem, exact gap, method/object, evaluation protocol, 1-3 measured results from Results, and bounded conclusion with material limitation.
- **Introduction:** Problem/significance, exact prior limitation, key idea in plain technical language, evidence preview with boundary, and 3-4 contributions mapped to verification objects.
- **Related Work:** Synthesize along technical axes rather than chronological listing; end each cluster with its relation to the paper's gap.
- **Problem Formulation:** Define statistical unit, inputs/outputs, domains, access model, target, assumptions, and resource model.
- **Method:** Explain input -> transformations -> output, component rationale, expected properties, cost, and fallback/failure behavior.
- **Experimental Design:** Document data, splits, access boundaries, features, primary outcomes, statistical units, seeds, leakage prevention, and confirmatory contrasts.
- **Results:** Order by main result, strongest/simple comparison, uncertainty, ablation, robustness/generalization, cost, negative results, and boundary conditions.
- **Discussion:** Cover supported mechanisms, unsupported mechanisms, useful vs. weak regimes, trade-offs, generalization, and causal limits.
- **Limitations:** Avoid generic filler (`more work is needed`); state which broad claims are unestablished and which narrower claims hold.
- **Conclusion:** Introduce no new claims, citations, or numbers.

---

## 11. Academic Manuscript Style and Clarity

Follow the current official venue template, style guide, and explicit author instructions:

- Use natural, precise, non-promotional academic prose in the venue's required language.
- Maintain one consistent cross-reference naming convention (`Figure`/`Equation`/`Table` or `Fig.`/`Eq.`/`Tab.`) throughout the paper rather than mixing styles.
- Remove internal workflow terms (`notebook`, `code cell`, `version`, `latest run`, `uploaded artifact`, `Overleaf package`, `checkpoint`, `PASS/FAIL`, `handoff`, `local path`, and internal evaluation notes).
- Avoid unsupported certainty modifiers (`clearly`, `obviously`, `significantly` without statistical basis).
- Prefer one primary claim per sentence and structured paragraphs (topic sentence -> evidence/explanation -> implication).
- Define acronyms on first use and keep notation identical across prose, equations, figures, tables, and code.

---

## 12. Figure, Table, and Equation Rules

Every Figure, Table, and Equation must address a scientific question, serve a specific claim, trace to verified source/derivation, be cross-referenced and explained in prose, and state units/scope/uncertainty where applicable. Figure 1 must pass the 30-second comprehension test. Choose plot types by scientific question (line for trends, forest for estimate + CI, scatter/Pareto for trade-offs, heatmap for multi-setting structure, calibration curves for calibration, 3D only when scientifically necessary). Never use visual ornamentation to replace evidence.

---

## 13. Reference Rules

Verify every reference for exact title, authors, year, venue, volume/issue/pages/article number, DOI, publication status, and semantic support. Avoid citing aggregators or landing pages (ResearchGate, Google Scholar, Semantic Scholar, generic blogs) as primary scientific sources when publisher records exist. Official venue bibliography styles always govern formatting. Do not insert irrelevant citations or pad references for perceived prestige.

---

## 14. LaTeX and Submission Package

Use the official venue template without margin, font, or paper-size hacks. Eliminate placeholders, missing figures/citations/references, and duplicate labels. Verify exact page count and anonymity rules, visually inspect the compiled PDF, and assemble a clean reproducible submission package structured according to the official venue template (single-file or multi-file, with permitted appendices/supplements).

---

## 15. Reviewer Simulation Standard

Run at least 10 reviewer lenses before submission (Story/clarity, Novelty/literature, Formalization/access, Theory/proofs, Algorithm/reproducibility, Experiment/baselines/leakage, Statistics/uncertainty, Cost/scalability/domain, Figures/tables/equations/writing, Venue/citations/release), followed by a meta-reviewer asking:

> What scientifically credible reason to reject remains after all current evidence is considered?

Any remaining blocking scientific concern requires `NOT_READY`. Do not use numerical scores to mask blockers, and do not predict acceptance probability.

---

## 16. Release States and Internal Evidence States

Release states:
- `READY_FOR_HUMAN_SUBMISSION_DECISION`
- `CONDITIONALLY_READY`
- `NOT_READY`

Internal research evidence states: `NOT_STARTED`, `IN_PROGRESS`, `PASS`, `CONDITIONAL_PASS`, `FAIL`, `UNRESOLVED`, `NOT_TESTED`, `REDESIGN`, `RESCOPE`, `MERGE`, `DROP`, `FROZEN`, `USER_EXECUTION_REQUIRED`, `INVALIDATED`.

Novelty progression: `HYPOTHESIS -> CANDIDATE -> PRIOR_ART_SEARCHED -> EQUIVALENCE_SEARCHED -> ADVERSARIAL_SEARCHED -> SURVIVES_DOCUMENTED_SEARCH_BOUNDARY` (never `PROVEN_NOVEL`).

---

## 17. Rebuttal Protocol

For each concern: identify the exact issue, map the affected claim, classify the concern, provide evidence or manuscript change, state the exact manuscript location, narrow/remove unsupported claims if evidence cannot be produced, and rerun consistency audits. If a reviewer misunderstanding was reasonable given the original prose, clarify the manuscript even if the underlying science is sound. When a reviewer identifies a real flaw, fix the science rather than arguing rhetorically.

---

## 18. Final Pre-Submission Gates

Do not release until all of the following are answered rigorously:
- What is the single central question?
- What are the 3-5 closest primary works?
- Where does novelty lie beyond naming or composition?
- What are the exact estimand, population, and access model?
- What is the independent statistical unit?
- Is the target free of shortcuts or confounders?
- Does the theorem match the code?
- What is the strongest simple same-budget baseline?
- Where does the full method outperform subsets, or what is each module's role-specific value?
- Are splits free of leakage and entity overlap?
- Do key differences have CIs and effect sizes?
- Are negative results preserved?
- Are cost and scaling accounted for?
- Is Figure 1 self-explanatory?
- Does every claim have direct evidence?
- Does every citation have semantic support?
- Are venue format, page limit, and anonymity satisfied?
- Are the compiled PDF and submission package clean and reproducible?

---

## 19. Guiding Formula

`Specific Novelty + Correct Formalization + Theory-Code Consistency + Fair Role-Specific Evidence + Valid Statistics + Bounded Academic Writing`

The objective is not to make a paper *look* strong, but to make it *correct, clear, verifiable, and resilient against preventable scientific rejection*.

---

## REVIEW-SEVERITY CALIBRATION (MANDATORY)

- The goal of review is to surface scientific risks capable of invalidating or materially weakening conclusions, not to maximize fault counts.
- Before escalating any concern to a blocker, demonstrate an explicit causal path to a central claim, novelty boundary, theory-method-experiment consistency, leakage/confounding, statistical validity, reproducibility, or a mandatory submission requirement.
- Classify every finding as `BLOCKING`, `MAJOR-NONBLOCKING`, or `MINOR/OPTIONAL`.
- Group minor/cosmetic issues briefly at the end as optional cleanup so they never obscure core scientific merit.
- A checklist warning is a prompt, not an automatic defect; verify evidence before asserting a flaw.
- Always state the contributions and evidence that already hold and should be preserved before listing weaknesses.
- Assign `NOT_READY` only when at least one `BLOCKING` concern is clearly established.
- Do not demand costly new experiments for issues that are not material to the central claims.
