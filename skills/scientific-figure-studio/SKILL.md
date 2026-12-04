---
name: scientific-figure-studio
description: Design, inspect, redraw, and export publication-grade scientific figures, empirical plots, editable vector masters (.drawio and native .svg), quantum circuits, algorithm schematics, and reproducible CSV-to-vector figure pipelines. Use for research figure creation, editable master auditing, source-to-figure fidelity verification, and visual QA. For general non-scientific editorial diagrams, install upstream cathrynlavery/diagram-design (MIT).
---

# Scientific Figure Studio

Evidence-first scientific figure creation, editable vector master construction, source-to-panel fidelity verification, and publication visual QA.

> **Scope note:** For general non-scientific editorial diagrams, install upstream `cathrynlavery/diagram-design` (MIT). This skill provides the standalone scientific figure workflow, editable-master tooling, and reproducible plotting/validation scripts.

## Cross-Skill Integration (Optional)

- **`research-os` (if installed):** Authoritative for research questions, formal theory, experimental protocols, frozen results, and bounded claims.
- **`paper-writing-os` (if installed):** Authoritative for manuscript prose, section structure, citations, venue formatting, and reviewer response.
- **`research-os-core` (if installed):** Shared scientific integrity principles and manuscript gates.
- When sibling skills are absent, this skill operates standalone using `references/scientific-figure-protocol.md` and `references/editable-scientific-figures.md`.

---

## Core Governing Rules

1. **Evidence before aesthetics:** Start with `references/scientific-figure-protocol.md` and `references/figure_studio_workflow.md`. Build a `Figure -> Research Question -> Evidence -> Source/Computation -> Caption` ledger before drawing.
2. **Never fabricate scientific content:** Do not invent measurements, error bars, confidence intervals, sample sizes, baselines, tensor shapes, or quantum gates. Mark missing evidence `UNVERIFIED` or `NOT_TESTED`, never `PASS`.
3. **Separate conceptual schematics from measured plots:** Conceptual diagrams must be labeled qualitative/conceptual and must never mimic observed empirical curves. Empirical plots must originate from real supplied CSV/data with documented units and statistical estimators.
4. **Source-first editable masters:** For schematics, architectures, and conceptual diagrams, deliver a native `.drawio` or native `.svg` master with editable `<text>` and geometry (verified by `scripts/audit_editable_master.py`), never a raster image wrapped inside `.drawio` or `.svg`.
5. **Reproducible empirical plots:** Use `scripts/make_scientific_figure.py` only on real supplied CSV files without synthesizing data or uncertainty. Use `scripts/inspect_figure_files.py` for technical file inspection only; it never certifies scientific truth.
6. **Frozen results remain immutable:** Frozen inputs are `DISPLAY_ONLY` unless explicit authorization allows recalculation or new experiments.
7. **Venue templates govern formatting:** Follow current official venue artwork guidelines (column widths, fonts, resolution, file formats) and explicit author instructions rather than hardcoded style defaults.

---

## Workflow Router

Load only the references needed for the current figure type:

| Task / Figure Class | Primary References | Templates & Tools |
|---|---|---|
| **Governing protocol & QA-0..QA-4** | `references/scientific-figure-protocol.md`, `references/figure_studio_workflow.md` | — |
| **Editable schematics & `.drawio`/`.svg` masters** | `references/editable-scientific-figures.md` | `assets/template-scientific-editable.drawio`, `scripts/audit_editable_master.py` |
| **Empirical plots & statistical encoding** | `references/FIGURE_PLOT_ATLAS.md`, `references/FIGURE_STATS_ETHICS.md`, `references/FIGURE_IMPLEMENTATION.md` | `assets/figure-plotting-dictionary.csv`, `scripts/make_scientific_figure.py` |
| **Method, algorithm & system architectures** | `references/FIGURE_SCHEMATICS.md`, `references/code_fidelity.md` | `assets/template-scientific-editable.drawio` |
| **Quantum circuits & formal constructions** | `references/FIGURE_SCHEMATICS.md`, `references/quantum_diagram_checks.md` | `scripts/audit_editable_master.py` |
| **Multi-panel storyboards & visual design** | `references/FIGURE_STORYBOARD.md`, `references/FIGURE_VISUAL_SYSTEM.md` | `assets/figure-storyboard-template.md`, `assets/figure-spec-template.md` |
| **Captions, vector export & review rubric** | `references/FIGURE_CAPTIONS_EXPORT.md`, `references/FIGURE_REVIEW_RUBRIC.md` | `assets/figure-caption-template.md`, `scripts/inspect_figure_files.py` |
| **Domain patterns & worked case studies** | `references/FIGURE_DOMAIN_PATTERNS.md`, `references/FIGURE_CASE_STUDIES.md` | — |
| **Provenance, manifests & cross-skill handoff** | `references/FIGURES.md`, `references/FIGURE_MANIFEST.md`, `references/HANDOFF.md`, `references/shared_contract.md` | `assets/figure-manifest-template.json`, `assets/research-handoff-template.json`, `scripts/validate_figure_manifest.py`, `scripts/validate_handoff.py`, `scripts/audit_contract.py` |
| **Source attribution & licensing notes** | `references/SOURCE_NOTES.md` | — |

---

## Quick Start Pipeline

1. **Intake & Ledger:** Inspect the manuscript, equations, code, or CSV data. Classify the figure (conceptual schematic, empirical plot, quantum/formal circuit, workflow, or hybrid) and record the purpose ledger (`references/editable-scientific-figures.md` §2 or `assets/figure-storyboard-template.md`).
2. **Specification & Manifest:** Define panel roles, statistical units, axes, and allowed/disallowed claims (`assets/figure-spec-template.md`, `assets/figure-manifest-template.json` using `figure-manifest/v1`). When linked to a research handoff (`research-handoff/v1`), validate alignment via `references/shared_contract.md`.
3. **Source-First Authoring:**
   - Schematics/architectures: start from `assets/template-scientific-editable.drawio` (or native `.svg`/TikZ) with real labels, typed edges, and code-verified shapes (`references/code_fidelity.md`).
   - Quantum circuits: verify register indexing, qubit/classical wire separation, unitary vs non-unitary/CPTP semantics, and no-cloning consistency (`references/quantum_diagram_checks.md`).
   - Empirical plots: plot directly from real CSV data via `scripts/make_scientific_figure.py` or a reproducible script with source hashes and provenance.
4. **Export & Print-Scale Inspection:** Generate vector `.pdf`, editable `.svg`, and `>=300` dpi `.png` preview (or `>=600` dpi for fine line art when required by the venue). Visually inspect at the actual intended one-column and two-column print widths, including grayscale legibility.
5. **Automated & Manual Gates:**
   - Editable master structure: `python3 scripts/audit_editable_master.py <master.drawio|master.svg> [--svg ...] [--pdf ...] [--png ...]`
   - Output metadata check: `python3 scripts/inspect_figure_files.py <figure_dir_or_files>`
   - Manifest & handoff validation (when used):
     - `python3 scripts/validate_handoff.py <handoff.json>`
     - `python3 scripts/validate_figure_manifest.py <manifest.json> --handoff <handoff.json>`
     - `python3 scripts/audit_contract.py --handoff <handoff.json> --manifest <manifest.json> --change-kind DISPLAY_ONLY`
   - Report `PASS`, `FAIL`, `UNVERIFIED`, or `NOT_TESTED` explicitly for every gate (QA-0 through QA-4). Do not report GUI editing or human print inspection as `PASS` when only an automated script ran.

---

## Regression & Scenario Tests

Run the skill's test suite with Python `unittest`:

```bash
python3 -B -m unittest discover -s tests -v
```

Qualitative end-to-end review scenarios are documented in `tests/FIGURE_SCENARIOS.md`.
