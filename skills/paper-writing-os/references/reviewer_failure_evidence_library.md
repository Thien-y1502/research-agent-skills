# Reviewer-derived failure knowledge base

## Contents

- [How to use](#how-to-use)
- [Evidence provenance note](#evidence-provenance-note)
- [Prevention cases RF-01--RF-22](#prevention-cases-root-cause---mandatory-control---required-evidence)
- [Mandatory red-team process](#mandatory-red-team-process)

## How to use

This is a **pre-submission prevention matrix**, not a universal verdict on any individual study. Read alongside actual reviewer files, rebuttal letters, raw results and subsequent manuscripts. Mark each review source as `EXTERNAL_EDITORIAL`, `INDEPENDENT_HUMAN`, `INTERNAL_REVIEW`, `AI_ASSISTED_DRAFT`, or `AUTHOR_RESPONSE`. An author's response documents what authors said they changed, **not independent verification that they changed or fixed it**. Never upgrade `CODE_READY` to `EXPERIMENT_VERIFIED` or `RESULT_VERIFIED` without executed evidence. Never describe an internal exercise as an official editorial decision.

## Evidence provenance note

The prevention cases RF-01 through RF-22 below distill recurring methodological, statistical, formalization, and reporting failure modes observed across anonymized internal and external peer-review rounds, author-response audits, and independent methodological reviews. Source existence does not imply that any underlying experiment records were exhaustively audited; when applying a lesson to an active manuscript, inspect the exact source version, record its epistemic status, and state any remaining verification gaps explicitly.

## Prevention cases: root cause -> mandatory control -> required evidence

### RF-01: Incorrect effective study split or information access
- **Root cause:** clean reference/calibration, attack development, policy validation and untouched test are described as the same 'validation' stage; target outcomes leak into deployment semantics.
- **Control:** produce stage DAG, row/entity IDs per stage, transformation-fit partition, access-to-label matrix and precommitted policy hash; separate calibration versus attack-aware threshold/policy selection.
- **Evidence:** stage manifests, overlap assertions, code paths, stage-specific algorithm, test hash, records of tuning decisions. A nominal five-way split does not by itself prove disjoint original entities or absence of temporal leakage.

### RF-02: Spurious 'better risk' from higher abstention
- **Root cause:** selective decision systems operate at different release/coverage or triage budgets.
- **Control:** report native deployment points as context and compare at matched release/abstention coverage or risk--coverage tradeoffs. Record attacked release fraction, conditional success and clean/class-conditional utility.
- **Evidence:** per-method raw decision traces and budget-matched paired results, not just one convenient point.

### RF-03: Same action budget but unequal information budget
- **Root cause:** proposed system selects attack-aware thresholds while baseline sees only clean validation.
- **Control:** audit dataset, labels, attacked validation access, probes, model queries, calibration, compute, tuning and class knowledge for *every* comparator. Match or explicitly describe non-parity; matched coverage alone is **not** an equal-information causal control.
- **Evidence:** budget/access table plus baseline methods/configs.

### RF-04: Calibration theorem silently transferred to altered pipeline
- **Root cause:** score fitted/normalized on calibration, conditional ranks selected adaptively, or system policy tuned on validation, while standard fixed-score exchangeability guarantee is quoted unqualified.
- **Control:** assumption-to-code trace; characterize selected/conditional recalibration, leakage or group dependence; independently prove valid guarantee or demote to descriptive empirical calibration.
- **Evidence:** theorem conditions, split logic, score construction, exchangeability/coverage check, explicit boundary.

### RF-05: Algorithm omitted critical branches
- **Root cause:** score pre/post repair, tie-breaking, grid enumeration, fallbacks, infeasible points, clipping, invalid states are not disclosed.
- **Control:** enumerate ALL decision branches in Algorithm and implementation map, including pre/post intervention ordering, deterministic ties, zero denominator and 'no feasible policy' cases.
- **Evidence:** source-code section, parameter table and targeted branch tests.

### RF-06: Infeasible budget concealed by nominal constraint
- **Root cause:** small policy-validation partition fails to find a feasible configuration but an output is still returned.
- **Control:** record feasibility flag and failover criterion for every run; separately report validation feasibility and realized independent-test constraint gaps.
- **Evidence:** all-run feasibility table, sample counts, uncertainty, fallback rule. Do not silently reset on final test.

### RF-07: Metric denominator and aggregation mismatches
- **Root cause:** conditional ratio undefined for zero released attacks; average of products mistaken for product of averages; counts silently change between outcomes.
- **Control:** metric registry defining population, event, conditioning, numerator/denominator, zero-denominator handling, run-level aggregation and independent unit.
- **Evidence:** per-run counts, identities checked at the correct granularity, raw and aggregated tables.

### RF-08: Figure/table data divergence
- **Root cause:** plots use older summaries, incompatible normalizations, omitted attack modes, or best-run illustrations rather than final complete records.
- **Control:** regenerate every panel from a declared immutable snapshot; version/hash processed CSV and plotting config; reconcile figure and table with the same source and aggregation.
- **Evidence:** figure spec and Figure--RQ--Evidence mapping, PDF/SVG/PNG plus source data, script and matching aggregate checks. A plotted ECDF of unrelated quantities may not be labelled a validity diagnostic.

### RF-09: Reviewer-requested comparison only in prose
- **Root cause:** main paper displays one convenient baseline, all runs are not accessible, tests/effects not supplied.
- **Control:** full eligible comparator matrix; label duplicate/derivative baselines; report adjusted test statistics, uncertainty, effect size and paired-unit counts, with compact main text and authorized supplementary tables.
- **Evidence:** machine-readable full rows and exact tests. Do not count duplicate independent tests twice.

### RF-10: Adaptive stress overdescribed as worst-case optimization
- **Root cause:** finite candidate-grid or query-limited search is described as unconstrained adaptive whitebox robustness.
- **Control:** state objective, queries, proposal family, initialization, access assumptions, stopping and search limitation.
- **Evidence:** per-query budget and run traces; call it bounded stress unless broader adversarial coverage was proven.

### RF-11: Held-out configuration mistaken for unseen attack family
- **Root cause:** new seeds or parameters within a known generator are generalized to different families.
- **Control:** name the held-out axis (seed, subject, family, environment, timeframe) and test outside-family claims separately.
- **Evidence:** split provenance plus held-out definitions and confidence intervals.

### RF-12: Missing observations filled from adjacent experiments
- **Root cause:** no-defense predictions were not archived for a new holdout, but a convenient ordinary-test number was available.
- **Control:** mark `NOT_MEASURED` instead of interpolating, borrowing or reconstructing without valid source.
- **Evidence:** explicit missingness and what experiment would be needed.

### RF-13: Runtime overreach
- **Root cause:** notebook wall time presented as online latency; no equipment identity or component breakdown.
- **Control:** separate training, preprocessing, inference, storage/audit writing, synchronization and warm-up; record device, load, repeats and timed scope.
- **Evidence:** raw timer/profiler logs or restrict conclusion to measured wall-clock scope.

### RF-14: Stochastic explainer noise mistaken for shift effect
- **Root cause:** fresh random draws for clean and transformed explanations; shift perturbations weaker/stronger than controls.
- **Control:** identity re-evaluation, common random numbers when appropriate, repeated seeds, matched perturbation magnitude and deterministic/stochastic subgroup analyses.
- **Evidence:** noise-floor estimates and matched-control effect sizes with dependence-aware uncertainty.

### RF-15: Evaluation changes target population
- **Root cause:** full-test classification BA contrasted with explanation stability from selected correctly classified subset; original rows repeated across explainers.
- **Control:** compare outcomes on same source cases and measurement scales; keep full-test results as contextual; define retention/selection fraction and cluster by original case/model/seed.
- **Evidence:** instance ID lineage, per-unit paired records, cluster bootstrap or justified hierarchical model.

### RF-16: Physically impossible, invalid or off-manifold perturbation
- **Root cause:** categorical/binary inputs linearly interpolated to forbidden values; simulated shift called deployment-valid.
- **Control:** separate numerical stress from problem-space-valid shifts, threat model and feasibility constraints; include natural distribution shift when claiming operational relevance.
- **Evidence:** validator for admissible states/actions and domain-appropriate real-world shift.

### RF-17: Arithmetic, theorem or dynamical-system error
- **Root cause:** reported Jacobian/eigenvalues inconsistent with formulas; local equilibrium property generalized over a family; exact first integral overlooked.
- **Control:** symbolic/numerical independent derivation, exhaustive microcases when feasible, exact/finite precision distinction, domain and quantifier check, counterexamples and invariant search.
- **Evidence:** executable verification script and proof with stated conditions; derived diagrams may not substitute for proof.

### RF-18: Accuracy or randomness metrics treated as security proof
- **Root cause:** image entropy, histogram, NPCR/UACI, etc. interpreted as resistance to chosen-plaintext/ciphertext attacks or key security.
- **Control:** distinguish descriptive diffusion/statistical properties, established security definitions, threat model and demonstrated cryptanalysis.
- **Evidence:** concrete attack analysis/guarantee under specified assumptions, not ornamental metrics.

### RF-19: Formatted article passes while raw evidence is absent
- **Root cause:** compile/style/structure validators pass but result archive, split manifests or executed notebooks are missing.
- **Control:** separate `PRESENTATION_PASS`, `EVIDENCE_PASS`, `INDEPENDENT_EXECUTION_VERIFIED`; block manuscript result freeze if empirical outputs absent or untraceable.
- **Evidence:** complete artifact manifest with reproducibility levels R1--R4.

### RF-20: Survey auto-extraction confused with human adjudication
- **Root cause:** generated bibliographic cards, PRISMA counts or reviewer packets treated as independent human-reviewed evidence.
- **Control:** search-log version, dedupe mapping, reviewer identity, screening decisions, inclusion/exclusion code, adjudication, evidence passages with page coordinates, status per decision.
- **Evidence:** filled human review sheets and reconciled PRISMA arithmetic. Do not declare an automated pre-review sheet 'independently human validated'.

### RF-21: Novelty collapse through elementary equivalence
- **Root cause:** symmetric/antisymmetric decomposition or classic operator restated as a new theorem, close prior work ignored, basic module mixing treated as methodological invention.
- **Control:** prove substantive difference via closest-work matrix, reparameterization/limiting-case/cross-field equivalence attacks and a kill experiment for distinguishing mechanisms.
- **Evidence:** documented search and counterexample/microcase, not rhetorical novelty.

### RF-22: Editorial metadata and revision tracking mismatch
- **Root cause:** response letter, title page, clean/marked manuscript, supplementary tables and submission portal carry different title/reference count or outdated color markup.
- **Control:** revision-diff ledger and end-to-end consistency check of title, abstract, author metadata, figures, tables, DOI and locations; disclose portal edits not performed by tooling.
- **Evidence:** editable clean+marked copies when requested, point-by-point responses and final checklist.

## Mandatory red-team process

For every submission or formal review, select all applicable cases above and create a reviewer-issue ledger with: `id`, `source_kind`, `scientific_scope`, `exact_text_location`, `issue`, `root_cause`, `affected_result`, `severity`, `evidence`, `fix`, `tests`, `decision`, `state`, `residual_risk`. Minor editorial changes cannot close a major evidence blocker. Require independent reinspection of every allegedly closed major point and rerun all affected figure/table/statistics checks after revisions.
