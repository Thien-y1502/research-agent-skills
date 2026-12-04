#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Read-only structural validator for research-handoff/v1.

This checks cross-references and evidence metadata. It does not independently
verify papers, experiments, claims, proofs, statistics or source truth.
Usage: python3 validate_handoff.py path/to/handoff.json
"""
import json
import sys
from pathlib import Path

ACCEPTED_SCHEMAS = {"research-handoff/v1", "nckh-handoff/v1"}
STATUSES = {"VERIFIED", "HYPOTHESIZED", "UNVERIFIED", "NOT_TESTED", "BLOCKING"}
REQUIRED = {
    "schema_version": str,
    "project": dict,
    "research_question": dict,
    "spine": dict,
    "closest_works": list,
    "evidence": list,
    "claims": list,
    "theory": dict,
    "experiment": dict,
    "figures": list,
    "open_issues": list,
}


def lint(data):
    errors = []
    if not isinstance(data, dict):
        return ["root: expected a JSON object"]
    for key, typ in REQUIRED.items():
        if key not in data:
            errors.append(f"{key}: missing")
        elif not isinstance(data[key], typ):
            errors.append(f"{key}: expected {typ.__name__}")
    if data.get("schema_version") not in ACCEPTED_SCHEMAS:
        errors.append("schema_version: must be research-handoff/v1")

    spine = data.get("spine", {})
    if isinstance(spine, dict):
        for key in ["problem_gap", "technical_obstruction", "technical_object", "method",
                    "guarantee_or_testable_property", "experiment", "bounded_conclusion"]:
            if key not in spine:
                errors.append(f"spine.{key}: missing")

    experiment = data.get("experiment", {})
    if isinstance(experiment, dict) and not isinstance(experiment.get("frozen"), bool):
        errors.append("experiment.frozen: expected boolean")

    evidence_by_id = {}
    for i, row in enumerate(data.get("evidence", []) if isinstance(data.get("evidence"), list) else []):
        label = f"evidence[{i}]"
        if not isinstance(row, dict):
            errors.append(f"{label}: expected object")
            continue
        key = row.get("id", "")
        if not isinstance(key, str) or not key.strip():
            errors.append(f"{label}.id: missing string")
            continue
        if key in evidence_by_id:
            errors.append(f"{label}.id: duplicate {key}")
        evidence_by_id[key] = row
        st = row.get("verification_status")
        if st not in STATUSES:
            errors.append(f"{label}.verification_status: invalid or missing")
        if st == "VERIFIED" and (not row.get("locator") or not row.get("inspected_scope")):
            errors.append(f"{label}: VERIFIED requires locator and inspected_scope")

    claim_ids = set()
    for i, row in enumerate(data.get("claims", []) if isinstance(data.get("claims"), list) else []):
        label = f"claims[{i}]"
        if not isinstance(row, dict):
            errors.append(f"{label}: expected object")
            continue
        key = row.get("id", "")
        if not isinstance(key, str) or not key.strip():
            errors.append(f"{label}.id: missing string")
            continue
        if key in claim_ids:
            errors.append(f"{label}.id: duplicate {key}")
        claim_ids.add(key)
        status = row.get("status")
        if status not in STATUSES:
            errors.append(f"{label}.status: invalid or missing")
        refs = row.get("evidence_ids", [])
        if not isinstance(refs, list):
            errors.append(f"{label}.evidence_ids: expected list")
            continue
        for ref in refs:
            if ref not in evidence_by_id:
                errors.append(f"{label}: unknown evidence_id {ref}")
        if status == "VERIFIED":
            if not refs or not row.get("supported_wording"):
                errors.append(f"{label}: VERIFIED needs evidence_ids and supported_wording")
            for ref in refs:
                if ref in evidence_by_id and evidence_by_id[ref].get("verification_status") != "VERIFIED":
                    errors.append(f"{label}: VERIFIED cites non-VERIFIED evidence {ref}")

    for i, row in enumerate(data.get("figures", []) if isinstance(data.get("figures"), list) else []):
        label = f"figures[{i}]"
        if not isinstance(row, dict):
            errors.append(f"{label}: expected object")
            continue
        if row.get("claim_id") and row["claim_id"] not in claim_ids:
            errors.append(f"{label}: unknown claim_id {row['claim_id']}")
        if row.get("status") == "VERIFIED" and not row.get("source"):
            errors.append(f"{label}: VERIFIED figure requires source")

    for i, row in enumerate(data.get("closest_works", []) if isinstance(data.get("closest_works"), list) else []):
        label = f"closest_works[{i}]"
        if not isinstance(row, dict):
            errors.append(f"{label}: expected object")
            continue
        if row.get("verification_status") == "VERIFIED" and (
                not row.get("title") or not (row.get("url") or row.get("identifier"))):
            errors.append(f"{label}: VERIFIED closest work needs title and URL/identifier")
    return errors


def main(argv):
    if len(argv) != 2:
        print("Usage: python3 validate_handoff.py path/to/handoff.json", file=sys.stderr)
        return 2
    path = Path(argv[1])
    try:
        content = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"FAIL: cannot read valid JSON: {exc}", file=sys.stderr)
        return 2
    errors = lint(content)
    for error in errors:
        print("ERROR:", error)
    if errors:
        print(f"FAIL: {len(errors)} structural problem(s); scientific truth not assessed")
        return 1
    print("PASS: structural checks only; scientific truth not assessed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
