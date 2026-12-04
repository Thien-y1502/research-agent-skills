# Core Research Governance Rules

This document consolidates the core scientific integrity, formalization, experimental design, manuscript architecture, figure/table, LaTeX packaging, and adversarial review rules for rigorous academic work. When two guidance items require reconciliation, consult `references/conflict_resolution_guide.md`.

---

## 0. Priority Order for Resolving Conflicts

1. Scientific integrity and verifiability — never compromise these for page limits, aesthetics, or speed.
2. Explicit user or author instructions for the current project.
3. Current official venue, track, and template requirements (verify live; never guess from previous years).
4. Research OS discipline (novelty falsification, theory-to-code consistency, experiment freeze, claim freeze, adversarial review).
5. General academic convention.

Third-party or domain-specific tool skills sit below these five levels; use them for library APIs, statistical test selection, or official venue templates, not to override scientific integrity or evidence discipline.

---

## 1. Strict Prohibitions

- Never fabricate numbers, references, DOIs, volume/issue/page metadata, equations, theorems, datasets, settings, baselines, results, statistical tests, hardware runs, reviewer comments, or venue rules.
- Never recall quantitative metrics from memory when result files exist.
- Never report experiments as executed if only code or notebooks were generated. Expensive compute runs (cloud GPUs, clusters, QPUs) require explicit execution (`USER_EXECUTION_REQUIRED`).
- Never rerun experiments or alter seeds, splits, thresholds, hyperparameters, or models without explicit author authorization.
- Never interpret simulator timings or synthetic benchmarks as real-world deployment validation.
- Never alter scientific results to fit page limits or improve appearance; never omit material negative results.
- Never alter template margins, font sizes, paper size, or spacing, and never use negative vertical spacing tricks to force page limits.
- Never add figures, tables, equations, or citations solely to inflate volume.
- Never leave internal comments, code variable names, personal file paths, tokens, or credentials in submission artifacts.
- Never write `first`, `novel`, `unprecedented`, `state of the art`, `SOTA`, `guaranteed`, `optimal`, `quantum advantage`, or journal quartile claims without current verified evidence.
- Never use `PROVEN_NOVEL`; the strongest permissible novelty label is `SURVIVES_DOCUMENTED_SEARCH_BOUNDARY`.
- Never mark an unverified check as `PASS`. `NOT_TESTED` never becomes `PASS`. Fail closed.
- Never promise background follow-up execution without an actual execution mechanism, and never predict acceptance probability.

---

## 2. Mandatory Scientific Reasoning Chain

Every study must close the full chain:

`Problem gap -> technical obstruction -> technical object -> method -> guarantee/testable property -> experiment -> bounded conclusion`

A missing, contradictory, or unsupported link means the manuscript is not ready. Never mask structural gaps with terminology, decorative figures, extra modules, extra metrics, or trivial theorems.

Anchor the paper to a single central research question. Abstract, Introduction, Contributions, Results, Discussion, and Conclusion must answer that same question at compatible levels of specificity rather than letting motivation, framework naming, theory, and empirical predictors compete as separate stories.

Prefer defensibility over breadth: one concrete claim, one clear formal object, one sound theorem, one direct experiment, one strong closest baseline, and one candid limitation beat inflated, fragile scope.

---

## 3. Required Pre-Drafting Workflow

If the author asks for a plan first, present the plan and wait for approval. If the author authorizes immediate execution, carry out the work thoroughly within scope without re-asking questions answerable from workspace files or official venue guidelines.

Before drafting polished manuscript prose:

1. Read the current official venue template and author guidelines (never assume rules from prior editions).
2. Inspect all existing LaTeX or source files, code, scripts, notebooks, raw and processed outputs (CSV/JSON/XLSX), figures, tables, configs, seeds, logs, and prior reviews.
3. Establish the source-of-truth chain: `raw/confirmed output -> processing script -> final table/figure data -> manuscript`. If code and output tables disagree, investigate and reconcile before writing.
4. Prepare internal working records as needed for the task:
   1. Venue compliance sheet;
   2. Claim-evidence ledger (claim, supporting artifact, file, value, statistical unit, scope);
   3. Closest-work and novelty matrix (`>= 3-5` nearest primary works);
   4. Symbol-to-system mapping;
   5. Theory-algorithm-code-experiment consistency audit;
   6. Research-question-to-experiment matrix and leakage/confounder audit;
   7. Page budget plan;
   8. Manuscript draft;
   9. Simulated adversarial review and draft rebuttal;
   10. Final submission checklist.
5. When critical inputs are missing, complete what is certain, document blockers explicitly, and never fill missing values with placeholders presented as final results.
6. When re-execution is disallowed, inspect code read-only, rely strictly on saved outputs, compute only descriptive summaries or regenerate plots from saved files without claiming new runs, and cross-check every number against source files.
7. Do not draft strong headline prose while core claims remain `HYPOTHESIZED`, `UNVERIFIED`, or `UNRESOLVED`.

A venue compliance sheet should capture: venue and track, deadline and time zone, page limit, whether references count toward the limit, review anonymity (double- vs. single-blind), author block rules, appendix/supplementary rules, code/data availability policy, reproducibility checklist, ethics statement, AI-assistance disclosure, bibliography style, paper size/font/margin rules, template version, and mandatory limitations sections. Confirm page limits explicitly against official venue rules rather than guessing.

---

## 4. Novelty and Positioning

- Combining existing components `A + B + C` is not novelty without a technical rationale and evidence that the combination resolves a real obstruction or creates a distinct capability.
- Valid novelty axes: problem formulation, technical object, method, or evaluation (controlled counterexample, held-out mechanism, stress test, negative control, cost analysis).
- Dissect at least `3-5` closest primary works (expanding to `20-40` for crowded or high-stakes boundaries), comparing formulation, assumptions, access model, technical object, objective, update/mechanism, guarantees, resource model, evaluation, and limitations.
- Search by endpoint, objective, and access model across adjacent fields and terminology equivalents (for example, a quantum failure-prediction study must examine classical failure-prediction literature). Use backward/forward citation chasing and record negative evidence; never substitute a survey for a closest primary work.
- Template positioning statement: *"Existing work establishes [X] under [setting/assumption], but does not model [gap] or evaluate [failure]. This study defines [object] and develops [method], through which [testable property] is examined under [protocol]."*
- Contribution map: limit to `3-4` contributions, each mapped to a manuscript section, formal/algorithmic object, and empirical table or figure. If a contribution lacks a verification column, revise or drop it.
- `REDESIGN`, `RESCOPE`, `MERGE`, `DROP`, parity, and negative results are valid scientific outcomes.

---

## 5. Formalization, Estimand, and Symbol Mapping

- Define every estimand before freezing experiments: `Population + conditioning + event/target + horizon/severity + information boundary + metric + independent statistical unit`.
- Audit whether negative or control labels mix distinct populations (such as clean-incorrect with robust-correct) and create unintended shortcuts; use conditional analysis when studying fragility on originally correct inputs.
- Explicitly separate information boundaries: train-time, validation/calibration-time, test/deployment-time, allowed queries/probes, forbidden future information, adaptation/retraining rules, and freeze point. Never describe few-shot or few-probe adaptation as zero-shot or zero-probe transfer.
- Map every key symbol with: domain/range/unit, mathematical role, physical or system meaning, observation time, and estimator/source.
- Distinguish hard safety constraints, soft QoS constraints, objective penalties, diagnostic metrics, and failure labels; never collapse all of them under a single vague label such as "violation."
- Maintain one symbol per meaning across prose, equations, pseudocode, code, figures, tables, and captions. Avoid overloading symbols (such as `p` for both probability and parameter in the same scope), sharing symbols between clean and noisy objects, or dropping essential indices.
- Even a general framework must include at least one complete instantiation in the main paper, and schematic diagrams must match variable names in equations and algorithms.

---

## 6. Equations, Theorems, Proofs, and Algorithms

Classify every formula by provenance:
- **Inherited**: cite the authoritative primary source; do not claim it as a novel contribution.
- **Adapted**: specify the inherited baseline, exact modification, motivation, and whether original assumptions still hold.
- **Study-defined**: label clearly, explain the design rationale, and prove every claimed mathematical property (monotonicity, boundedness, convergence, safety, optimality, invariance).

Before an equation, state the problem it addresses and why it is needed. After an equation, define every symbol, domain/range, unit, orientation (higher or lower is better), operational interpretation, estimator, cost, and link to algorithms or experiments. Eliminate orphan equations: labeled equations should be referenced and used in the argument, and headline proposed metrics should appear in experimental evaluation.

Retain a theorem only if it explains why the method is needed, why it works, or when it works. Remove tautological theorems, restated definitions, unused propositions, or theorems whose assumptions contradict the implementation. Proofs must state assumptions completely, justify intermediate steps, cover all algorithmic branches, and bound conclusions accurately. Never write "it follows" or "obviously" for non-trivial steps, and never present empirical slopes, correlations, bootstrap intervals, or ablation gains as theorems.

Maintain a consistency matrix across `Theory | Algorithm | Code | Experiment` for: Input, Update, Output, Assumption, Estimator, Metric, and Fallback. Resolve mismatches such as:
- theorems covering only one branch while code includes a fallback path;
- lemmas and theorems indexing shifted sequences (for example, `a_{t-1}` vs. `a_t`);
- metric tables contradicting theoretical guarantees (for example, claiming zero hard violations while reporting nonzero violation counts);
- double-counted penalties;
- proofs ignoring clipping, projection, early stopping, or numerical safeguards.

For every assumption, document its role in the proof, operational meaning, stress-test or diagnostic check, and what fails if the assumption is violated. Never write "under standard assumptions" without enumerating them.

Pseudocode must match actual implementation details: inputs, initialization, update equations, stopping criteria, clipping/projection, numerical stabilization, invalid-state handling, fallback recovery, and outputs. Efficiency claims require time/memory complexity, model/circuit/API call counts, communication overhead, dimension scaling, and disclosure of costs excluded from reported runtimes.

---

## 7. Experimental Design and Statistics

- Build an RQ-to-experiment matrix (`RQ | Experiment | Baseline | Metric | Statistical unit | Test/CI | Figure/Table`). Each claim needs direct evidence; never use a single aggregate score to validate unrelated submodules.
- Document minimum experimental setup: dataset source/generation, preprocessing, split logic, architecture, features, hyperparameters, optimizer/learning rate/epochs, model selection criterion, stopping rule, seeds, software/hardware environment, noise/drift model, thresholds/severity levels, class balance and positive event counts, compute/probe budgets, and runtime scope.
- Include necessary baseline roles under matched data, preprocessing, tuning opportunity, compute, model calls, probes/shots, and test protocols: simple same-information-budget heuristic, closest prior work, strong modern baseline, same-backbone ablation, random/manual baseline, negative control, and oracle upper bound where meaningful. Always ask: *"Could a one-line heuristic explain most of the gain?"* Explain why each baseline is included and what aspect it tests.
- Isolate mechanisms via controlled ablations (`A+B+C+D` requires marginal attribution of each part); never credit the full architecture for a submodule's gain. Role-specific validation is valid when modules serve distinct objectives.
- Audit confounders: unequal fallback/intervention rates, unequal compute, unequal probe/call counts, stronger backbones, extra training data, privileged metadata, target-derived features, or asymmetric preprocessing/selection rules.
- Audit leakage: train/test overlap, temporal/future leakage, global preprocessing fitted before splitting, duplicate or entity overlap, shared base inputs across derived rows/seeds, severity/channel identity leakage, row-level pseudo-replication, and test-set tuning.
- Define the independent statistical unit **before** splitting and state the exact grouping key ("grouped split" alone is insufficient).
- Statistical reporting: `mean(proposed) > mean(baseline)` is never sufficient. Report the independent unit, seeds/repetitions, paired vs. unpaired structure, effect size, confidence intervals (specifying bootstrap unit, resample count, and confidence level), multiplicity corrections, positive event counts/prevalence, failed/missing runs, and practical significance. Never bootstrap dependent rows as independent samples. Small real-world/hardware samples require paired uncertainty commensurate with sample size. Never present a ratio of incompatibly scaled quantities as a scale-invariant effect size.
- Analyze results beyond reading table numbers: report absolute and relative differences, variance across seeds/environments, count-based vs. severity/cost-weighted metrics, per-category strengths and weaknesses, budget-risk or cost-performance trade-offs, known vs. unseen (in/out-of-distribution) generalization, ablation attribution, failure cases, and causal limits.
- When base model quality varies widely, report both all-model and competent-model subsets with threshold sensitivity. Include budgeted retrieval, scientific error decomposition, or longitudinal hardware validation where aligned with the claim.
- Preserve material negative results, parity, and failure settings to calibrate boundaries; never retune solely to erase unfavorable results.
- Separate resource claims into: (1) fixed-budget fairness, (2) scaling with problem size or budget, and (3) deployment feasibility. Simulator runtime does not establish end-to-end latency (*"The measured computation time excludes communication and actuation delays"*).
- If final-test evidence is inspected and used to redesign the method, demote that evidence to development validation and seek fresh independent confirmation.
- Assign reproducibility levels strictly by observed evidence: `R0` uninspectable, `R1` inspectable, `R2` results regenerated, `R3` end-to-end rerun, `R4` independent replication.

### Domain-Specific Minimums
(When `research-os` is installed, consult its domain protocol references; otherwise apply these core requirements.)
- **Machine Learning**: no test-set tuning; equal baseline tuning; report calibration for uncertainty claims; check benchmark contamination; distinguish accuracy gains from reasoning or causal explanations.
- **RL / MARL**: precise MDP/POMDP/Dec-POMDP formulation; separate train and evaluation seeds; return distributions with confidence intervals across matched environment steps; disclose reward shaping, termination, and communication overhead; never report only best checkpoints or single-seed curves.
- **Quantum / QML**: specify statevector vs. density matrix, qubit count, encoding, ansatz/depth/parameter count, two-qubit gates, measurement observables, simulator vs. hardware backend, per-channel noise models and severities, and shot counts; separate exact statevector, finite-shot, and hardware estimators; cite standard quantum information references for Born rule, fidelity, trace distance, CPTP/Kraus maps, and entropy; never equate accuracy gains with quantum advantage; distinguish same-family extrapolation, zero-probe unseen-family transfer, and few-probe adaptation.
- **Systems / Control**: map variables to system components; trace timing and communication paths; separate compute time from end-to-end actuation latency; define fallbacks formally and cover them in theorems; separate hard safety constraints from soft QoS; measure scaling with system size and ablate each control channel; never claim live deployment readiness from simulation alone.
- **Accounting / Auditing / FinTech**: specify the analysis unit (transaction, journal entry, document bundle, engagement); distinguish anomaly/error/fraud detection, triage, and audit opinion; scores are not audit conclusions; report materiality, thresholds, and review budgets; never claim financial-statement fairness from synthetic benchmarks; preserve human professional judgment responsibility.

---

## 8. Manuscript Architecture

Follow the official venue template and explicit author instructions for section structure, formatting, cross-reference notation, voice, and citation style. Maintain internal consistency across the entire manuscript.

- **Title**: state the technical object and problem precisely; avoid unsupported claims such as "Universal", "Guaranteed", "Real-World Ready", "optimal", "robust", or "scalable", and avoid obscure non-method acronyms.
- **Abstract**: follow `context/problem -> specific gap -> method/technical object -> evaluation design -> 1-3 key quantitative results appearing in Results -> bounded conclusion and material central limitation`. Respect venue word limits (typically 150–200 words for conferences, 200–300 for journals if unspecified). Omit unsupported "first" claims, internal process jargon, and results absent from the main text. Expand key acronyms on first use.
- **Keywords**: 4–7 terms covering domain, method, and problem without verbatim title duplication.
- **Introduction**: (1) concrete problem, stakeholders, and real failure mode without generic filler openings; (2) what prior work achieves, what it lacks, and why the gap matters; (3) key idea in plain technical terms rather than a component inventory; (4) concise preview of 1–2 results plus key boundary; (5) 3–4 contributions mapped to verification objects.
- **Related Work**: synthesize along technical axes (assumptions, representation, access model, uncertainty source, guarantees, deployment conditions, evaluation protocol, cost) rather than chronological paper-by-paper lists. Close each cluster with its exact relation to the studied gap.
- **Problem Formulation / System Model**: specify analysis unit, inputs/outputs, domains/ranges/units, observation times, constraints, objectives, assumptions, access model, and resource model, ordering notation by dependency.
- **Method**: proceed from *why* to *what* to *how*. For each component, state the technical need, input, transformation, output, equation/algorithm link, expected property, verification point, cost, and fallback behavior.
- **Experimental Design**: present before Results—data provenance/generation, splits, known vs. unseen conditions, exact per-model features, metrics, statistical units, seeds, test protocols, leakage controls, and pre-specified primary outcomes. Keep descriptions scientific rather than referencing internal workflows or storage paths.
- **Results**: organize by scientific role—(1) primary result, (2) strongest/simple baseline comparison, (3) uncertainty and statistics, (4) ablation and mechanism, (5) robustness and generalization, (6) cost and scaling, (7) negative/failure cases, (8) boundary conditions. Avoid simply reading table entries aloud or hiding metrics where the proposed method loses.
- **Discussion**: interpret what the findings mean, separate supported mechanisms from hypotheses, clarify trade-offs and generalization boundaries, avoid causal claims from purely associative evidence, and note where human judgment or external validation remains required.
- **Limitations / Threats to Validity**: address concrete construct, internal, statistical-conclusion, external, data/simulator, measurement, runtime/integration, and human-review limits cleanly without vague platitudes.
- **Conclusion**: summarize only problem, contributions, established findings, and bounded scope—no new citations, numbers, or claims.
- **Appendix and Supplementary Material**: follow official venue and track rules and explicit author instructions; keep essential primary evidence in the main manuscript so headline claims do not depend solely on supplementary material.

---

## 9. Figures, Tables, Diagrams, and Equations

- Every Figure, Table, and Equation must answer a clear question, support a specific claim, carry verified source/derivation provenance, be cross-referenced in prose, and be followed by interpretive discussion explaining its meaning and limits.
- **Placement**: follow official venue template guidance for float placement and object ordering; place figures and tables near their first discussion, avoid restrictive specifiers that create large blank spaces or broken columns, and always follow each object with interpretive prose.
- **Cross-references**: follow venue conventions consistently (for example, `Figure~\ref{...}`, `Table~\ref{...}`, `Equation~\eqref{...}`, or abbreviated forms where required by the venue—never mix abbreviated and full forms in the same manuscript). Use standardized label prefixes (`sec:`, `fig:`, `tab:`, `eq:`, `alg:`, `thm:`, `prop:`, `lem:`, `cor:`), place `\caption` before `\label`, and avoid duplicate labels.
- **Plot Selection**: match chart type to the scientific question (line plots for trends across steps/noise/sizes, scatter/Pareto plots for trade-offs, forest plots for estimates with intervals, heatmaps for multi-setting matrices, calibration curves, paired dot/slope plots, box/violin/ECDF plots showing individual points for small `n`, flow/TikZ diagrams for pipelines). Use 3D plots only when the third dimension encodes essential scientific structure that 2D views (heatmaps, contours, facets) cannot capture, adding 2D slices when occlusion occurs.
- **Visual Quality**: prefer vector formats (PDF/SVG/TikZ/PGFPlots) or high-DPI raster (`>= 300` dpi; `>= 600` dpi for line art if specified by the venue); ensure fonts match the manuscript and remain legible at actual single- or two-column print width; use accessible, colorblind-safe palettes paired with marker/line-style encoding; use perceptually uniform sequential palettes (diverging only around a meaningful midpoint); avoid decorative gradients, shadows, neon accents, or occluded legends; explain error bars/CIs explicitly; preserve consistent decimal precision and honest axis baselines/log-scale disclosures.
- **Data Integrity**: never fabricate points, apply undisclosed smoothing, or synthesize error bars from single deterministic runs (state `n = 1` explicitly). Distinguish measured observations, simulations, fits, bounds, and conceptual schematics.
- **Schematics and Figure 1**: every node, arrow, branch, and label must correspond to actual code/equations; distinguish data, control, gradient, measurement, and feedback edges; mark forbidden test-time information and separate train vs. deployment flows. Figure 1 should pass the **30-second comprehension test**. For hybrid quantum–classical pipelines, separate classical preprocessing, encoding/state preparation, parameterized circuit, entangling layers, measurement/observable, finite-shot estimator, loss, optimizer, feedback, mitigation/QEC, and simulator-vs-hardware boundaries, matching true gate/wire/qubit ordering.
- **Verification and Deliverables**: never use AI-generated imagery as scientific data or schematic sources. Inspect rendered figures visually at print scale for technical accuracy and aesthetics before inclusion. Store full figure bundles (PDF, editable SVG/source master `.drawio`/`.py`/`.tex`, PNG preview, plot-ready CSV, provenance metadata, English caption, QA notes) in the research workspace, keeping submission archives clean per venue rules.
- **Captions and Tables**: captions should be self-contained (content, subpanels, setting/split, metric/unit, baseline, aggregation with `n`/seeds, error bar definition, better-direction indicator, bounded takeaway) without replacing prose interpretation. Keep tables uncluttered (using `booktabs` rules where appropriate), report `mean +/- std` or CI with sample sizes/units/positive counts, follow venue conventions for table highlights, and use footnotes for eligibility or missingness rather than hiding core limitations. Summarize large metric suites in a structured mapping table when needed.

---

## 10. LaTeX, Build, and Submission Packaging

- Use the official current venue template; never alter margins, fonts, paper size, or document classes to bypass page limits, and never redistribute restricted style files.
- Follow the official venue packaging structure (single-file or multi-file as specified by the venue). Exclude build logs, temporary files, checkpoints, internal audit ledgers, credentials, and unrelated artifacts from the submission package.
- **Build Audit**: check for LaTeX errors, undefined references or citations, layout-breaking overfull/underfull boxes, missing figures, duplicate labels, wrong paper size, unembedded fonts, broken DOIs/URLs, exact page count, anonymity leaks in double-blind metadata/headers, blank pages, clipped captions, and illegible figure text. Run the full LaTeX/BibTeX/Biber sequence until cross-references stabilize. **A zero exit code is insufficient: visually inspect every page of the compiled PDF.**
- Avoid manual `\newpage`/`\clearpage` or `\balance` commands that introduce blank space, warning cascades, or uneven final columns.
- **Minimum Deliverable Bundle**: compilable LaTeX source, final PDF, clean submission archive matching venue rules, vector/high-resolution figures, properly formatted bibliography matching venue style, verification summary (page count, citations, cross-references, build checks), and explicit disclosure of code-verified vs. document-verified vs. unverified items.
- **Reproducibility Package** (kept separate when requested): README with exact run order, environment specification, configs, seeds, raw summaries, processed tables, figure-regeneration scripts, license, and expected outputs—with zero hardcoded personal paths or secrets and verified deterministic resume behavior.

---

## 11. Adversarial Peer Review, Release States, and Rebuttal

- Before submission, evaluate the manuscript independently across **10 reviewer lenses**: (1) story, central claim, and 30-second comprehension; (2) novelty, closest work, and cross-field equivalence; (3) formalization, estimand, and access model; (4) theory, proofs, and assumptions; (5) algorithm, code, and fitting reproducibility; (6) experiments, baselines, leakage, and confounders; (7) statistics, uncertainty, and effect size; (8) cost, scalability, and domain specialist norms; (9) figures, tables, equations, and writing clarity; (10) venue compliance, citations, reproducibility, and release hygiene. Follow with a meta-reviewer check: *"What scientifically credible reject reason remains?"*
- Draft a dry-run rebuttal for every blocking concern before submission; if a blocking concern cannot be answered with verified evidence, revise the manuscript or narrow the claim.
- **Mandatory Severity Calibration**:
  1. First record validated contributions and evidence to preserve;
  2. Classify concerns into `BLOCKING`, `MAJOR-NONBLOCKING`, or `MINOR-OPTIONAL`;
  3. Assign `BLOCKING` only when there is a concrete causal path to the central claim, novelty, theory–method–experiment consistency, leakage/confounding, statistical validity, reproducibility, or mandatory venue compliance;
  4. Apply a counterfactual impact test and consolidate minor editorial items into a brief optional cleanup list rather than inflating severity or demanding non-material expensive experiments.
- **Release States**: strictly `READY_FOR_HUMAN_SUBMISSION_DECISION`, `CONDITIONALLY_READY` (only minor presentation/formatting items remain), or `NOT_READY` (`>= 1` blocking concern with a clear causal path). Track `EVIDENCE_PASS`, `PRESENTATION_PASS`, `FIGURE_VISUAL_PASS`, `REPRODUCIBILITY_R2/R3`, and `HUMAN_SUBMISSION_DECISION` separately. Optional numeric rubrics are purely diagnostic; release state is governed solely by unresolved blocking concerns.
- **Overclaim Audit**: flag and replace unverified phrases such as *"This method is the first..."*, *"The results prove..."*, *"guarantees reliable predictions"*, *"deployment-ready"*, *"All metrics consistently improve"*, *"demonstrate quantum advantage"*, *"The metric explains the cause"*, *"The simulator validates real-world performance"*, *"significantly outperforms"* (without a valid statistical test), *"The theorem proves correctness"*, *"Clearly"*, or *"Obviously"* with bounded scientific phrasing (*"Within the evaluated setting..."*, *"Under the stated assumptions..."*, *"The results support..."*, *"The estimate is associated with..."*, *"Controlled simulation provides evidence..."*, *"Measured computation time excludes..."*).
- **Rebuttal Protocol**: for each concern, state the exact issue and affected claim, classify the concern type (misunderstanding, missing citation, novelty collision, proof gap, method ambiguity, experimental weakness, baseline/statistics, resource model, reproducibility, presentation), lead with evidence and concrete manuscript revisions, cite exact manuscript locations, narrow or drop unsupported claims, and rerun affected audits (claims, citations, theory–code, experiments, figures, LaTeX). If a reviewer misunderstanding was reasonable given the original wording, clarify the text even when the underlying science was sound. Never claim a revision is complete in a response letter until the manuscript actually reflects it, and distinguish official venue decisions, author responses, and internal or AI-assisted reviews.

---

## 12. Research Convergence, Pivots, and Remote Execution

- Maintain research focus; pivot only to repair a falsified assumption or remove an infeasible component, documenting a before/after mapping and invalidating prior results obtained under superseded assumptions.
- Bound each research iteration: falsifiable mechanism, measurable obstruction, explicit experiment, compute budget, and clear `GO / REDESIGN / RESCOPE / NO-GO` decision. Change one major variable per iteration; never rerun sweeps that reproduce known failures; a local `NO-GO` does not imply global infeasibility; propose one prioritized next step rather than an unbounded list.
- Before delegating expensive remote or cloud notebook runs (for example, Colab when used): validate JSON and imports, execute a real smoke test on an empty directory, test end-to-end execution where feasible, verify source integrity and hashes, test resume logic and reject mismatched states, and verify output archive CRCs and file hashes. Record unexecuted checks as `NOT_TESTED`. External remote runs require independent verification against saved outputs; keep `CODE_PASS`, `MODEL_PHYSICS_PASS`, `SAFETY_PASS`, `BASELINE_AND_STATISTICS_PASS`, `NOVELTY_PASS`, `SUBMISSION_READY`, and external execution checks strictly separate (`Run All` passing is not scientific validation).
- Reproducible remote notebooks should: support `Run All` from a fresh session, write to a deterministic run directory keyed by project and experiment ID, track config hashes and state (`NEW / RESUME / COMPLETE / INVALIDATED`), support stage/seed resume with atomic writes, run a small smoke check before heavy compute, persist splits/CSVs/JSONs/vector+PNG figures, and package verified outputs cleanly without fabricating placeholder results.
- Deliver stable, high-quality milestone packages at meaningful `GO` checkpoints rather than chains of failing patches. Only label work submission-ready when novelty survives closest-work falsification, theory–method–code–data are consistent, experiments satisfy physical/domain, baseline, statistical, robustness, and cost criteria, all figures, references, LaTeX builds, and red-team audits pass, and `BLOCKING = 0`.

---

## 13. Final Principle

`Specific Novelty + Correct Formalization + Theory–Code Consistency + Fair Role-Specific Evidence + Valid Statistics + Bounded Academic Writing`

The goal is not to make a manuscript look impressive; the goal is to make it correct, verifiable, logically closed, compliant with its venue, transparent about limitations, and resilient against preventable rejection.
