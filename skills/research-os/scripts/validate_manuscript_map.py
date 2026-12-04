#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
from common import fail_closed, finish, load_json, nonempty, require_keys

REQUIRED_CHAIN = ['PROBLEM','GAP','METHOD','THEORY','EXPERIMENT','EVIDENCE','CONCLUSION']


def validate(data):
    errors, warnings = [], []
    errors += require_keys(data, ['project_id','central_question','argument_chain','contributions','section_claims'])
    if errors:
        return errors, warnings
    if not nonempty(data.get('central_question')):
        errors.append('central_question must be non-empty.')
    chain = data.get('argument_chain')
    if not isinstance(chain, list) or not chain:
        errors.append('argument_chain must be a non-empty list.')
    else:
        norm = [str(x).upper() for x in chain]
        missing = [x for x in REQUIRED_CHAIN if x not in norm]
        if missing:
            errors.append('argument_chain missing required scientific links: ' + ', '.join(missing))
    contrib = data.get('contributions')
    if not isinstance(contrib, list) or not contrib:
        errors.append('contributions must be a non-empty list.')
    else:
        if len(contrib) > 4:
            warnings.append(f'{len(contrib)} contributions declared; concise manuscript conventions typically prefer at most 3-4 central contributions.')
        ids=set()
        for i,c in enumerate(contrib):
            if not isinstance(c, dict):
                errors.append(f'contributions[{i}] must be an object.')
                continue
            errors += require_keys(c, ['id','claim_id','section','evidence_refs'], f'contributions[{i}]')
            if c.get('id') in ids:
                errors.append(f'Duplicate contribution id: {c.get("id")}.')
            ids.add(c.get('id'))
            if not nonempty(c.get('evidence_refs')):
                errors.append(f'{c.get("id")}: evidence_refs must be non-empty.')
    sections = data.get('section_claims')
    if not isinstance(sections, dict):
        errors.append('section_claims must be an object.')
    else:
        for s in ['abstract','introduction','results','conclusion']:
            if s not in sections:
                warnings.append(f'section_claims has no {s} entry.')
    return errors, warnings


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('manuscript_map_json')
    args=ap.parse_args()
    return finish(*validate(load_json(args.manuscript_map_json)))

if __name__=='__main__':
    fail_closed(main)
