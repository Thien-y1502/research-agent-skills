#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
from common import ALLOWED_NOVELTY_STATES, ALLOWED_STAGE_STATES, fail_closed, finish, load_json, nonempty

REQUIRED_STAGES = [
    'idea','significance','literature','closest_work','novelty','research_questions','formalization',
    'method','theory','data','experiment_spec','notebook','execution','result_forensics',
    'experiment_freeze','claim_freeze','manuscript_architecture','writing','citation_audit',
    'visual_audit','latex_audit','review','submission'
]
READY = {'PASS','FROZEN'}


def validate(data):
    errors, warnings = [], []
    if not nonempty(data.get('project_id')):
        errors.append('project_id is required.')
    if not nonempty(data.get('central_question')):
        warnings.append('central_question is empty; full-project governance is incomplete.')
    novelty = data.get('novelty_state')
    if novelty not in ALLOWED_NOVELTY_STATES:
        errors.append(f'Invalid novelty_state: {novelty!r}.')
    stages = data.get('stages')
    if not isinstance(stages, dict):
        return ['stages must be an object.'], warnings
    for stage in REQUIRED_STAGES:
        if stage not in stages:
            errors.append(f'Missing stage: {stage}.')
        elif stages[stage] not in ALLOWED_STAGE_STATES:
            errors.append(f'Invalid state for {stage}: {stages[stage]!r}.')
    if errors:
        return errors, warnings
    if stages['execution'] == 'PASS':
        warnings.append('execution=PASS is unusual; prefer PASS only after returned outputs are verified, otherwise USER_EXECUTION_REQUIRED or FROZEN downstream.')
    if stages['result_forensics'] in READY:
        if stages['execution'] not in {'PASS','FROZEN'}:
            errors.append('Result forensics cannot pass before execution evidence is available.')
    if stages['experiment_freeze'] in READY:
        for dep in ['experiment_spec','result_forensics']:
            if stages[dep] not in READY:
                errors.append(f'Experiment freeze cannot pass while {dep} is {stages[dep]}.')
    if stages['claim_freeze'] in READY and stages['experiment_freeze'] not in READY:
        errors.append('Claim freeze cannot pass before experiment freeze.')
    if stages['writing'] in {'IN_PROGRESS','PASS','FROZEN','CONDITIONAL_PASS'}:
        for dep in ['claim_freeze','manuscript_architecture']:
            if stages[dep] not in READY:
                errors.append(f'Writing cannot start before {dep} is PASS/FROZEN.')
    if stages['submission'] in {'PASS','FROZEN','CONDITIONAL_PASS'}:
        for dep in ['writing','citation_audit','visual_audit','latex_audit','review']:
            if stages[dep] not in READY:
                errors.append(f'Submission cannot be ready while {dep} is {stages[dep]}.')
    if stages['novelty'] in READY and novelty not in {'ADVERSARIAL_SEARCHED','SURVIVES_DOCUMENTED_SEARCH_BOUNDARY'}:
        errors.append('Novelty stage cannot PASS/FREEZE before adversarial novelty search.')
    if not data.get('blocking_issues') and any(v in {'FAIL','UNRESOLVED','INVALIDATED'} for v in stages.values()):
        warnings.append('A FAIL/UNRESOLVED/INVALIDATED stage exists but blocking_issues is empty.')
    return errors, warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('state_json')
    args = ap.parse_args()
    return finish(*validate(load_json(args.state_json)))


if __name__ == '__main__':
    fail_closed(main)
