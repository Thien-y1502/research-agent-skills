# Figure manifest contract: figure-manifest/v1

Research OS, Paper Writing OS, and Scientific Figure Studio (each if installed) implement the same optional figure manifest. It is **separate** from but compatible with `research-handoff/v1`; do not alter the existing research handoff schema when only a detailed figure manifest is needed.

## Basic shape

```json
{
  "schema_version": "figure-manifest/v1",
  "project": {"title": "", "target_venue": "", "venue_guide_url": "", "experiment_frozen": false, "notes": ""},
  "figures": [],
  "decision_log": []
}
```

Each figure record, when populated, may include:
- `id`: unique figure ID such as `F1` or `S1`.
- `status`: `PLANNED`, `VERIFIED`, `HYPOTHESIZED`, `UNVERIFIED`, `NOT_TESTED`, `BLOCKING`.
- `role`: `method`, `experiment`, `theory`, `qualitative`, `dataset`, `review`, `supplement`.
- `claim_id`, `claim_text`, `dominant_question`, `main_or_supplement`, `caption_file`.
- `source_files`: exact author-provided/available original source paths, not output renders.
- `code_locator`: verified implementation source path/section for method figures.
- `rendered_files`: exported PDF/SVG/PNG (never use these alone as source data).
- `panels`: array; panel `id` unique inside figure (e.g., `a`,`b`).
- `checks`: dict for `evidence`, `statistics`, `method`, `visual`, `venue`, `caption` with allowed values `PASS`, `PARTIAL`, `BLOCKED`, `NOT_TESTED`.

Each panel may include:
- `id`, `role`, `status`, `evidence_id`, `source_files`, `method_locator`.
- `quantitative` boolean; if true include `metric`, `unit_of_analysis`, `n_units` when known, `n_replicates` when known.
- `axes`: object with `x`, `y`, `scale`, `units`, `normalization` as applicable.
- `uncertainty`: object with `type` (`NONE`, `SD`, `SEM`, `CI`, `IQR`, `QUANTILE`, `RANGE`, `CREDIBLE`, `OTHER`), `method`, `unit`, `level` if appropriate.
- `transformations`, `limitations`, `allowed_claim`, `disallowed_claim`: strings or lists describing observed provenance and scope.

Do not fill unknowns with fake data. Empty initial `figures` is valid. If an author supplies an existing manuscript, link every figure and panel to real evidence IDs when possible.

## Validation

`python3 scripts/validate_figure_manifest.py path/to/manifest.json [--handoff research_handoff.json] [--check-files]`

Machine validation detects schema/ID/type problems and certain source/uncertainty omissions. It **does not** inspect visual accuracy, verify numerical source values, check statistical validity, confirm journal rules or prove a figure is real. Any such checks remain `NOT_TESTED` unless actually performed.

## Example record (fields are descriptive placeholders, not evidence)

```json
{
  "id": "F2", "role": "experiment", "status": "UNVERIFIED",
  "claim_id": "C2", "claim_text": "[SUPPORTED WORDING REQUIRED]",
  "main_or_supplement": "main", "source_files": [], "rendered_files": [],
  "panels": [{
    "id": "a", "role": "baseline-comparison", "status": "UNVERIFIED",
    "evidence_id": "", "source_files": [], "quantitative": true,
    "metric": "", "unit_of_analysis": "", "n_units": null,
    "uncertainty": {"type": "NONE", "method": "", "unit": "", "level": ""},
    "transformations": [], "limitations": [],
    "allowed_claim": "", "disallowed_claim": ""
  }],
  "checks": {"evidence": "NOT_TESTED", "statistics": "NOT_TESTED", "visual": "NOT_TESTED", "venue": "NOT_TESTED"}
}
```

Before calling a figure `VERIFIED`, inspect real code/data sources at the recorded scope and document which part was checked. Structural validation alone never upgrades a source status.
