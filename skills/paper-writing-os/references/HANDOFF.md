# Shared research-to-writing handoff: research-handoff/v1

Use for a full research deliverable, for importing verified experimental evidence into a compatible writing skill (if installed), or for cross-session continuity. `assets/research-handoff-template.json` is a *blank structured example*, not a result set. Compatible research, writing, and figure skills (if installed) share the same contract and `scripts/validate_handoff.py` checker.

## Canonical top-level fields

- `schema_version`: literal `research-handoff/v1` (validators also accept legacy alias).
- `project`: title, domain, article_type, target_venue and known constraints; unknowns are empty strings or explicit status notes.
- `research_question`: exact question, system, objective and bounded scope.
- `spine`: keys `problem_gap`, `technical_obstruction`, `technical_object`, `method`, `guarantee_or_testable_property`, `experiment`, `bounded_conclusion`. Plain strings may be empty if not yet established; never treat empty as checked.
- `closest_works`: records with `id`, `title`, `url`, `identifier`, `version_or_status`, `verification_status`, `overlap`, `difference`, `inspected_scope`; do not fabricate missing identifiers.
- `evidence`: array of `id`, `kind` (e.g. primary-paper, results-table, code, figure, theorem-proof), `locator` (URL or file/section/path), `inspected_scope`, `verification_status`, `notes`. `VERIFIED` requires nonempty inspected_scope and locator.
- `claims`: array of `id`, `text`, `status`, `evidence_ids`, `supported_wording`, `limitations`; every `VERIFIED` claim must point to evidence IDs that exist and were independently checked at the relevant scope.
- `theory`: `assumptions` array, `propositions` array with statement and proof status, `algorithm_alignment` record.
- `experiment`: `frozen` boolean, `protocol_version`, `independent_unit`, `splits`, `comparators`, `metrics`, `result_sources`, `authorized_changes`. These are records of what exists, not requests to perform changes.
- `figures`: list of `id`, `claim_id`, `source`, `status`, `legend_status`.
- `open_issues`: `id`, `severity`, `description`, `minimal_action`, `requires_new_experiment` boolean.
- `decision_log`: optional immutable chronological entries. Keep author-approved decisions intact.

## Status semantics

- `VERIFIED`: the **specified scope** was inspected directly, record linked to evidence locator.
- `HYPOTHESIZED`: candidate mechanism, expected effect, unsolved proof target or proposed experiment.
- `UNVERIFIED`: plausible statement/reference with incomplete independent inspection.
- `NOT_TESTED`: property not experimentally/computationally tested.
- `BLOCKING`: critical missing evidence, contradiction or proof failure prevents current central claim.

Do not promote an entire method to `VERIFIED` merely because a citation has a valid DOI. Metadata validation, claim support and experimentally observed results are separate evidence levels.

## Handoff rules for writing

1. Import only bounded `supported_wording` for verified claims, retaining conditions, metrics and limits.
2. When a manuscript requires a claim with `HYPOTHESIZED`, `UNVERIFIED` or `NOT_TESTED`, present it as a hypothesis, method rationale or limitation, not as a finding.
3. Treat `experiment.frozen=true` as immutable experiment outputs; writing edits must not authorize a rerun.
4. If source-of-truth tables or actual code contradict this JSON, stop the affected claim and reconcile with the author; do not overwrite evidence automatically.
5. Maintain literal IDs so manuscript figures, results and references can be traced back to provenance.

## Lightweight validation

Where container execution is available and authorized, run `python3 scripts/validate_handoff.py path/to/handoff.json`. This checks JSON shape and reference consistency, **not the truth of the science**. Chat-only operation uses the same checks mentally and reports what was not machine-tested.

## Minimal output if a JSON file is not requested

Provide a Markdown handoff using the same field headings, with a provenance table and locked constraints. Never defer a scientific answer just because no JSON or disk is available.

## Optional detailed figure record (backward-compatible)

Keep the existing `research-handoff/v1` `figures` entries unchanged. For a larger figure set, maintain a separate `figure-manifest/v1` document following `references/FIGURE_MANIFEST.md`, linked by literal `figure.id`, `claim_id`, and `evidence_id`. The detailed record includes raw panel-level sources, experiment units, uncertainty semantics, transformations, caption/exports and review checks. This **does not** change the canonical research handoff fields or validator.

Never upgrade an author-reported plotted number to independently `VERIFIED` just because the figure manifest passes JSON structural validation.
