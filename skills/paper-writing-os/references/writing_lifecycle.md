# Writing OS: evidence-linked writing and document lifecycle

## Contents
- Dispatch
- Argument and evidence mapping
- Pre-results and final-evidence modes
- Figures and citations
- Review and release

## Dispatch
For a short edit, audit only affected claims, citations, and cross-references. For full-paper drafting, use `references/SOURCE_OF_TRUTH.md`, `references/ARGUMENT_STORY.md`, `references/SECTIONS.md`, and `references/evidence_to_prose.md`. For figure planning, load `references/FIGURES.md` and relevant atlas, plot, or schematic references; delegate final scientific figure rendering and visual QA to `scientific-figure-studio` (if installed). For frozen manuscripts, load `references/shared_contract.md` and treat unapproved changes as blockers. For venue-template conversion without scientific edits, load `references/format_only.md`. For comprehensive peer review or rebuttal, load `references/twelve_reviewers.md` and `references/reviewer_redteam_protocol.md`.

## Argument and evidence mapping
Choose a story type from the actual contribution: bottleneck -> mechanism, new formal object -> guarantee -> construction, theory-to-algorithm, trade-off, boundary/negative result, or thesis-based systematic review. One governing scientific question must remain consistent across Title, Abstract, Introduction, Methods, Results, Discussion, and Conclusion. Prepare `assets/manuscript-map-template.md`. For every substantial sentence, link a stable claim ID, evidence locator, exact figure/table/theorem, admissible wording, and relevant assumption. Do not rewrite a raw result to fit the story.

## Pre-results and final-evidence modes
`PRE_RESULTS`: write verified theory, problem, literature, and planned experiment descriptions; clearly mark results-dependent statements unresolved, and do not invent figures or results. `FINAL_EVIDENCE`: reconcile raw and processed data, figure panels, uncertainty, and negative outcomes; then update Results, Abstract, Discussion, and Conclusion consistently. An analytic paper may complete a proven theory before experiments if clearly bounded.

## Figures and citations
A main figure must support a major RQ or mechanism; each panel has its own evidence, source, statistical unit, and permitted inference. Writing workflows own choice, placement, captions, and claims; figure studio workflows own render fidelity and visual QA. Every citation needs both bibliographic identity and semantic support for its exact sentence; do not insert irrelevant citations. Prefer current frontier literature alongside indispensable foundational primary sources.

## Review and release
Run 12 *review lenses* when comprehensive review is requested, without presenting them as a panel of independent human experts. Each issue needs an exact location, causal scientific impact, severity, minimum remedy, and evidence closure; major reviewer concerns cannot be marked closed by author assertions alone. Require separate SCIENCE, REFERENCES, VISUAL, and PRODUCTION gate results; if a check was not executed, record `NOT_TESTED` instead of `PASS`. Keep official venue rules and explicit author instructions above generic style preferences, and make no acceptance promises.
