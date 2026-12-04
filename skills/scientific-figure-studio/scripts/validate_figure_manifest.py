#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Read-only structural validation of figure-manifest/v1 JSON.

This does not verify data, physics, image integrity, statistics or publication policy.
Usage: python3 validate_figure_manifest.py manifest.json [--handoff handoff.json] [--check-files]
"""
import argparse
import json
from pathlib import Path

SCHEMA = 'figure-manifest/v1'
ACCEPTED_SCHEMAS = {'figure-manifest/v1', 'nckh-figure-manifest/v1'}
STATES = {'PLANNED', 'VERIFIED', 'HYPOTHESIZED', 'UNVERIFIED', 'NOT_TESTED', 'BLOCKING'}
CHECKS = {'PASS', 'PARTIAL', 'BLOCKED', 'NOT_TESTED'}
UNCERTAINTY = {'NONE', 'SD', 'SEM', 'CI', 'IQR', 'QUANTILE', 'RANGE', 'CREDIBLE', 'OTHER'}


def _is_nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def _ids(rows):
    return {row.get('id') for row in rows if isinstance(row, dict) and _is_nonempty(row.get('id'))}


def validate(data, handoff=None, base_dir=None, check_files=False):
    errors, notes = [], []
    if not isinstance(data, dict):
        return ['Root must be a JSON object'], notes
    if data.get('schema_version') not in ACCEPTED_SCHEMAS:
        errors.append('schema_version must be ' + SCHEMA)
    project = data.get('project')
    if not isinstance(project, dict):
        errors.append('project must be an object')
        project = {}
    if 'experiment_frozen' in project and not isinstance(project['experiment_frozen'], bool):
        errors.append('project.experiment_frozen must be boolean')
    figures = data.get('figures')
    if not isinstance(figures, list):
        return errors + ['figures must be an array'], notes
    claim_ids = _ids(handoff.get('claims', [])) if isinstance(handoff, dict) else None
    evidence_ids = _ids(handoff.get('evidence', [])) if isinstance(handoff, dict) else None
    used_fig = set()
    for fi, fig in enumerate(figures):
        location = f'figures[{fi}]'
        if not isinstance(fig, dict):
            errors.append(f'{location} must be an object')
            continue
        ident = fig.get('id')
        if not _is_nonempty(ident):
            errors.append(f'{location}.id required')
            ident = location
        elif ident in used_fig:
            errors.append(f'Duplicate figure id: {ident}')
        used_fig.add(ident)
        status = fig.get('status', 'UNVERIFIED')
        if status not in STATES:
            errors.append(f'{ident}: invalid figure status {status}')
        claim_id = fig.get('claim_id', '')
        if claim_ids is not None and claim_id and claim_id not in claim_ids:
            errors.append(f'{ident}: claim_id not in handoff: {claim_id}')
        sources = fig.get('source_files', [])
        if not isinstance(sources, list) or not all(_is_nonempty(s) for s in sources):
            errors.append(f'{ident}.source_files must be list of nonempty paths')
            sources = []
        outputs = fig.get('rendered_files', [])
        if not isinstance(outputs, list) or not all(_is_nonempty(s) for s in outputs):
            errors.append(f'{ident}.rendered_files must be list of nonempty paths')
            outputs = []
        if status == 'VERIFIED' and not (sources or _is_nonempty(fig.get('code_locator'))):
            errors.append(f'{ident}: VERIFIED figure requires source_files or code_locator')
        checks = fig.get('checks', {})
        if not isinstance(checks, dict):
            errors.append(f'{ident}.checks must be object')
        else:
            for key, value in checks.items():
                if value not in CHECKS:
                    errors.append(f'{ident}.checks.{key}: invalid check status {value}')
        panels = fig.get('panels', [])
        if not isinstance(panels, list):
            errors.append(f'{ident}.panels must be array')
            continue
        if not panels:
            notes.append(f'{ident}: no panels supplied; permitted for planned figure')
        used_panels = set()
        for pi, panel in enumerate(panels):
            place = f'{ident}.panels[{pi}]'
            if not isinstance(panel, dict):
                errors.append(f'{place} must be object')
                continue
            pid = panel.get('id')
            if not _is_nonempty(pid):
                errors.append(f'{place}.id required')
                pid = str(pi)
            if pid in used_panels:
                errors.append(f'{ident}: duplicate panel id {pid}')
            used_panels.add(pid)
            pstatus = panel.get('status', 'UNVERIFIED')
            if pstatus not in STATES:
                errors.append(f'{place}.status invalid: {pstatus}')
            eid = panel.get('evidence_id', '')
            if evidence_ids is not None and eid and eid not in evidence_ids:
                errors.append(f'{place}: evidence_id not found in handoff: {eid}')
            psources = panel.get('source_files', [])
            if not isinstance(psources, list) or not all(_is_nonempty(s) for s in psources):
                errors.append(f'{place}.source_files must be list of nonempty paths')
                psources = []
            if pstatus == 'VERIFIED' and not (eid or psources or sources or _is_nonempty(panel.get('method_locator')) or _is_nonempty(fig.get('code_locator'))):
                errors.append(f'{place}: VERIFIED panel has no evidence locator')
            if panel.get('quantitative', False):
                if not isinstance(panel.get('quantitative'), bool):
                    errors.append(f'{place}.quantitative must be boolean')
                if not _is_nonempty(panel.get('metric')):
                    notes.append(f'{place}: quantitative panel lacks metric definition')
                if not _is_nonempty(panel.get('unit_of_analysis')):
                    notes.append(f'{place}: quantitative panel lacks independent unit')
            elif 'quantitative' in panel and not isinstance(panel['quantitative'], bool):
                errors.append(f'{place}.quantitative must be boolean')
            for count_key in ('n_units', 'n_replicates'):
                count = panel.get(count_key)
                if count is not None and (type(count) is not int or count < 1):
                    errors.append(f'{place}.{count_key} must be null or a positive integer')
            u = panel.get('uncertainty', {})
            if not isinstance(u, dict):
                errors.append(f'{place}.uncertainty must be object')
            else:
                kind = u.get('type', 'NONE')
                if kind not in UNCERTAINTY:
                    errors.append(f'{place}: invalid uncertainty type {kind}')
                if kind != 'NONE':
                    for required in ('method', 'unit'):
                        if not _is_nonempty(u.get(required)):
                            notes.append(f'{place}: {kind} missing uncertainty {required}')
                    if kind in {'CI', 'CREDIBLE'} and not _is_nonempty(u.get('level')):
                        notes.append(f'{place}: {kind} lacks coverage/probability level')
                    if panel.get('n_units') == 1 and kind in {'SD', 'SEM', 'CI', 'IQR', 'QUANTILE'}:
                        notes.append(f'{place}: only 1 unit recorded; scrutinize {kind} estimation')
            for list_key in ('transformations', 'limitations'):
                if list_key in panel and not isinstance(panel[list_key], list):
                    errors.append(f'{place}.{list_key} must be array')
            if pstatus == 'VERIFIED' and not eid:
                notes.append(f'{place}: VERIFIED but no handoff evidence ID')
        if check_files and base_dir:
            for source_file in sources + outputs:
                p = Path(source_file)
                if not p.is_absolute():
                    p = base_dir / p
                if not p.is_file():
                    notes.append(f'{ident}: path not found on disk: {source_file}')
            for panel in panels:
                if isinstance(panel, dict):
                    for source_file in panel.get('source_files', []):
                        p = Path(source_file)
                        if not p.is_absolute():
                            p = base_dir / p
                        if not p.is_file():
                            notes.append(f'{ident}.{panel.get("id", "?")}: source path not found: {source_file}')
    return errors, notes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('--handoff', type=Path)
    parser.add_argument('--check-files', action='store_true')
    args = parser.parse_args()
    try:
        data = json.loads(args.manifest.read_text(encoding='utf-8'))
        handoff = json.loads(args.handoff.read_text(encoding='utf-8')) if args.handoff else None
    except (OSError, ValueError) as exc:
        print('ERROR:', exc)
        return 2
    errors, notes = validate(data, handoff, args.manifest.parent, args.check_files)
    for item in errors:
        print('ERROR:', item)
    for item in notes:
        print('NOTE/NOT_TESTED:', item)
    print(('FAIL' if errors else 'PASS') + ': structural figure manifest validation only; scientific truth NOT_TESTED')
    return 1 if errors else 0


if __name__ == '__main__':
    raise SystemExit(main())
