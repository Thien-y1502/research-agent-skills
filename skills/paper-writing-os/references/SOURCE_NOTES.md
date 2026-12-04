# Upstream synthesis, rights, and tool independence

This Skill was independently authored for scientific manuscript drafting, verification, and submission auditing, drawing conceptual lessons from public scholarly-writing and plotting methodologies without bundling third-party skill entrypoints, copyrighted figures, or non-permissive scripts.

- Manuscript structure and verification patterns: source-to-claim mapping, section contracts, figure-led Results, pre-submission auditing, and point-by-point reviewer replies.
- Scholarly retrieval discipline: identifier-first verification, primary-source checking, and explicit tracking of verification status (`CONFIRMED`, `PARTIAL`, `REJECTED`, `UNVERIFIED`) without assuming optional external search relays are installed.
- Narrative and subgenre distinctions: concise narrative arcs and article-type differentiation without verbatim corpus extracts.
- Reproducible scientific plotting: readable multi-panel matplotlib workflows and venue-dimension export patterns; all plotting and audit scripts in this repository are freshly authored under MIT.

Do not treat archived guides or descriptive style summaries as current official requirements. Official venue examples:
- https://www.nature.com/nature/for-authors/formatting-guide
- https://www.nature.com/nature/editorial-policies/reporting-standards
- https://neurips.cc/Conferences/2026/MainTrackHandbook

Re-check the official venue pages as of the actual submission date rather than relying on static summaries.

The `research-os`, `paper-writing-os`, and `scientific-figure-studio` skills interoperate via the independent `research-handoff/v1` and `figure-manifest/v1` schemas. Running a local structural linter never authorizes modifying frozen results or claiming verification beyond inspected evidence.

## Figure Studio enhancement (original authored material)

Figure guides, provenance-manifest specifications, and the optional Python plotting/audit tools are independently authored for these Skill packages. Figure policies reference official publication guidance where relevant (e.g., Nature, IEEE, PLOS, NeurIPS), while current official venue, year, and article-type instructions always take precedence. Script tests use synthetic local fixtures exclusively for software verification, never as claimed scientific outcomes.
