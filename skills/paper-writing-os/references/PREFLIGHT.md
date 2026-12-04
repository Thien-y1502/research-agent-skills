# Pre-submission cross-document and artifact audit

Use when the writing is mature enough that remaining failure modes are cross-document inconsistencies, missing provenance or official venue compliance. Do not confuse smooth prose with submission readiness.

## Stage A: Scientific truth

- [ ] Central question, obstruction, technical object, method, property and conclusion are aligned.
- [ ] Every headline Abstract or Discussion claim maps to a Results item/theorem/verified source at the same strength.
- [ ] Code and diagram show the same components, data flow, training and inference paths.
- [ ] Figures, panels, tables, legends, metrics, labels and uncertainty agree; no missing or orphaned main panel.
- [ ] Statistical independent units, replication, effect sizes and uncertainty are honestly reported.
- [ ] Negative, null and limiting cases are neither hidden nor exaggerated.
- [ ] No unverified citations, non-existent DOI, unsupported closest-work comparisons or false publication status appear in critical claims.

## Stage B: Reproducibility and ethics

- [ ] Dataset/splits/version, preprocessing, baselines, hyperparameters, model initialization, compute and random seeds documented as supported.
- [ ] Theory assumptions, theorem proof status and implementation approximations reconcile.
- [ ] Code/data/model availability statements match what is actually shareable, not future intentions.
- [ ] Relevant ethics, licenses, conflicts, funding, author contributions, AI-use and permission disclosures reviewed by the authors.
- [ ] Sensitive data and third-party images are used lawfully; no raw-image manipulation misleads.

## Stage C: Editorial and file integrity

- [ ] Exact current venue/article-type/year requirements were checked and recorded with official URLs.
- [ ] Word/page/display limits, template, anonymization, appendix, cover letter, keywords and portal metadata agree.
- [ ] Bibliography keys match in-text citations; cross-references/labels and figures resolve in actual rendered output.
- [ ] If TeX or DOCX is in scope, produce and visually inspect a rendered document; do not claim this when not performed.
- [ ] Clean out `TODO`, `DRAFT`, `???`, placeholder sections, broken links and internal reviewer notes from release files.
- [ ] Final author names, order, affiliations and contribution roles are explicitly verified by authors.

## Staged audit and tools

`python3 scripts/audit_manuscript.py manuscript.tex --bib references.bib` catches only some missing keys/labels, placeholders and duplicate labels. A PASS does not prove the science, target-venue compliance or that LaTeX compiles. Render and inspect with tools available in the environment where appropriate; if a source file is not mountable, use author-provided text and report unchecked file QA.

## Severity and release

- `BLOCKING`: scientific falsehood, missing source support for a central claim, severe contradiction or mandatory submission-rule failure.
- `MAJOR`: reproducibility/cross-document issue threatening reviewer confidence.
- `MINOR`: layout, language or navigational issue.
- `NOT_TESTED`: unavailable supporting file, compiler, official policy or source.

Final report: one-line readiness state; high/medium/low findings with exact location and minimal fix; official requirements verified; source/figure/layout checks actually run; unchecked items; changed vs preserved source. If no major errors are found, say so; do not invent deficiencies to justify another review cycle.

## Figure Studio release gate

Run the task-specific scientific/technical figure checks from `references/FIGURES.md` and `references/FIGURE_REVIEW_RUBRIC.md`, then source/uncertainty audit from `references/FIGURE_STATS_ETHICS.md` and venue export from `references/FIGURE_CAPTIONS_EXPORT.md`. A passing metadata or LaTeX static lint does not prove data validity, legibility at paper scale or actual publisher compliance.
