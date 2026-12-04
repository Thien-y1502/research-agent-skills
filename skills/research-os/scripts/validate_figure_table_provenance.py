#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
from common import fail_closed, finish, load_json, nonempty, require_keys


def validate(data):
    errors, warnings = [], []
    errors += require_keys(data, ['project_id','artifacts'])
    arts = data.get('artifacts') if isinstance(data,dict) else None
    if not isinstance(arts, list) or not arts:
        errors.append('artifacts must be a non-empty list.')
        return errors, warnings
    ids = set()
    req = ['id','type','filename','scientific_question','claim_ids','source_files','filters','aggregation','statistical_unit','uncertainty','generator','interpretation_limit']
    for i,a in enumerate(arts):
        if not isinstance(a, dict):
            errors.append(f'artifacts[{i}] must be an object.')
            continue
        errors += require_keys(a, req, f'artifacts[{i}]')
        aid = a.get('id')
        if aid in ids:
            errors.append(f'Duplicate artifact id: {aid}.')
        ids.add(aid)
        if a.get('type') not in {'figure','table'}:
            errors.append(f'{aid}: type must be figure or table.')
        for key in ['filename','scientific_question','claim_ids','source_files','generator']:
            if not nonempty(a.get(key)):
                errors.append(f'{aid}: {key} must be non-empty.')
        if str(a.get('uncertainty','')).strip().lower() in {'','none','not applicable','n/a'}:
            warnings.append(f'{aid}: uncertainty is absent/not applicable; verify this is scientifically justified.')
    return errors, warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('provenance_json')
    args = ap.parse_args()
    return finish(*validate(load_json(args.provenance_json)))


if __name__ == '__main__':
    fail_closed(main)
