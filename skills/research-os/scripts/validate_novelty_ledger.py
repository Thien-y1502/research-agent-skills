#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
from common import ALLOWED_NOVELTY_STATES, fail_closed, finish, load_json, nonempty, require_keys

VALID_DECISIONS = {'SURVIVES_DOCUMENTED_SEARCH_BOUNDARY','REDESIGN','RESCOPE','MERGE','DROP','UNRESOLVED'}
REQUIRED_COLLISION_TYPES = {'exact','mathematical_equivalence'}


def validate(data):
    errors, warnings = [], []
    req = ['project_id','novelty_state','candidate_contribution','technical_obstruction','new_technical_object','mechanism','algorithmic_consequence','gap_types','closest_work_ids','collision_searches','reviewer2_attack','surviving_differentiator','documented_search_boundary','unresolved_collision_risks','decision']
    errors += require_keys(data, req)
    if errors:
        return errors, warnings
    state = data.get('novelty_state')
    if state not in ALLOWED_NOVELTY_STATES:
        errors.append(f'Invalid novelty_state: {state}.')
    if data.get('decision') not in VALID_DECISIONS:
        errors.append(f'Invalid decision: {data.get("decision")}.')
    for key in ['candidate_contribution','technical_obstruction','new_technical_object','mechanism','algorithmic_consequence','gap_types','collision_searches','reviewer2_attack','documented_search_boundary']:
        if not nonempty(data.get(key)):
            errors.append(f'{key} must be non-empty.')
    closest = data.get('closest_work_ids')
    if not isinstance(closest, list):
        errors.append('closest_work_ids must be a list.')
        closest = []
    collision_types = {x.get('type') for x in data.get('collision_searches',[]) if isinstance(x,dict)}
    missing = REQUIRED_COLLISION_TYPES - collision_types
    if missing:
        errors.append('Missing required collision search types: ' + ', '.join(sorted(missing)))
    if data.get('decision') == 'SURVIVES_DOCUMENTED_SEARCH_BOUNDARY':
        if len(closest) < 3:
            errors.append('A surviving novelty claim requires at least 3 closest-work IDs.')
        if state != 'SURVIVES_DOCUMENTED_SEARCH_BOUNDARY':
            errors.append('decision survives but novelty_state is not SURVIVES_DOCUMENTED_SEARCH_BOUNDARY.')
        if not nonempty(data.get('surviving_differentiator')):
            errors.append('A surviving novelty claim requires a factual surviving_differentiator.')
    if data.get('unresolved_collision_risks'):
        warnings.append('Unresolved collision risks remain; manuscript novelty wording must be scoped accordingly.')
    return errors, warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('novelty_json')
    args = ap.parse_args()
    return finish(*validate(load_json(args.novelty_json)))


if __name__ == '__main__':
    fail_closed(main)
