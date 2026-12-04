#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
from common import fail_closed, finish, load_json, nonempty, require_keys

REQUIRED_LEAKAGE = {
    'train_test_overlap','duplicate_near_duplicate','entity_identity_overlap',
    'future_information','target_derived_features','global_preprocessing_fit','selection_on_test'
}
UNRESOLVED = {'', 'NOT_CHECKED', 'UNKNOWN', 'TBD', 'UNRESOLVED'}


def unresolved(v):
    return str(v).strip().upper() in UNRESOLVED


def validate(data):
    errors, warnings = [], []
    errors += require_keys(data, ['project_id','datasets'])
    datasets = data.get('datasets') if isinstance(data, dict) else None
    if not isinstance(datasets, list) or not datasets:
        errors.append('datasets must be a non-empty list.')
        return errors, warnings
    ids=set()
    for i,d in enumerate(datasets):
        if not isinstance(d,dict):
            errors.append(f'datasets[{i}] must be an object.'); continue
        req=['id','name','version','source','license','population_or_system','observation_unit',
             'independent_statistical_unit','target_definition','preprocessing_fit_scope','split',
             'counts','leakage_audit','missingness','known_biases','expected_shift','exclusions','provenance_verified']
        errors += require_keys(d,req,f'datasets[{i}]')
        did=d.get('id')
        if did in ids: errors.append(f'Duplicate dataset id: {did}.')
        ids.add(did)
        for k in ['name','version','source','license','population_or_system','observation_unit','independent_statistical_unit','target_definition']:
            if not nonempty(d.get(k)): errors.append(f'{did}: {k} must be non-empty.')
        if d.get('provenance_verified') is not True:
            errors.append(f'{did}: provenance_verified must be true before confirmatory execution.')
        split=d.get('split')
        errors += require_keys(split,['policy','entity_grouping','temporal_ordering','split_hash','test_locked'],f'{did}.split')
        if isinstance(split,dict):
            if split.get('test_locked') is not True:
                warnings.append(f'{did}: test split is not marked locked; confirmatory status is at risk.')
            if not nonempty(split.get('split_hash')):
                errors.append(f'{did}: split_hash must be recorded before final execution.')
        leak=d.get('leakage_audit')
        if not isinstance(leak,dict):
            errors.append(f'{did}: leakage_audit must be an object.')
        else:
            missing=REQUIRED_LEAKAGE-set(leak)
            if missing: errors.append(f'{did}: missing leakage checks: {sorted(missing)}.')
            for k in REQUIRED_LEAKAGE & set(leak):
                if unresolved(leak[k]): errors.append(f'{did}: leakage check {k} is unresolved.')
        counts=d.get('counts')
        if not isinstance(counts,dict) or not all(k in counts for k in ['total','train','validation','test']):
            warnings.append(f'{did}: split counts are incomplete; reviewers may be unable to audit class/sample support.')
    return errors,warnings


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('data_audit_json'); args=ap.parse_args()
    return finish(*validate(load_json(args.data_audit_json)))
if __name__=='__main__': fail_closed(main)
