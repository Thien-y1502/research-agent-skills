# Upstream synthesis, rights, and tool independence

This skill is packaged as a standalone, evidence-first scientific figure and editable-master studio workflow. It does not bundle third-party editorial diagram templates, copyrighted journal figures, external dataset assets, or project-specific manuscripts.

- **General non-scientific editorial diagrams (optional external upstream):** For non-scientific editorial diagrams and HTML/SVG layouts, install `cathrynlavery/diagram-design` (MIT) separately. None of its 45 editorial type templates or extractors are vendored inside this skill.
- **External visualization inspirations (links/concepts only, not vendored):** Readable scientific plot design and provenance hygiene are informed by public best practices from MIT-licensed scientific agent ecosystems (`K-Dense-AI/claude-scientific-skills`) and public academic visualization literature; no CC BY-NC assets (`figures4papers`) or third-party scripts are bundled here.

Do not treat archived examples or style summaries as current official requirements. Always verify live official venue instructions prior to submission, for example:
- https://www.nature.com/nature/for-authors/formatting-guide
- https://www.nature.com/nature/editorial-policies/reporting-standards
- https://neurips.cc/Conferences/2026/MainTrackHandbook

## Provenance schemas and tooling

- Cross-skill handoff and panel-level figure tracking use the independent `research-handoff/v1` and `figure-manifest/v1` schemas (`references/HANDOFF.md`, `references/FIGURE_MANIFEST.md`, `references/shared_contract.md`). Validators (`scripts/validate_handoff.py`, `scripts/validate_figure_manifest.py`) retain backward-compatible legacy schema aliases solely for migrating older JSON files.
- The plotting, inspection, contract-auditing, and editable-master auditing scripts in `scripts/` are self-contained standard-library / Matplotlib / Pillow tools authored for this package. Running a local structural script never authorizes modifying frozen experimental results or certifying scientific truth beyond inspected evidence.
- Automated tests in `tests/` use synthetic local fixtures exclusively for software regression checks, never as claimed scientific outcomes.
