# Shared scientific contracts: research -> manuscript -> figure

## Contents
- Purpose and ownership
- Schemas and crosswalk
- State semantics
- ID, provenance and freeze rules
- Validation and non-guarantees

## Purpose and ownership
Research OS (if installed) is authoritative for novelty, formalization, experiment protocol, executed results and claim scope. Paper Writing OS (if installed) owns manuscript argument, text, citations, formatting and reviewer response. Scientific Figure Studio (if installed) owns figure implementation, vector/raster output, source-to-panel fidelity, visual QA and a truthful caption draft. An image or prose revision cannot modify raw evidence. Feedback flows back to the originating owner.

## Schemas and crosswalk
1. Retain existing base-skill ledgers (`research_state.template.json`, `claim_ledger.template.json`, `experiment_contract.template.json`, manuscript and figure provenance ledgers, if present in the active skill) in their original formats. They remain the canonical internal research records.
2. Export a **separate** `research-handoff/v1` from `assets/research-handoff-template.json` when crossing skill boundaries. Do not rename the schema or remove required keys to match a legacy template.
3. Export `figure-manifest/v1` using `assets/figure-manifest-template.json` for detailed panels. Match `figure.id`, `claim_id`, and `evidence_id` literally to handoff records; do not identify them by array position or manuscript figure number alone.
4. Preserve versioned source of truth. An adapter should map the ledger's raw locator/hash/inspected scope into `handoff.evidence[]` and the bounded wording/status to `handoff.claims[]`. Mark missing fields as unknown or `NOT_TESTED`, never generate facts to make a validator pass.
5. Recommended manuscript trace: `manuscript location -> claim_id -> evidence_id -> run/result/proof or verified primary source -> figure_id/panel_id -> caption interpretation`.

## State semantics
**Evidence source inspection**: `VERIFIED` means a stated source portion was inspected; **not** that the scientific conclusion was proven. In Research OS internal records, `OBSERVED`, `DERIVED`, and `PROVEN` retain their stronger *typed* meanings. The handoff's `VERIFIED` claim means metadata/provenance linkage is sufficiently checked for the exact bounded wording, **not** an unconditional theorem or significance result. Preserve the underlying claim type in `notes`/limitations or a parallel ledger.

**Handoff state crosswalk**: source `NOT_TESTED` -> `NOT_TESTED`; `UNVERIFIED`/`UNRESOLVED` -> `UNVERIFIED` plus blocker when central; `HYPOTHESIZED`/`CONJECTURED` -> `HYPOTHESIZED`; a documented contradiction to a core claim -> `BLOCKING`; `SUPPORTED`/`PROVEN`/`OBSERVED`/`DERIVED` -> `VERIFIED` *only after* inspecting the linked evidence at the precise claim boundary. Do not silently convert base workflow stage `PASS` to handoff `VERIFIED`.

**Figure status**: `PLANNED`, `VERIFIED`, `HYPOTHESIZED`, `UNVERIFIED`, `NOT_TESTED`, `BLOCKING`. Figure check statuses (`PASS`, `PARTIAL`, `BLOCKED`, `NOT_TESTED`) are narrow QA outcomes. A structural script PASS does not upgrade figure check statuses or result claims. Use `UNVERIFIED` when no original source is available.

## ID, provenance and freeze rules
- `figure.id` and panel IDs must be stable across revisions; retain original code/CSV paths, paper labels, source hashes, transforms, statistical units, interval definitions, axes, and exact caption changes.
- A figure may have multiple panels but each panel must independently identify what evidence it is allowed to show. No fake sample size, confidence interval, quantum gate or tensor shape.
- Frozen experiments are immutable. `DISPLAY_ONLY` is usually permitted when data and estimands stay fixed. `READ_ONLY_RECALCULATION` requires explicit permission if it changes a locked result or interpretation. `NEW_EXPERIMENT` requires separate authorization; reviewer requests alone do not grant it.
- If the source changes, invalidate downstream figure/paper uses and audit their dependency paths rather than quietly retconning the evidence.
- Preserve contradictory or negative findings, failed runs and inaccessible sources; never hide them via selective figure or language choices.

## Validation and non-guarantees
Run `python3 scripts/validate_handoff.py <handoff.json>`, `python3 scripts/validate_figure_manifest.py <manifest.json> --handoff <handoff.json>`, and where relevant `python3 scripts/audit_contract.py --handoff <...> --manifest <...> --change-kind DISPLAY_ONLY`. These scripts verify the documented structural and cross-skill subset; they do not check literature support, proof correctness, scientific validity or visual legibility. Manual source inspection, numerical reconciliation and actual PDF/SVG review remain mandatory.
