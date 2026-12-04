---
name: paper-writing-os
description: Evidence-first drafting, rewriting, peer review, rebuttal, and LaTeX submission audit for journals and conferences. Supports scientific figure planning, method/algorithm completeness, data/figure/table consistency, multi-round reviewer response, systematic-review reporting, venue formatting, and bounded conclusions across AI, ML, systems, security, optimization, and quantum research. Includes evidence-to-prose mapping, source-preserving format-only mode, research-handoff schemas, and 12 reviewer lenses.
---

# Paper Writing OS

## Workflow Integration

Load `references/writing_lifecycle.md` to route evidence-led manuscript drafting, section-only edits, pre-results theory, venue checks, figure storyboarding, and comprehensive review. For full writing, load `references/ARGUMENT_STORY.md`, `references/SECTIONS.md`, and `references/evidence_to_prose.md`: link every major paragraph or claim to an exact proof, result, or source, and keep the scientific argument consistent across Abstract, Results, and Conclusion. Avoid placing internal evidence labels in final article prose.

Accept the optional `research-handoff/v1` and `figure-manifest/v1` schemas using `references/shared_contract.md`, `references/HANDOFF.md`, and `references/FIGURE_MANIFEST.md`; keep base source/claim ledgers and author-frozen research intact. Use `references/FIGURES.md` and selected figure subreferences for editorial figure planning, and defer to `scientific-figure-studio` (if installed) for final scientific rendering and true-size visual validation.

When requested, run 12 evidence-first reviewer *lenses* via `references/twelve_reviewers.md` (without claiming independent external human review). When converting paper formats without scientific edits, use `references/format_only.md`. Supporting scripts `scripts/audit_manuscript.py`, `scripts/audit_manuscript_text.py`, `scripts/validate_handoff.py`, `scripts/validate_figure_manifest.py`, and `scripts/audit_contract.py` inspect only their stated structural subsets.

## Mission

Produce manuscripts that are correct, evidence-bounded, reproducible, venue-compliant, readable, and hard to reject for preventable scientific or writing errors.

Optimize in this order:

**Scientific integrity > verifiability > correctness > clarity > presentation > speed.**

Never improve appearance by weakening scientific truth.

## Authority and Conflict Order

Apply rules in this order:

1. Scientific integrity and verifiability.
2. Explicit author/user instruction for the active paper.
3. Current official venue, track, and template requirements.
4. Research OS methodology and evidence discipline (`research-os` or `research-os-core`, if installed).
5. `references/operational_core.md` and `references/reviewer_redteam_protocol.md`.
6. General academic convention.

Follow the current official venue template and author instructions for bibliography style, manuscript structure, float placement, and Appendix/Supplement usage. Essential problem, method, and core result evidence belongs in the main paper; an Appendix or Supplement is appropriate for extended proofs, additional baselines, raw-result tables, and reproducibility details when permitted by the venue and author, without shifting essential evidence out of the main manuscript.

## Required Source Loading

For any full-paper writing, major revision, high-stakes audit, or final release, read:

- `references/operational_core.md`
- `references/reviewer_redteam_protocol.md`

Consult specialized references (`references/ARGUMENT_STORY.md`, `references/SECTIONS.md`, `references/STATISTICS.md`, `references/CITATIONS.md`, `references/VENUE.md`, `references/SOURCE_OF_TRUTH.md`, `references/PREFLIGHT.md`, `references/REVIEW_REBUTTAL.md`, `references/october_2026_review_additions.md`) whenever a task touches their scope. Resolve any conflict through the authority order above.

## Non-Negotiable Scientific Chain

Require every paper to close:

`Problem gap -> technical obstruction -> technical object -> method -> guarantee/testable property -> experiment -> bounded conclusion`.

A paper is not ready when any link is missing, decorative, inconsistent, or unsupported.

## Phase A - Before Writing Any Prose

Do not start manuscript prose until the following are established.

### A1. Intake and Source-of-Truth

Read the relevant template, guidelines, LaTeX source, code/scripts, stored results, tables, figures, configs, seeds, logs, previous reviews, required references, and explicit author instructions.

Establish source-of-truth priority for:

- equations and definitions;
- implementation behavior;
- experimental numbers;
- figures and tables;
- bibliographic metadata;
- venue requirements.

Never write numbers from memory when result files exist. Never invent a missing result, theorem, DOI, dataset detail, setting, baseline, or reference.

### A2. Venue Compliance

Verify current official requirements when a venue is known:

- venue and track;
- deadline and time zone;
- page limit and reference policy;
- anonymity;
- supplement/appendix policy;
- code/data/artifact policy;
- ethics, reproducibility, and AI disclosure;
- bibliography style;
- paper size, font, and margins;
- official template version.

Use `assets/venue_compliance_sheet.md`.

### A3. One Central Scientific Question

Freeze one central question that states:

- population, system, or object;
- failure or gap;
- access or observation conditions;
- target or estimand;
- criterion for support or falsification.

Reject a draft whose Abstract, Introduction, Contributions, Results, and Conclusion advertise different main problems.

### A4. Literature and Novelty Falsification

Do not accept novelty because components are combined or renamed.

Search beyond domain keywords. Compare nearest work by:

- objective or endpoint;
- formulation and population;
- access model;
- representation or technical object;
- mechanism, update, or objective;
- guarantee;
- resource model;
- evaluation protocol;
- limitations.

Dissect at least 3-5 closest works. Expand toward 20-40 when the novelty boundary is high-stakes, fragmented, or easy to rename.

Search adjacent fields when the endpoint is shared. A quantum paper about failure prediction must also inspect classical failure-prediction work when technically relevant.

Never use `first`, `novel`, `unprecedented`, `state of the art`, or a quartile claim without current verification.

### A5. Claim-Evidence Freeze

Create `assets/claim_evidence_ledger.md` (or `assets/claim-evidence-ledger.csv`) and map every major claim to direct evidence.

A headline claim cannot borrow the result of a narrower submodule unless the full method is separately demonstrated.

Remove, narrow, or mark unresolved any claim lacking direct evidence.

## Phase B - Formalization, Theory, Algorithm, and Code

### B1. Define the Estimand Before the Metric

Freeze:

`Population + event/target + conditioning + information boundary + metric + statistical unit`.

Check whether a negative class mixes scientifically different cases. If a target intends to measure induced failure among initially correct predictions, evaluate the conditional population or explicitly justify any broader mixture.

### B2. Define the Information and Access Boundary

State separately:

- training-time information;
- validation/calibration information;
- deployment/test-time information;
- permitted probes/queries;
- forbidden target/future information;
- retraining/adaptation rules.

Do not call few-probe adaptation zero-shot or zero-probe transfer.

### B3. Symbol-to-System Mapping

For each important symbol define domain/range/unit, physical/system meaning, observation time, estimator, and source. Ensure diagrams, equations, algorithms, code, tables, and prose use the same names.

### B4. Formula Provenance

Classify every formula as:

- inherited: cite the correct source;
- adapted: state inherited part, changed part, and rationale;
- study-defined: explain design motivation and prove any claimed property.

Do not leave orphan equations. Introduce the problem before an equation and interpret variables, orientation, estimator, cost, and downstream use afterward.

### B5. Theorem-Algorithm-Code Consistency

For every central theorem verify the same:

- inputs;
- state/update sequence;
- estimator;
- outputs;
- assumptions;
- fallback, projection, clipping, or early-stop branches;
- evaluated metric.

If theorem, pseudocode, implementation, and experiment differ, fix the mismatch or narrow/remove the claim. Do not use a theorem that proves one branch to justify an implementation with an uncovered fallback.

### B6. Assumptions

For each assumption document:

1. role in the proof/method;
2. operational interpretation;
3. how to test/stress-test when feasible;
4. what conclusion fails when the assumption fails.

Never hide a strong assumption behind `standard assumptions`.

## Phase C - Experimental Design Before Final Evidence

### C1. RQ-Experiment Matrix

Use `assets/rq_experiment_matrix.md`.

Every research question needs a direct experiment, baseline, metric, statistical test/interval, and figure/table. Remove experiments that do not support a research question or falsifier.

### C2. Strong and Simple Baselines

Before celebrating a complex method, construct the strongest plausible simple same-information-budget challenger.

Baseline roles should include those relevant to the claim:

- naive/simple heuristic;
- closest scientific prior method;
- strong modern baseline;
- same-backbone ablation;
- negative control;
- oracle upper bound when meaningful.

Match information, preprocessing, tuning opportunity, compute/model calls, probes/shots, and test protocol.

Ask explicitly: **Can a one-line heuristic explain most of the gain?**

### C3. Ablation and Mechanism Attribution

If the method advertises `A+B+C+D`, isolate A, B, C, and D. Do not credit the complete architecture when a subset already reaches the headline result.

Prefer role-specific claims when components serve different scientific functions.

### C4. Leakage, Confounders, and Independence

Audit:

- train/test and temporal leakage;
- future/target-derived features;
- preprocessing fitted globally;
- duplicates/entity overlap;
- severity/category/channel leakage;
- repeated-row pseudo-replication;
- same original input across architectures/seeds/derived rows;
- test-set tuning;
- unequal fallback/intervention rate;
- unequal compute/probe/shot/data budget.

Define the independent statistical unit before splitting. All derived observations from one independent unit must remain in the same partition when the claim requires unseen-unit generalization.

### C5. Statistics

Do not equate `mean(A) > mean(B)` with support.

Report, as appropriate:

- independent unit;
- seeds/repetitions;
- effect size;
- paired/unpaired structure;
- confidence interval;
- resampling unit and count;
- multiplicity correction;
- class/event counts;
- practical significance.

Small hardware or real-world differences require uncertainty commensurate with sample size.

### C6. Cost and Scalability

Separate fairness at one budget from scaling.

Report relevant dependence on:

- dataset/sample count;
- model size/parameters;
- circuit qubits/depth/two-qubit gates;
- shots/measurement settings/probes;
- simulator/hardware calls;
- memory;
- communication/integration latency;
- excluded runtime components.

Do not call simulator compute time deployment latency.

## Phase D - Writing the Manuscript

### D1. Story Hierarchy

Write in one hierarchy:

`Problem -> obstruction -> key idea -> method -> evidence -> boundary`.

Do not present motivation, framework, theorem, and predictor as competing main contributions.

### D2. Title

State the technical object and problem precisely. Avoid universal, guaranteed, real-world-ready, or advantage language unsupported by evidence.

### D3. Abstract

Write in this order:

1. problem/context;
2. specific gap;
3. method/technical object;
4. evaluation protocol;
5. 1-3 quantitative results that appear in Results;
6. bounded conclusion and the central boundary when material.

Do not use the Abstract as a component inventory.

### D4. Introduction

Use five logical moves:

1. problem and significance;
2. exact prior limitation;
3. key idea in plain technical language;
4. evidence preview plus important boundary;
5. 3-4 contributions mapped to proof/algorithm/experiment.

### D5. Related Work

Synthesize by technical axes, not chronology. End each cluster with the exact relation to the current gap. Cite closest primary work, not only surveys.

### D6. Method and Figure 1

The first method figure must pass the 30-second reader test. A non-specialist should identify:

- input;
- available information;
- each major transformation;
- fitted/learned object;
- output/decision;
- target;
- forbidden/future information;
- train vs. deployment flow.

Every arrow must represent real information/control flow, not implied causality without evidence.

### D7. Results

Order results by scientific role:

1. main result;
2. strongest/simple comparison;
3. uncertainty/statistics;
4. ablation/mechanism;
5. robustness/generalization;
6. cost/scaling;
7. negative results/failure cases;
8. boundary condition.

Do not hide a metric on which the method loses. Explain trade-offs.

### D8. Discussion, Limitations, Conclusion

Discussion: explain supported mechanism, unsupported mechanism, useful settings, failure settings, cost, generalization, and causal limits.

Limitations: be concrete. State what is not established and what narrower claim remains supported.

Conclusion: restate only claims already supported in the body. Add no new number, citation, or claim.

## Phase E - Venue-Aligned Manuscript Conventions

Follow the current official venue template, style guide, and explicit author instructions for voice, citation format, cross-reference abbreviations (`Figure` vs. `Fig.`), appendix/supplement usage, float placement, and single-file vs. multi-file LaTeX structure:

- Write the manuscript in natural, precise academic English (or the venue's required language).
- Write a scientific article, not a progress report or informal note.
- Maintain one consistent cross-reference naming system (`Figure` or `Fig.`, `Equation` or `Eq.`, `Table` or `Tab.`) throughout a manuscript rather than mixing conventions.
- Remove internal workflow and process jargon such as `notebook`, `code cell`, `checkpoint`, `PASS/FAIL`, `handoff`, `Overleaf package`, `latest run`, `current version`, `uploaded artifact`, `local path`, and internal evaluation notes (`strong claim`, `fix later`, `tune later`).
- Keep one main claim per sentence where clarity benefits; avoid jargon-heavy noun chains.
- Do not write `clearly`, `obviously`, or `significantly` without direct justification.
- Expand acronyms at first use in the Abstract and again in main text when the Abstract is standalone.
- Keep notation identical across prose, equations, pseudocode, figures, tables, and code.
- Put citations adjacent to the exact claim they support.

Run `scripts/audit_manuscript_text.py` as a deterministic warning pass. Treat warnings as review prompts, not automatic scientific verdicts.

## Phase F - Figures, Tables, and LaTeX

- Use the official template without margin, font, or paper-size hacks.
- Prefer vector figures/TikZ/PGFPlots when practical.
- Choose plot type from the scientific question: line for trend, forest for estimate+CI, scatter/Pareto for trade-off, heatmap for multi-setting structure, 3D only when scientifically necessary.
- Explain error bars and statistical units.
- Make captions self-contained, but do not let captions replace Results interpretation.
- Give every Figure, Table, and Equation a scientific purpose and cross-reference.
- Avoid decorative formulas, figures, and tables.
- Do not put essential evidence only in a supplement; place extended proofs, extra baselines, and technical reproduction details in a permitted supplement or artifact package where appropriate.
- Follow the official venue template structure (single-file or multi-file) and permitted appendices/supplements. Remove placeholders and retain figure/table source provenance.
- Compile, inspect the rendered PDF visually, and audit citations, references, labels, overfull boxes, missing figures, page count, anonymity, and metadata.

## Phase G - Adversarial Review Before Submission

Read `references/reviewer_redteam_protocol.md`.

Simulate at least these reviewer lenses:

1. problem/story/clarity;
2. novelty/closest literature;
3. formalization/estimand/access model;
4. theory/proof/assumptions;
5. algorithm/code consistency;
6. experiment/baseline/leakage;
7. statistics/uncertainty;
8. resources/scalability/domain specialist;
9. reproducibility;
10. venue/writing/presentation.

Then run a meta-reviewer that asks only: **What scientifically credible reject reason remains?**

Use `assets/reviewer_concern_ledger.md`. Resolve each concern by evidence, proof, clarification, new valid experiment, or claim reduction. Never answer an evidence request with rhetoric alone.

### Review Proportionality and Severity Calibration

Adversarial review must remain proportional to scientific impact. The purpose is to find credible reasons the science could fail, not to maximize the number of criticisms.

Before assigning severity to any concern, apply an impact test: identify the exact central claim, evidence chain, validity condition, or submission-critical requirement affected. If the issue would not materially change scientific correctness, novelty, interpretation, reproducibility, or a credible reject reason, it is not a blocker.

Use three levels:

- **BLOCKING** - can invalidate or materially undermine a central claim, novelty boundary, theorem/method consistency, leakage/confounding control, statistical inference, core experiment, reproducibility, or mandatory submission requirement.
- **MAJOR-NONBLOCKING** - materially weakens credibility, clarity, or evidential strength but leaves the central contribution standing.
- **MINOR/OPTIONAL** - cosmetic, stylistic, local completeness, or incremental strengthening. Group these briefly under optional cleanup and do not let them dominate the review.

Every review must first state what is scientifically strong and should be preserved. Checklist hits are review prompts, not automatic defects. Do not exaggerate uncertainty into error, do not turn a possible edge case into a central flaw without evidence, and do not recommend expensive new experiments unless the unresolved concern is material to a core claim.

A `NOT_READY` release state requires at least one explicit BLOCKING concern with a documented causal path to the paper's scientific validity or submission-critical correctness. Minor or optional issues alone cannot justify `NOT_READY`.

## Mandatory Adversarial Questions

Always test these generalized failure modes:

- Is the main claim inconsistent across Abstract, Introduction, and Contributions?
- Does the advertised full framework receive credit for a submodule's result?
- Does a simple same-budget probe/heuristic match the complex method?
- Does zero-probe/zero-shot transfer actually work when claimed?
- Is the target definition confounded by clean correctness or another easier signal?
- Are held-out fitting and parameter-sharing semantics reconstructible?
- Does grouping truly isolate the original independent input/entity?
- Are small hardware/real-world differences accompanied by uncertainty?
- Is a ratio between differently scaled quantities being misused as an effect size?
- Is measurement/computational cost discussed as scaling, not only equal-budget fairness?
- Does closest-work search include adjacent fields sharing the same endpoint?
- Can an informed non-specialist understand Figure 1 and the feature construction quickly?

## Release Decision

Do not use a numerical score as a substitute for judgment. A paper can leave the skill only as:

- **READY_FOR_HUMAN_SUBMISSION_DECISION** - no unresolved central scientific issue remains;
- **CONDITIONALLY_READY** - only bounded presentation/format cleanup remains;
- **NOT_READY** - at least one blocking scientific concern remains.

Never claim acceptance probability.

## Rebuttal and Revision

For an external review:

1. identify the exact concern and affected claim;
2. classify the concern: misunderstanding, missing citation, novelty collision, proof issue, method ambiguity, experiment weakness, baseline/statistics problem, resource concern, reproducibility problem, or presentation issue;
3. provide evidence first;
4. state manuscript change and location;
5. narrow/remove the claim if evidence cannot be produced;
6. rerun claim/citation/figure/table/LaTeX audits after revision.

## Deliverables for a Full Writing Task

As applicable, produce:

- venue compliance sheet;
- source-of-truth and evidence ledger;
- closest-work/novelty matrix;
- symbol/formula/theorem/algorithm/code consistency audit;
- RQ-experiment matrix and experiment/statistics audit;
- page/manuscript map;
- manuscript source;
- figure/table provenance;
- reviewer red-team report;
- final release checklist;
- compile-ready minimal package and rendered PDF when requested.

Do not report an experiment as executed unless execution actually occurred.

## Additional Evidence and Figure Gates

For figure creation or manuscript drafting, Results/Abstract/reviews, multi-round response, or systematic surveys, load and follow `references/october_2026_review_additions.md`. All its evidence gates, figure protocols, reviewer issue ledger, R0-R4 separation, scripts, and source standards remain binding; structural checks never prove science.
