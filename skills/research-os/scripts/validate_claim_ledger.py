#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
from common import ALLOWED_CLAIM_STATES, fail_closed, finish, load_json, nonempty

MANUSCRIPT_ALLOWED = {'OBSERVED','DERIVED','PROVEN','SUPPORTED','PARTIALLY_SUPPORTED'}
VALID_TYPES = {'descriptive','comparative','causal','theoretical','algorithmic','complexity_resource','robustness_generalization','deployment_practicality','novelty_positioning','mechanism','other'}


def validate(data):
    errors, warnings = [], []
    if not nonempty(data.get('project_id')):
        errors.append('project_id is required.')
    claims = data.get('claims')
    if not isinstance(claims, list) or not claims:
        errors.append('claims must be a non-empty list.')
        return errors, warnings
    ids = set()
    for i, claim in enumerate(claims):
        p = f'claims[{i}]'
        if not isinstance(claim, dict):
            errors.append(f'{p} must be an object.')
            continue
        cid = claim.get('id')
        if not nonempty(cid):
            errors.append(f'{p}.id is required.')
        elif cid in ids:
            errors.append(f'Duplicate claim id: {cid}.')
        else:
            ids.add(cid)
        if not nonempty(claim.get('text')):
            errors.append(f'{p}.text is required.')
        ctype = claim.get('type')
        if ctype not in VALID_TYPES:
            errors.append(f'{p}.type invalid: {ctype!r}.')
        status = claim.get('status')
        if status not in ALLOWED_CLAIM_STATES:
            errors.append(f'{p}.status invalid: {status!r}.')
            continue
        if not nonempty(claim.get('scope')):
            errors.append(f'{p}.scope is required.')
        evidence = claim.get('evidence', [])
        if status in {'PROVEN','SUPPORTED','PARTIALLY_SUPPORTED','OBSERVED','DERIVED'} and not evidence:
            errors.append(f'{p} status {status} requires evidence.')
        if claim.get('manuscript_allowed') is True and status not in MANUSCRIPT_ALLOWED:
            errors.append(f'{p} cannot be manuscript_allowed with status {status}.')
        if claim.get('manuscript_allowed') is True and not nonempty(claim.get('allowed_sections')):
            warnings.append(f'{p}: manuscript_allowed but allowed_sections is empty.')
        if status == 'PARTIALLY_SUPPORTED' and not nonempty(claim.get('scope')):
            errors.append(f'{p} PARTIALLY_SUPPORTED requires an explicit narrowed scope.')
        if status == 'PROVEN':
            types = {e.get('type') for e in evidence if isinstance(e, dict)}
            if not types.intersection({'proof','theorem','derivation'}):
                errors.append(f'{p} is PROVEN but evidence has no proof/theorem/derivation type.')
        if ctype == 'causal' and status in {'SUPPORTED','PROVEN'}:
            types = {e.get('type') for e in evidence if isinstance(e, dict)}
            if not types.intersection({'randomized_experiment','causal_identification','intervention','proof'}):
                warnings.append(f'{p}: causal claim lacks an explicit causal/interventional evidence type.')
        if ctype == 'deployment_practicality' and status == 'SUPPORTED':
            warnings.append(f'{p}: deployment/practicality claim requires evidence at the relevant deployment layer; verify simulator evidence is not overextended.')
        if claim.get('contradicting_evidence'):
            warnings.append(f'{p}: contradicting evidence is recorded; manuscript wording must acknowledge or resolve it.')
    return errors, warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('claim_ledger_json')
    args = ap.parse_args()
    return finish(*validate(load_json(args.claim_ledger_json)))


if __name__ == '__main__':
    fail_closed(main)
