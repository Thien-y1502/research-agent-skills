#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
from common import fail_closed, finish, load_json, nonempty, require_keys

VALID_VERIFY = {'VERIFIED','PARTIAL','UNVERIFIED','RETRACTED_OR_CORRECTED'}
VALID_TYPES = {'journal','conference','preprint','review','book','dataset','standard','other'}


def validate(data):
    errors, warnings = [], []
    errors += require_keys(data, ['project_id','search_boundary','papers'])
    if errors:
        return errors, warnings
    sb = data.get('search_boundary')
    errors += require_keys(sb, ['date_started','last_refreshed','sources','date_range','query_families','forward_backward_snowballing','unresolved_access_gaps'], 'search_boundary')
    if isinstance(sb, dict):
        for key in ['sources','query_families']:
            if not nonempty(sb.get(key)):
                errors.append(f'search_boundary.{key} must be non-empty.')
        if sb.get('forward_backward_snowballing') is not True:
            warnings.append('Forward/backward snowballing is not marked complete; novelty boundary may be weak.')
    papers = data.get('papers')
    if not isinstance(papers, list) or not papers:
        errors.append('papers must be a non-empty list.')
        return errors, warnings
    ids = set()
    closest = 0
    journal = 0
    conference = 0
    verified = 0
    for i, p in enumerate(papers):
        if not isinstance(p, dict):
            errors.append(f'papers[{i}] must be an object.')
            continue
        errors += require_keys(p, ['id','title','year','venue','publication_type','closest_work','problem','assumptions','technical_object','method','evaluation','limitations','verification_status'], f'papers[{i}]')
        pid = p.get('id')
        if not nonempty(pid):
            errors.append(f'papers[{i}].id must be non-empty.')
        elif pid in ids:
            errors.append(f'Duplicate paper id: {pid}.')
        else:
            ids.add(pid)
        typ = str(p.get('publication_type','')).lower()
        if typ not in VALID_TYPES:
            errors.append(f'{pid or i}: invalid publication_type {typ!r}.')
        if typ == 'journal':
            journal += 1
            if not nonempty(p.get('doi')):
                warnings.append(f'{pid}: journal article has no DOI; verify metadata manually.')
        if typ == 'conference':
            conference += 1
        if p.get('closest_work') is True:
            closest += 1
        if p.get('verification_status') not in VALID_VERIFY:
            errors.append(f'{pid}: invalid verification_status.')
        if p.get('verification_status') == 'VERIFIED':
            verified += 1
        if not nonempty(p.get('claims_supported')):
            warnings.append(f'{pid}: claims_supported is empty; semantic citation role is not recorded.')
    if closest < 3:
        warnings.append(f'Only {closest} closest works are marked. Thorough novelty audits normally require at least 3-5 deep closest-work records.')
    if verified < len(papers):
        warnings.append(f'{verified}/{len(papers)} literature records are marked VERIFIED.')
    return errors, warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ledger_json')
    args = ap.parse_args()
    return finish(*validate(load_json(args.ledger_json)))


if __name__ == '__main__':
    fail_closed(main)
