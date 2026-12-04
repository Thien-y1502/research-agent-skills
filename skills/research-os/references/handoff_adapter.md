# Adapter: core research ledgers -> research-handoff/v1

## Contents
- Preconditions
- Mapping
- Transfer rules
- Failure examples

## Preconditions
Open the original state record, novelty/claim/assumption ledgers, execution and figure provenance before exporting. The adapter is a *projection* of inspected facts; it does not create a new source of truth. Preserve raw evidence and signed/frozen scientific decisions.

## Mapping
| Original record | Handoff property | Constraint |
|---|---|---|
| Project identifier, venue, constraints | `project` | Keep unknown venue blank |
| Research questions and formal problem | `research_question`, `spine` | Copy specific bounded definitions |
| closest-work/novelty ledger | `closest_works[]` | Separate identity metadata and inspected proposition; record scope |
| proof and formula/code map | `theory` and `evidence[]` | Record proof status, do not assert PROVEN from a source-citation match |
| experiment contract/result forensics | `experiment` | Preserve freeze, source, independent units, baselines and allowed changes |
| claim/evidence provenance | `claims[]`, `evidence[]` | Use stable IDs; set `supported_wording` and limitations |
| figure table provenance | `figures[]` plus separate figure manifest | Match figure/claim/evidence IDs across files |
| reviewer/research-state ledger | `open_issues[]`, `decision_log[]` | Preserve blockers and adjudication status |

## Transfer rules
A paper DOI can be VERIFIED for identity while its support for a theorem remains UNVERIFIED; split evidence entries if necessary. A claimed mathematical theorem is supported only by a complete checked proof, not by a validation script. A positive graph with no raw run provenance cannot be converted into an observed result merely because the SVG is readable. Maintain a direct link to the executed experiment, source CSV or exact proof location.

Use the shared exact schemas (`research-handoff/v1` and `figure-manifest/v1`). Do not add required top-level properties or change `schema_version` without versioning schema and validators together; project-specific extensions should live in `notes` or external ledgers. Keep a record of the adapter's date and any lost/unknown fields.

## Failure examples
- Original claim `SUPPORTED` but evidence is only a draft abstract: export UNVERIFIED, not VERIFIED.
- Original figure status `PASS` only for format: `checks.visual=PASS` *only if image actually inspected*; otherwise NOT_TESTED.
- Original experiment `FROZEN` with reviewer requesting seeds: do not add seeds without explicit author authorization; leave an open issue and narrow conclusions when necessary.
- Figure manifest refers to `C8` but claim ledger contains only `C7`: structural FAIL, correct identifier rather than invent `C8`.
