#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
from common import fail_closed, finish, load_json, nonempty, require_keys

VALID_ORIGINS = {'INHERITED','ADAPTED','PROPOSED'}


def validate(data):
    errors, warnings = [], []
    errors += require_keys(data, ['project_id','objects'])
    objects = data.get('objects') if isinstance(data,dict) else None
    if not isinstance(objects, list) or not objects:
        errors.append('objects must be a non-empty list.')
        return errors, warnings
    ids = set()
    req = ['id','origin','scientific_role','algorithm_step','code_location','inputs','outputs','unit_or_range','approximation_or_stabilization','tests','experiment_refs','known_deviations']
    for i,o in enumerate(objects):
        if not isinstance(o, dict):
            errors.append(f'objects[{i}] must be an object.')
            continue
        errors += require_keys(o, req, f'objects[{i}]')
        oid = o.get('id')
        if oid in ids:
            errors.append(f'Duplicate object id: {oid}.')
        ids.add(oid)
        if o.get('origin') not in VALID_ORIGINS:
            errors.append(f'{oid}: origin must be one of {sorted(VALID_ORIGINS)}.')
        for key in ['scientific_role','algorithm_step','code_location','inputs','outputs','tests','experiment_refs']:
            if not nonempty(o.get(key)):
                errors.append(f'{oid}: {key} must be non-empty.')
        if o.get('origin') in {'INHERITED','ADAPTED'} and not nonempty(o.get('source')):
            warnings.append(f'{oid}: inherited/adapted object has no source field; add primary source provenance.')
        if o.get('known_deviations'):
            warnings.append(f'{oid}: implementation deviations are recorded and require claim/theory reconciliation.')
    return errors, warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('formula_map_json')
    args = ap.parse_args()
    return finish(*validate(load_json(args.formula_map_json)))


if __name__ == '__main__':
    fail_closed(main)
