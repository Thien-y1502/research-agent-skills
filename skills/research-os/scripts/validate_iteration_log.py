#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
from common import fail_closed, finish, load_json, nonempty, require_keys

VALID_DECISIONS={'CONTINUE','FREEZE','REDESIGN','ABANDON','RESCOPE'}


def validate(data):
    errors,warnings=[],[]
    errors += require_keys(data,['project_id','iterations'])
    its=data.get('iterations') if isinstance(data,dict) else None
    if not isinstance(its,list): errors.append('iterations must be a list.'); return errors,warnings
    for i,x in enumerate(its):
        if not isinstance(x,dict): errors.append(f'iterations[{i}] must be an object.'); continue
        req=['id','trigger','evidence_examined','final_test_examined','diagnosis','change','scientific_justification','seeds_removed','metrics_removed','previous_test_demoted_to_development','independent_confirmation_plan','decision']
        errors += require_keys(x,req,f'iterations[{i}]')
        iid=x.get('id',i)
        for k in ['trigger','diagnosis','change','scientific_justification']:
            if not nonempty(x.get(k)): errors.append(f'{iid}: {k} must be non-empty.')
        if x.get('seeds_removed'): errors.append(f'{iid}: seeds_removed is non-empty; seed cherry-picking is prohibited unless runs are objectively invalid and fully documented elsewhere.')
        if x.get('metrics_removed'): warnings.append(f'{iid}: metrics were removed; verify removal was pre-specified/invalidity-based rather than outcome-based.')
        if x.get('final_test_examined') is True:
            demoted=x.get('previous_test_demoted_to_development') is True
            plan=str(x.get('independent_confirmation_plan','')).strip().upper()
            if not demoted or plan in {'','NOT_REQUIRED','NONE','N/A'}:
                errors.append(f'{iid}: material iteration after inspecting final test requires demotion to development and independent confirmation planning.')
        if x.get('decision') not in VALID_DECISIONS: errors.append(f'{iid}: invalid decision.')
    return errors,warnings


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('iteration_log_json'); args=ap.parse_args()
    return finish(*validate(load_json(args.iteration_log_json)))
if __name__=='__main__': fail_closed(main)
