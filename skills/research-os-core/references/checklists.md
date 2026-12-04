# Consolidated Research Checklists and Integrity Gates

Use these checklists for systematic verification; checklists support rather than replace scientific reasoning. Record each item as `PASS`, `FAIL`, `NOT_TESTED`, or `N/A` alongside concrete evidence.

## A. Pre-Writing Checklist

### Venue and Scope
- [ ] Target venue, track, deadline, and time zone verified from current official guidelines.
- [ ] Current author guidelines and official template read; page limit and whether references count toward the limit explicitly confirmed.
- [ ] Anonymity rules, appendix/supplementary rules, AI-assistance disclosure, ethics requirements, and reproducibility checklists confirmed.
- [ ] Single central research question defined; one main contribution anchored; total contributions `<= 3-4`.
- [ ] Claims scoped and bounded from the outset.

### Evidence
- [ ] All relevant source code, scripts, notebooks, and saved outputs inspected; zero numbers recalled from memory.
- [ ] Claim-evidence ledger and source-of-truth chain established.
- [ ] Material negative results and failure cases recorded.

### Literature
- [ ] Closest-work matrix built with `3-5` nearest primary works (`20-40` for high-stakes or crowded boundaries); surveys not used as substitutes for primary work.
- [ ] Literature searched by endpoint/objective/access model, adjacent fields, and terminology equivalents.
- [ ] Primary peer-reviewed archival sources prioritized; preprint status explicitly noted when an unaccepted preprint is unavoidable.
- [ ] Relevant primary literature from the target venue and closest baselines verified; all DOIs and metadata checked against authoritative publisher/Crossref sources; no landing-page citations or unverified "first" claims.

### Method and Theory
- [ ] Symbol-to-system mapping complete; every key variable has source, domain/range, unit, and observation time.
- [ ] Every formula classified as inherited, adapted, or study-defined; claimed properties of study-defined formulas proved.
- [ ] Formula-to-code and algorithm-to-implementation consistency verified (including fallbacks, clipping, projections, early stopping).
- [ ] Every assumption states its proof role, operational meaning, check/stress-test, and failure consequence.
- [ ] Every metric defines domain, range, orientation, operational meaning, estimator, and compute/acquisition cost.

### Experimental Design
- [ ] Every research question has a direct experiment; RQ-to-experiment matrix complete.
- [ ] Baselines cover required roles (simple same-budget heuristic, closest prior work, strong modern baseline, same-backbone ablation, negative control, oracle where meaningful).
- [ ] Ablations isolate individual components; full architecture does not borrow credit from a submodule.
- [ ] Zero leakage (train/test, temporal/future, global preprocessing, entity overlap, probe/target shortcuts) and no unexplained confounders.
- [ ] Independent statistical unit and exact grouping key stated prior to splitting; seeds, CIs, class balance, and positive event counts reported.
- [ ] Experiment contract frozen before final test evaluation.

---

## B. Pre-Submission Checklist

### Claim Audit
- [ ] Every number in the Abstract appears in Results; every listed contribution has direct supporting evidence.
- [ ] Headline claims do not rest solely on supplementary material; associative metrics are not claimed as causal; simulation is not presented as live deployment.
- [ ] Material negative results are preserved; unverified universal/guarantee/deployment-ready wording removed.

### Formula and Theory Audit
- [ ] Every equation has provenance (cited or study-defined), every variable is defined, and every labeled equation is cross-referenced in prose.
- [ ] Zero orphan theorems; proofs cover all algorithmic branches including fallbacks and early stopping.
- [ ] Theorems, algorithms, code, and reported metrics are mutually consistent; hard constraints and soft penalties are distinguished.

### Experiment Audit
- [ ] Splits, noise/drift parameters, seeds, and baseline configurations are sufficient for independent reproduction.
- [ ] Statistical unit is valid; no duplicated dependent pairs; no target-derived features; bootstrap resampling respects independent units.
- [ ] Figures include appropriate uncertainty intervals; runtime/cost separates compute time from end-to-end system latency.

### Figure and Table Audit
- [ ] Every figure and table serves a specific claim, is cross-referenced in prose, and is followed by interpretive discussion.
- [ ] Captions are self-contained; fonts and labels are legible at actual print width; colorblind-safe palettes are paired with marker/line encoding.
- [ ] Uncertainty/error bars are explicitly defined; decimal precision is consistent; venue float and table formatting rules are followed.
- [ ] Figures have been visually inspected at print scale; full provenance (CSV/script/hash) is preserved separately.

### Writing Audit
- [ ] Cross-reference naming is consistent throughout the manuscript and matches venue style.
- [ ] Prose is free of internal workflow jargon (`notebook`, `checkpoint`, `PASS/FAIL`, `handoff`, draft version tags, local paths), raw code variable names, and internal comments.
- [ ] Sentences avoid monotonous choppy fragments, excessive length/jargon, undefined acronyms, and formulaic filler phrasing.
- [ ] Introduction clearly establishes problem context, specific gap, and plain-language key idea; Title avoids overclaiming.
- [ ] Limitations are concrete and bounded; Conclusion introduces no new claims, numbers, or citations.

### Reference Audit
- [ ] Bibliography follows the official venue citation and formatting style; citation ordering/numbering matches venue rules.
- [ ] Every bibliography entry is cited; every citation semantically supports its exact sentence; metadata and DOIs are verified.
- [ ] No irrelevant padding citations or unsupported claims attached to real citations.

### LaTeX and PDF Audit
- [ ] Clean compilation with zero errors, undefined citations/references, duplicate labels, or missing figures.
- [ ] No layout-breaking overfull boxes; correct paper size; embedded fonts; double-blind metadata/headers scrubbed when required.
- [ ] Exact page limit satisfied; no blank pages or large whitespace gaps from floats or manual page breaks.
- [ ] Full compiled PDF visually inspected page by page; submission archive matches venue packaging rules with zero stray or temporary files.

### Reproducibility Audit
- [ ] Code runs cleanly from a fresh state; configs saved; seeds controlled; resume logic preserves scientific outputs.
- [ ] Tables and figures are regenerable from saved outputs; README specifies execution order; zero personal paths, tokens, or API keys.
- [ ] Reproducibility level (`R0`–`R4`) assigned strictly from observed verification.

---

## C. Eighteen-Question Final Release Gate

Do not mark a manuscript submission-ready if any question below lacks a concrete, verified answer:

1. What is the single central research question?
2. What are the `3-5` closest primary works?
3. Where does genuine novelty lie beyond naming or component composition?
4. What is the exact estimand, population, and access model?
5. What is the independent statistical unit?
6. Does the target or negative class contain any shortcut or confounder?
7. Do all theorems and propositions match the implemented code?
8. What is the strongest simple same-budget baseline, and how does it compare?
9. Where does the full method outperform subsets, or what is each module's role-specific value?
10. Is the split free of data leakage and entity overlap?
11. Do key comparative differences include confidence intervals and effect sizes?
12. Are material negative results and failure cases preserved?
13. Are compute, probe/call, and scaling costs properly accounted for?
14. Does Figure 1 pass the 30-second comprehension test?
15. Does every headline claim have direct supporting evidence?
16. Does every citation semantically support its attached claim?
17. Do formatting, page count, and anonymity strictly match current venue rules?
18. Are the compiled PDF and submission archive clean, visually verified, and reproducible?

---

## D. Twelve Manuscript Integrity Gates

Apply these twelve integrity gates (`G1`–`G12`) to every research manuscript:

- **G1 — One Central Claim**: Abstract, Introduction, Contributions, Results, and Conclusion align around one central scientific question.
- **G2 — Claim–Evidence Attribution**: Every headline claim maps directly to verified evidence without crediting the full architecture for a submodule's gain.
- **G3 — Strong Simple Baseline**: A simple same-information-budget heuristic is tested and compared fairly.
- **G4 — Target / Estimand Validity**: Target definitions, conditioning, and negative classes are free of trivializing shortcuts.
- **G5 — Independent-Unit Split**: Data splitting, evaluation, and resampling respect the true independent statistical unit.
- **G6 — Information Boundary**: Train, validation/calibration, and test/deployment access boundaries are explicitly separated without future or probe leakage.
- **G7 — Ablation Attribution**: Ablations isolate each component's marginal or role-specific contribution.
- **G8 — Calibrated Statistics**: Key comparisons report uncertainty, effect size, and paired uncertainty when sample sizes or margins are small.
- **G9 — Resource / Scaling Separation**: Equal-budget fairness, asymptotic/empirical scaling, and end-to-end deployment feasibility are reported separately.
- **G10 — Closest-Objective Literature**: Literature searches cover adjacent fields and terminology equivalents sharing the same technical objective.
- **G11 — Reconstructible Fitting**: Coefficient sharing, fitting groups, label sources, hyperparameter selection, freeze points, and inference rules are fully reconstructible.
- **G12 — 30-Second Comprehension**: Figure 1 and feature/method construction are immediately clear to an informed reader.

---

## E. Severity Calibration and Optional Diagnostic Rubric

### Severity Calibration
- First list validated contributions and evidence that must be preserved.
- Classify issues strictly into:
  - `BLOCKING`: concrete causal path to the central claim, novelty, theory–method–experiment consistency, leakage/confounding, statistical validity, reproducibility, or mandatory venue requirements.
  - `MAJOR-NONBLOCKING`: substantive weaknesses or clarity gaps that should be addressed but do not invalidate the central scientific claim.
  - `MINOR-OPTIONAL`: small editorial or formatting refinements (grouped briefly rather than inflated).
- Apply a counterfactual impact test before escalating an issue to `BLOCKING`, and avoid demanding expensive new experiments unless materially required by the central claim.

### Optional 15-Item Diagnostic Rubric (Internal Use Only)
Score 0–5 across 15 dimensions (total 0–75): problem importance, gap specificity, novelty, closest-work distinction, method clarity, formula/theory correctness, theory–algorithm–code consistency, experimental rigor, baseline fairness, statistical validity, reproducibility, writing clarity, figure/table quality, claim discipline, and venue fit. Reference bands: `< 55` not ready; `55–62` major revision; `63–68` borderline; `69–72` strong; `73–75` very strong (final audit still required). Numeric scores never override an unresolved `BLOCKING` concern.

---

## F. Illustrative Page-Budget Templates (Adjust to Venue & Contribution Type)

- **7-Page Conference Structure (Illustrative)**: Introduction ~0.8 · Related Work ~0.5 · Problem & Insufficiency ~0.8 · Method ~1.5 · Analysis ~0.8 · Experiments ~2.1 · Conclusion & Limitations ~0.5.
- **8-Page Structure Including References (Illustrative)**: Title/Abstract/Keywords 0.45–0.60 · Introduction 0.75–1.00 · Related Work 0.45–0.70 · Formulation 0.75–1.00 · Method/Theory 1.20–1.60 · Experimental Design 0.80–1.10 · Results & Discussion 1.70–2.20 · Conclusion 0.20–0.35 · References 0.80–1.20.

Treat these allocations purely as planning guides: theory-heavy manuscripts require more space for proofs, while empirical manuscripts require more space for experimental protocols and error analysis.
