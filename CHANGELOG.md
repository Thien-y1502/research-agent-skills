# Changelog

All notable changes to `research-agent-skills` are documented in this file.

## [1.0.0] - 2026-12-04

### Added
- Initial public English-only release of four modular research skills:
  - `research-os-core`: Core research integrity rules, conflict resolution principles, checklists, and task routing.
  - `research-os`: End-to-end research workflow, novelty falsification, reproducibility gates, statistics checks, and review/decision tooling.
  - `paper-writing-os`: Evidence-first manuscript drafting, venue-aligned conventions, red-team review, and rebuttal workflows.
  - `scientific-figure-studio`: Reproducible scientific figure storyboarding, provenance manifests, code-fidelity checks, quantum diagram checks, and editable-master auditing.
- Canonical `shared/` layer with `shared/sync_manifest.json` and `tools/sync_shared.py`.
- Standard-library tooling under `tools/`: `privacy_gate.py`, `validate_skills.py`, `build_zips.py`, `install.ps1`, and `install.sh`.
- Codex (`agents/openai.yaml`) and Claude Code (`.claude-plugin/marketplace.json`, `.claude-plugin/plugin.json`) integration manifests.
- GitHub Actions CI workflow (`.github/workflows/ci.yml`) and dual MIT / CC BY 4.0 licensing.
