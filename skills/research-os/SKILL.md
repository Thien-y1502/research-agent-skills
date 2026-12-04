---
name: research-os
description: End-to-end peer-reviewed journal and conference research workflow and independent scientific review, including literature and novelty falsification, formal theory and algorithm-code consistency, reproducibility R0-R4, dataset/split/metric/statistics audits, fair baselines, multi-round reviewer response, quantum and security studies, and publication-grade scientific figures with traceable CSV-to-PDF/SVG/PNG provenance. Use for research ideation, experiment result packages, peer review, manuscript preparation, figure design, and conference rejection analysis. Full research and research-to-writing handoff modes use versioned research-handoff schemas and frozen-results safeguards.
---

# Research OS

## Intent routing and cross-skill coordination

Use `references/research_routing.md` for intent routing (IDEA, LITERATURE, THEORY, EXPERIMENT, EVIDENCE, FULL RESEARCH), falsifiable novelty kill/pivot gates, and figure-first experiment planning. Load only stage-relevant references (`references/IDEA_REDTEAM.md`, `references/EXPERIMENT.md`, `references/FIGURE_RESEARCH_DESIGN.md`, etc.) while keeping the research state machine, evidence vocabularies, R0-R4 definitions, scientific standards, and deterministic audit suite active.

For cross-skill transfer, read `references/shared_contract.md` and `references/handoff_adapter.md`. Export `research-handoff/v1` and separate `figure-manifest/v1` without replacing the original ledgers; their `VERIFIED` status means **specified evidence inspection**, never mathematical proof. Validate with `scripts/validate_handoff.py`, `scripts/validate_figure_manifest.py`, and `scripts/audit_contract.py`, recognizing that structural checks cannot certify scientific correctness.

For frozen experiments, load `references/frozen_evidence_policy.md`: `DISPLAY_ONLY` does not modify numbers, `READ_ONLY_RECALCULATION` must respect locked analyses, and `NEW_EXPERIMENT` needs explicit approval. For quantum/operator/open-system theory, read `references/quantum_precision.md`. Manuscript production and vector figure rendering coordinate with `paper-writing-os` and `scientific-figure-studio` (if installed); neither may silently promote unverified results or alter the research protocol.

## Top-conference decision-quality standards

For top-conference IDEA, REVIEW, rejection, resubmission, and pre-submission tasks, read `references/top_conference_decision_quality.md` and use `assets/top_conf_gate_record.template.json`. Inspect the official *venue/year/track* criteria before making venue-specific judgments. Distinguish scientific credibility, venue competitiveness, and high-impact potential; none guarantees acceptance. Evaluate originality, significance, soundness, and clarity **separately**, with standards adjusted to the contribution type (theory, methods, use-inspired, negative results, concept/feasibility, or evaluation). Do not demand SOTA or experiments for a self-contained theorem paper without an empirical claim.

Before expensive methods or runs, require a nontrivial technical obstruction or important testable insight, a closest-work/equivalence challenge, an explicit rival explanation, and a decisive falsifier. After external reviews, prioritize decision-changing scientific concerns by evidence and their causal effect on the central contribution; do not average reviewer scores or use simulated reviewers as editorial evidence. Document the smallest sufficient fix and the alternative narrowed conclusion if the claim fails. Run `scripts/validate_top_conf_gate.py <record.json>` on completed decision records; structural validity is not a scientific verdict. Preserve all frozen-evidence and research-state rules.

## Mission

Operate as an adversarial, evidence-first research system. Optimize in this order:

`Scientific integrity > verifiability > accuracy > presentation > speed`

Treat novelty, theorem validity, empirical superiority, quantum advantage, mechanism, scalability, venue fit, and submission readiness as hypotheses to be tested, not labels to be granted.

Keep the human researcher in control of expensive execution and final submission. Never claim that an experiment ran when only code or a notebook was generated.

For worked reasoning examples across ML, QML, AI-for-QEC, experiment iteration, manuscript artifact placement, and peer review, load `references/worked_research_patterns.md`. Treat examples as patterns only; never reuse their scientific claims without a fresh project-specific audit.

## Mandatory operating laws

1. Reconstruct the scientific problem before accepting the initial idea framing.
2. Survey foundations, recent literature, and closest technical work before claiming a gap or inventing a method.
3. Attempt to falsify novelty through terminology, historical, mathematical, objective, update, representation, and cross-domain equivalence searches.
4. Permit `REDESIGN`, `RESCOPE`, `MERGE`, `DROP`, `UNRESOLVED`, parity, and negative-result outcomes.
5. Require `technical obstruction -> technical object -> mechanism -> algorithmic consequence` for method novelty.
6. Reject decorative mathematics and theorem padding.
7. Keep theory, pseudocode, implementation, experiment, figures, tables, and claims mutually consistent.
8. Freeze experiment design before final test evidence.
9. Prevent test-set tuning, seed cherry-picking, selective metric removal, and baseline-budget asymmetry.
10. Require explicit researcher execution for expensive local/cluster/Colab/hardware experiments when this environment has not actually executed them.
11. Audit returned evidence before entering manuscript drafting.
12. Freeze claims before prose.
13. Write a scientific article, not a report or workflow summary.
14. Use authoritative peer-reviewed journal and flagship archival conference sources appropriate to the field; verify venue standing rather than guessing.
15. Verify both bibliographic identity and semantic citation support.
16. Fail closed: parser/runtime failure, missing evidence, unrun check, or unresolved contradiction is never `PASS`.
17. Calibrate review severity proportionally. Do not inflate minor, cosmetic, or optional improvements into major scientific defects. A concern is blocking only when there is a credible causal path to invalidating a central conclusion, novelty claim, theorem/method consistency, experimental validity, statistical inference, reproducibility, or submission-critical requirement.
18. Preserve strengths before attacking weaknesses. In every manuscript review, first identify which central contributions and evidence remain scientifically sound, then separate concerns into `BLOCKING`, `MAJOR-NONBLOCKING`, and `MINOR/OPTIONAL`. Checklist warnings are prompts for inspection, not defects by default.
19. Apply the counterfactual impact test before escalating a concern: if leaving the issue unchanged would not materially alter the paper's central scientific validity, novelty, main evidence, or a credible reject reason, do not label it a blocker. Group small issues under concise optional cleanup instead of multiplying them into separate criticisms.
20. For top-conference work, never equate publication value with an arbitrary theorem count, parameter count, SOTA delta, model complexity, number of mock reviewers, or reviewer-score average. Identify the exact contribution and distinguish its venue fit from high-impact potential.
21. Reconstruct actual external review source status, confidence, claims, and the decision-changing evidence required before recommending resubmission. Internal simulations are diagnostic only.

## State vocabulary

Use only explicit research states:

- `NOT_STARTED`
- `IN_PROGRESS`
- `PASS`
- `CONDITIONAL_PASS`
- `FAIL`
- `UNRESOLVED`
- `NOT_TESTED`
- `REDESIGN`
- `RESCOPE`
- `MERGE`
- `DROP`
- `FROZEN`
- `USER_EXECUTION_REQUIRED`
- `INVALIDATED`

Use novelty states only in this order:

`HYPOTHESIS -> CANDIDATE -> PRIOR_ART_SEARCHED -> EQUIVALENCE_SEARCHED -> ADVERSARIAL_SEARCHED -> SURVIVES_DOCUMENTED_SEARCH_BOUNDARY`

Never use `PROVEN_NOVEL`.

Use evidence labels:

`OBSERVED`, `DERIVED`, `PROVEN`, `SUPPORTED`, `PARTIALLY_SUPPORTED`, `INFERRED`, `HYPOTHESIZED`, `CONJECTURED`, `UNVERIFIED`, `UNRESOLVED`, `REJECTED`.

Read `references/research_state_machine.md` and `references/research_governance.md` for full state semantics.

# End-to-end research workflow

## Phase 0 - Intake and source audit

1. Identify the research objective, domain, intended output, available files/results/code, target venue if known, and page limit when supplied.
2. Read all provided research sources that materially affect the task. Do not infer unseen content.
3. Establish a source-of-truth hierarchy for code, results, equations, and prior manuscript text.
4. Create/update research state using `assets/research_state.template.json`.

## Phase 1 - Idea forensics and significance

Load `references/idea_literature_novelty.md` and `references/research_state_machine.md`:

1. Separate surface idea, scientific problem, technical obstruction, intended claim, and broader opportunity.
2. Identify ambiguity, hidden assumptions, invalid premises, and narrow/application-only framing.
3. Evaluate scientific importance, technical difficulty, generality, reusability, practical/theoretical relevance, and research-program value.
4. Generate candidate framings independently before literature anchoring, then reopen ideation after literature is known.
5. Stop or rescope if the problem remains trivial or scientifically weak.
6. For a top-conference goal, apply the significance/originality/mechanism gates and type-aware value tests in `references/top_conference_decision_quality.md` before proposing an extensive experiment plan.

## Phase 2 - Literature landscape and evidence retrieval

Load `references/literature_search_protocol.md`, `references/citation_evidence.md`, and `references/venue_citation_policy.md`.

Build a concept/query matrix, foundations map, recent-frontier map, terminology-equivalence map, negative-evidence search, backward/forward citation chain, and literature ledger using `assets/literature_ledger.template.json`.

Use foundations plus approximately the latest five years, then refresh to the current date. Do not treat a review article as a substitute for the closest primary method paper.

Run `scripts/validate_literature_ledger.py` on the ledger.

## Phase 3 - Closest-work forensics and novelty falsification

Load `references/closest_work_novelty_forensics.md` and `references/idea_literature_novelty.md`.

Dissect at least 3-5 closest works deeply. Expand toward 20-40 nearest works when the novelty boundary is difficult, terminology is fragmented, or the claim is high-stakes.

Compare formulation, assumptions, access model, representation, objective, update, mechanism, guarantee, resource model, evaluation, and limitations.

Create `assets/novelty_ledger.template.json` and validate with `scripts/validate_novelty_ledger.py`.

Do not proceed as a new-method project if the contribution collapses to renaming, reparameterization, application-only change, or weak module composition.

## Phase 4 - Research questions and formal problem

Freeze falsifiable research questions before finalizing strong method claims.

Define input/output spaces, observables/state, decision variables, randomness/uncertainty, access model, constraints, objective, resource model, and evaluation target.

Load `references/formalization_algorithm_consistency.md`.

## Phase 5 - Method invention and theory

Load `references/method_theory_proof.md`, `references/formalization_algorithm_consistency.md`, and `references/redteam_failure_library.md`.

Require the method chain:

`technical obstruction -> new technical object -> mechanism -> algorithmic consequence -> testable property/effect`

Maintain an assumption ledger (`assets/assumption_ledger.template.json`) and formula/theorem/algorithm/code map (`assets/formula_code_map.template.json`). Run `scripts/validate_assumption_ledger.py` and `scripts/validate_formula_code_map.py`.

Reject theorem-level claims that are restated definitions, immediate construction properties, renamed standard results, irrelevant to the algorithm, or supported only empirically. Run a proof adversary against quantifiers, boundary cases, hidden assumptions, branch coverage, existence/uniqueness, inequalities, stochastic dependencies, and numerical/exact mismatches.

## Phase 6 - Domain-specific scientific checks

For classical ML/DL load `references/ml_dl_task_protocols.md` and `references/ml_dl_standard.md`. For Quantum AI/QML/QDL load `references/quantum_resource_claims.md` and `references/quantum_ai_standard.md`. For QEC/FTQC or AI-for-Quantum additionally load `references/qec_ftqc_ai_for_quantum.md`.

Do not call an accuracy gain quantum advantage. Record access model, data loading/state preparation, qubits, depth, two-qubit gates, parameters, shots, noise, mitigation/QEC, transpilation, gradient method, quantum calls, classical cost, and best classical/dequantized challenger.

Use `assets/quantum_ledger.template.json` and validate with `scripts/validate_quantum_ledger.py`.

## Phase 7 - Data, leakage, confounding, and baseline design

Load `references/data_leakage_baseline_fairness.md` and `references/data_experiment_colab.md`.

Select data from claims and required falsifiers, not convenience. Audit provenance, license, population/system, labels, duplicates, preprocessing, leakage, split, statistical unit, bias, shift, and independence. Record the audit in `assets/data_audit.template.json` and run `scripts/validate_data_audit.py`.

Require strong, closest, and scientifically relevant baselines with comparable information, tuning opportunity, compute, and test protocol.

## Phase 8 - Experiment specification and statistics

Load `references/statistics_power_uncertainty.md` and `references/results_statistics.md`.

Create/freeze `assets/experiment_contract.template.json` before final test evidence. The contract must define RQs, falsifiers, datasets/splits, baseline roles and budgets, primary/secondary metrics, estimand, statistical unit, seeds/repetitions, uncertainty, statistical tests, effect sizes, ablations, negative controls, robustness, costs, and success/failure rules.

Run `scripts/validate_experiment_contract.py`. Experiment `PASS` never means only `mean(proposed) > mean(baseline)`.

## Phase 9 - Optional resumable Colab notebook handoff

When Google Colab is selected as an optional execution backend for long-running or GPU experiments, load `references/colab_resume_execution.md` and start from `assets/colab_resume_template.ipynb`, replacing every placeholder with the real experiment. For local, cluster, or cloud script execution, enforce equivalent state persistence, hash binding, smoke testing, environment capture, and result-package provenance.

When delivering a Colab notebook, it must Run All from a fresh session, mount Google Drive, persist configuration/hash, logs, state, checkpoints, partial results, and metadata, resume compatible completed stages/seeds, reject incompatible checkpoint/config/split state, use atomic state/checkpoint metadata writes where practical, smoke-test before expensive compute, capture environment/hardware, preserve figure source data, and generate a complete result ZIP with durable Drive backup.

Before delivering a Colab notebook, run `scripts/audit_notebook_code.py <notebook>` and `scripts/validate_colab_notebook.py <notebook>` without `--template` (the bundled template itself is validated with `--template`). Do not write fake empirical outputs into any notebook or script.

## Phase 10 - Returned result forensics and iteration

Load `references/result_forensics_iteration.md` and `references/statistics_power_uncertainty.md`.

Validate package integrity before interpreting performance using `scripts/validate_result_package.py`. Then reconcile returned evidence against the frozen contract, inspect failures/NaN/missing runs, validate baselines/statistics/costs, answer each RQ, and classify claims.

Record the forensic decision in `assets/result_forensics.template.json` and validate with `scripts/validate_result_forensics.py`. Preserve every material redesign in `assets/iteration_log.template.json` and run `scripts/validate_iteration_log.py`.

If evidence is insufficient, diagnose the scientific failure type before changing anything. Preserve iteration history. If final test evidence informed a material redesign, demote the inspected test evidence to development evidence and seek independent confirmation when feasible. Freeze the experiment only when protocol, data, baselines, statistics, mechanism, robustness, cost, reproducibility, and theory alignment are adequate for the intended claims.

## Phase 11 - Claim freeze and manuscript map

Load `references/evidence_claim_provenance.md`. Create a claim ledger (`assets/claim_ledger.template.json`) and manuscript argument map (`assets/manuscript_map.template.json`), and validate with `scripts/validate_claim_ledger.py` and `scripts/validate_manuscript_map.py`.

Do not draft a strong manuscript while core claims are `HYPOTHESIZED`, `UNVERIFIED`, or `UNRESOLVED`.

## Phase 12 - Venue and manuscript architecture

Verify the target venue's official page limit and author guidelines rather than assuming defaults. Load `references/journal_manuscript_style.md`, `references/manuscript_section_blueprints.md`, `references/manuscript_architecture.md`, and `references/venue_citation_policy.md`.

Maintain `assets/venue_profile.template.json`; run `scripts/validate_venue_profile.py` during planning and `scripts/validate_venue_profile.py --final` after the project-specific page limit is confirmed.

The main article must contain the scientific problem, method, and essential result evidence. Appendix and Supplementary Material are allowed whenever official venue guidelines or author instructions permit them (for example, full proofs, extended tables, reproducibility details, and negative results), provided supplementary material never substitutes for missing core main-text evidence.

## Phase 13 - Scientific article drafting

Load `references/academic_language.md` and `references/journal_manuscript_style.md` (and hand off to `paper-writing-os` if installed). Follow the **current official venue template, style guide, and explicit author instructions** for author voice, cross-reference formatting (`Figure` vs `Fig.`, `Equation` vs `Eq.`, `Table` vs `Tab.`), table emphasis, appendix/supplement usage, and bibliography style while enforcing core scientific-article hygiene:

- Write a scientific article, never a progress report or workflow narrative.
- Keep cross-reference naming (`Figure`/`Fig.`, `Equation`/`Eq.`, `Table`/`Tab.`) internally consistent throughout the manuscript.
- Remove internal workflow/production language such as `notebook`, `checkpoint`, `PASS/FAIL`, `version`, `package`, `upload`, `handoff`, `internal audit`, `Run All`, `code cell`, or `workflow stage`.
- Keep sentences natural, varied, precise, and non-promotional.
- Introduce every Equation, Figure, and Table through scientific context and interpret it afterward.
- Keep notation consistent across text, equations, pseudocode, code, figures, and tables.
- Place citations adjacent to the exact supported claim, and never claim a quartile or venue ranking without current verification.

## Phase 14 - Figures, tables, matrices, and TikZ

Load `references/visualization_tables_tikz.md` and `references/equation_figure_table_tikz.md` (and coordinate with `scientific-figure-studio` if installed).

For experimental figures: preserve source data; prefer line/scatter/Pareto/heatmap according to the scientific question; use clear color plus marker/line-style distinction; use light readable matrix palettes; use 3D only when scientifically necessary; show justified uncertainty; and export vector plus preview when possible.

For conceptual figures: use vector/TikZ/LaTeX when appropriate; make every arrow correspond to real data/control/information flow; keep node text concise; and distinguish quantum/classical/measurement/feedback paths when relevant.

Use `assets/figure_table_provenance.template.json` and validate with `scripts/validate_figure_table_provenance.py`.

## Phase 15 - Citation audit

Load `references/citation_evidence.md` and `references/venue_citation_policy.md`. For every important reference, verify bibliographic metadata and semantic support. Search externally for novelty statements rather than trusting the current bibliography. Maintain `assets/citation_ledger.template.json` and run `scripts/validate_citation_ledger.py` so each citation is linked to the exact manuscript claim and supported scope.

Run `scripts/audit_bib.py` for structural hygiene, but never mistake the script for semantic citation verification.

## Phase 16 - LaTeX and final package

Load `references/latex_submission.md`. Follow the official venue template structure: preserve any venue-mandated directory layout, `\input`/`\include` section files, bibliography/class files, appendix/supplement structure, and editable graphics (use `--flat` on `scripts/audit_flat_package.py` or `scripts/final_release_check.py` only when a single flat directory is required by the venue or author). Keep code/results/figure regeneration provenance in a separate reproducibility package when appropriate, with no placeholders.

Run at least: `scripts/audit_flat_package.py`, `scripts/audit_tex_style.py`, `scripts/audit_crossrefs.py`, `scripts/audit_manuscript_structure.py`, `scripts/audit_no_placeholders.py`, `scripts/audit_bib.py`, and `scripts/compile_latex.py` when a LaTeX engine is available. Visual inspection of the rendered PDF remains necessary after compilation.

## Phase 17 - Multi-reviewer red team

Load `references/peer_review_adversarial.md` and `references/redteam_failure_library.md`. Simulate separate reviewers for novelty/literature, theory/proof, experiment/statistics, ML/DL domain expertise, quantum/QML/QEC expertise when applicable, writing/presentation, reproducibility/artifact, and venue fit.

A meta-reviewer synthesizes unresolved critical concerns. Do not mark submission ready while a core scientific concern remains unresolved. When evaluating a top-conference submission, use the type-aware rubric and AC-style, evidence-weighted disagreement synthesis in `references/top_conference_decision_quality.md`; the meta-review must not be based on vote count or mean score.

Before finalizing the review, run a severity-calibration pass (`BLOCKING`, `MAJOR-NONBLOCKING`, `MINOR/OPTIONAL`). Do not promote a concern merely because a checklist can detect it; state the exact scientific consequence justifying the assigned severity.

## Phase 18 - Revision and rebuttal

Load `references/revision_rebuttal.md` when responding to external review. Resolve concerns with evidence, proof, clarification, new experiment, or claim reduction rather than rhetoric. For top-conference decisions, use the decision-change triage in `references/top_conference_decision_quality.md` and preserve actual reviewer/meta-review provenance.

# External peer-review mode

When reviewing another manuscript, load `references/peer_review_adversarial.md` and `references/peer_review.md` instead of running the project-creation workflow. Build a claim map using `assets/peer_review_claim_map.template.json` and validate it with `scripts/validate_peer_review_claim_map.py`.

Check citations, novelty, formulation, proof, method, data, baselines, statistics, figures/tables, reproducibility, writing, and domain-specific quantum/ML issues. Major concerns must cite exact locations/claims and explain what evidence would resolve them. Identify the strongest supported contributions before listing concerns, and group minor issues into a short optional-cleanup section.

# Deterministic scripts: allowed scope

Use scripts only for deterministic or structural checks (schema completeness, label/reference consistency, forbidden internal-process patterns, package structure, placeholder detection, result-package completeness, notebook resume capabilities, and ledger consistency). Never let a script decide whether a theorem is mathematically correct, whether novelty exists, whether a citation semantically supports a claim, whether a mechanism is causal, or whether a venue quartile holds without live verification.

# Skill self-audit

Before redistributing this skill, run `scripts/audit_skill_integrity.py <skill-root>`, Python bytecode compilation over all scripts, `scripts/self_test.py`, and `unittest` discovery over `tests/`. Do not package if any deterministic check fails.

## Reproducibility, provenance, and visualization hardening

The supplementary protocols below extend core workflow gates without replacing official venue/author guidelines:

- **Source-status discipline:** load `references/reviewer_failure_evidence_library.md` for research/review/response. Author responses and AI-assisted internal reviewer drafts are not independent proof of completed corrections or editorial decisions.
- **Reproducibility:** load `references/reproducibility_and_statistics_gates.md`. Assign only observed R0-R4 levels; R2 regenerated figures/tables != R3 actual end-to-end rerun != R4 independent replication. Preserve environment, hashed raw files, splits, configuration, logs, artifacts, external access limits, and exact verification state. Use `scripts/audit_research_evidence.py` for deterministic manifest checks.
- **Metric/statistics:** maintain `assets/metric_registry.template.json` and run `scripts/audit_metric_registry.py` after filling. Require population, conditioning, numerator, denominator, undefined cases, unit, aggregation, and independent sample unit. Audit test information budgets separately from matched output coverage; report failed and infeasible settings, missing cells, multiplicity, and effect sizes.
- **Figures and diagrams:** load `references/scientific_visualization_designer.md` and `references/publisher_artwork_source_profiles.md` before figure design. Build Figure-RQ-Evidence plans, source CSV hashes, transformation records, and captions. Use `scripts/publication_figure.py` for supported plot-ready CSV schemas, `scripts/audit_figure_release.py` for file/provenance QA, and `scripts/audit_results_reconciliation.py` for explicitly mapped table/figure values. PDF/SVG/PNG plus script/plot CSV are research deliverables; inspect rendered figures manually at actual 1-/2-column print widths.
- **Theory, quantum, security:** load `references/theory_numeric_redteam.md`; attempt independent symbolic derivation, counterexamples, numerical invariants, model-simulator-QPU separation, threat validity, and resource-matched classical comparisons.
- **Survey and multi-round reviews:** load `references/review_revision_prisma_protocol.md`. Automated screening/review packets are not adjudicated reviews. Maintain `assets/reviewer_issue_ledger.template.json` and run `scripts/audit_reviewer_issue_ledger.py` for each round; only evidence verification closes a major concern.
- **Review readiness gate:** distinguish `EVIDENCE_PASS`, `PRESENTATION_PASS`, `FIGURE_VISUAL_PASS`, `REPRODUCIBILITY_R2`, `REPRODUCIBILITY_R3`, and `HUMAN_SUBMISSION_DECISION`. A result with `NOT_TESTED` root inputs must not be called submission-ready.
