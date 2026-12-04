# LaTeX and Submission Package Standard

## Contents

1. Target-template discipline
2. Source organization and optional flat mode
3. Prohibited internal/report artifacts
4. Cross-reference QA
5. Figure/table integration
6. Build and visual QA
7. Final package contents

## 1. Target-template discipline

Use the official target-venue template and current author guidelines for the actual project. Confirm the target venue, page limit, bibliography style, and appendix policy from official venue documentation or explicit author instructions.

Do not assume a generic page count, bibliography style, or section structure when a venue specifies otherwise.

Do not modify a journal or conference class file merely to bypass format constraints.

## 2. Source organization and optional flat mode

Preserve the directory structure required or provided by the official venue template (whether a single `main.tex` or modular `\input{...}`/`\include{...}` section files, `figures/` directories, and venue-permitted `\appendix` or supplementary files).

When a venue or author explicitly requests a single-level flat submission archive (for example, `main.tex`, `references.bib`, `fig01.pdf`, `journal.cls`, `journal.bst` at the archive root with no subfolders), verify flatness explicitly using `scripts/audit_flat_package.py --flat`.

## 3. Prohibited internal/report artifacts

Submission manuscripts and archives should never contain:

- internal production/report terminology (`notebook`, `checkpoint`, `PASS/FAIL`, `handoff`, `code cell`, `Overleaf package`);
- unresolved placeholder strings (`TODO`, `TBD`, `[UNVERIFIED]`, `[NONE]`);
- mixed cross-reference conventions within the same file (for example mixing `Figure` and `Fig.`, `Equation` and `Eq.`, or `Table` and `Tab.`).

Venue-provided class formatting should never be altered to suppress standard template typography.

## 4. Cross-reference QA

Require:

- zero duplicate labels;
- zero undefined references;
- zero missing figure/table files;
- all central labeled equations used meaningfully;
- every figure/table referenced in prose;
- consistent label prefixes;
- consistent cross-reference wording matching the venue style (such as `Figure~\ref{...}`, `Table~\ref{...}`, `Equation~\eqref{...}`, or consistent `Fig.`/`Eq.` where specified by the template).

Introduce figures and tables before the float when practical. Equations may be motivated immediately before display and referenced in later reasoning.

## 5. Figure/table integration

Use vector figures where practical, placing figure files in the directory expected by the venue template.

Do not copy notebook screenshots into the article. Regenerate plots from source data with publication dimensions and readable labels.

For TikZ, either keep source inline in `main.tex` or export a stable vector PDF following the template's asset layout.

## 6. Build and visual QA

A successful LaTeX exit code is necessary but insufficient.

Inspect the rendered PDF for:

- overfull/clipped content;
- unreadable plot labels;
- tiny legends;
- awkward float placement;
- equation overflow;
- table overflow;
- large unexplained whitespace;
- citation/reference errors;
- broken fonts/glyphs;
- inconsistent column balance;
- captions separated from objects;
- objects placed too far from their textual introduction.

Fix visible issues rather than accepting warnings by default.

## 7. Final package contents

Include only files required to compile or submit the article according to the venue's instructions.

Do not include in the manuscript submission archive:

- experiment logs;
- execution state files;
- checkpoints;
- result ZIPs;
- internal claim ledgers;
- audit reports;
- validator outputs;
- skill files;
- temporary render files.

Keep those artifacts in the research or reproducibility workspace, separate from the manuscript submission archive unless a separate artifact evaluation track requests them.
