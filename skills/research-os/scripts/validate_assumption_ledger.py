#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
from common import fail_closed, finish, load_json, nonempty, require_keys


def validate(data):
    errors, warnings = [], []
    errors += require_keys(data, ['project_id','assumptions'])
    assumptions = data.get('assumptions') if isinstance(data, dict) else None
    if not isinstance(assumptions, list) or not assumptions:
        errors.append('assumptions must be a non-empty list.')
        return errors, warnings
    ids = set()
    fields = ['id','statement','proof_role','domain_meaning','testable','plausibility_evidence','violation_consequence','stress_test','relaxation_path']
    for i,a in enumerate(assumptions):
        if not isinstance(a, dict):
            errors.append(f'assumptions[{i}] must be an object.')
            continue
        errors += require_keys(a, fields, f'assumptions[{i}]')
        aid = a.get('id')
        if aid in ids:
            errors.append(f'Duplicate assumption id: {aid}.')
        ids.add(aid)
        for key in ['statement','domain_meaning','violation_consequence']:
            if not nonempty(a.get(key)):
                errors.append(f'{aid}: {key} must be non-empty.')
        if not nonempty(a.get('proof_role')):
            warnings.append(f'{aid}: no proof_role is recorded; verify the assumption is necessary rather than decorative.')
        if a.get('testable') is True and not nonempty(a.get('stress_test')):
            errors.append(f'{aid}: testable assumption requires a stress_test.')
    return errors, warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('assumption_json')
    args = ap.parse_args()
    return finish(*validate(load_json(args.assumption_json)))


if __name__ == '__main__':
    fail_closed(main)
