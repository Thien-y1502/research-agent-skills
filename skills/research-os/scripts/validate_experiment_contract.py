#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
from common import fail_closed, finish, load_json, nonempty, require_keys

REQUIRED = [
    'experiment_id','scientific_version','frozen_before_final_test','research_questions','datasets',
    'method','baselines','metrics','statistical_unit','replication_plan','statistical_plan',
    'ablations','negative_controls','robustness','cost_measurements','falsifiers',
    'success_failure_rules','claim_map','test_set_reuse_policy','deviations_require_log'
]


def validate(data):
    errors,warnings=[],[]
    for key in REQUIRED:
        if key not in data: errors.append(f'Missing required field: {key}.')
    if errors: return errors,warnings
    if data.get('frozen_before_final_test') is not True:
        errors.append('frozen_before_final_test must be true for confirmatory final-test use.')
    if data.get('deviations_require_log') is not True:
        errors.append('deviations_require_log must be true.')
    for key in ['research_questions','datasets','baselines','ablations','negative_controls','robustness','cost_measurements','falsifiers','success_failure_rules']:
        if not nonempty(data.get(key)): errors.append(f'{key} must be non-empty.')
    method=data.get('method')
    errors += require_keys(method,['name','scientific_identity','config','information_access'],'method')
    metrics=data.get('metrics')
    errors += require_keys(metrics,['primary','secondary','exploratory','direction'],'metrics')
    if isinstance(metrics,dict) and not nonempty(metrics.get('primary')):
        errors.append('metrics.primary must be non-empty.')
    repl=data.get('replication_plan')
    errors += require_keys(repl,['seeds_or_repetitions','paired_across_methods','justification'],'replication_plan')
    if isinstance(repl,dict):
        reps=repl.get('seeds_or_repetitions')
        if not isinstance(reps,list) or not reps: errors.append('replication_plan.seeds_or_repetitions must be a non-empty list.')
        elif len(reps)<3 and not nonempty(repl.get('justification')): errors.append('Fewer than three repetitions require an explicit justification.')
    stat=data.get('statistical_plan')
    errors += require_keys(stat,['estimand','uncertainty','tests','effect_sizes','multiplicity','resampling_unit'],'statistical_plan')
    if isinstance(stat,dict):
        for key in ['estimand','uncertainty','resampling_unit']:
            if not nonempty(stat.get(key)): errors.append(f'statistical_plan.{key} must be non-empty.')
    rq_ids=set()
    for i,rq in enumerate(data.get('research_questions',[])):
        errors += require_keys(rq,['id','question','claim_ids','supporting_result','falsifier'],f'research_questions[{i}]')
        if not isinstance(rq,dict): continue
        rid=rq.get('id')
        if rid in rq_ids: errors.append(f'Duplicate research question id: {rid}.')
        rq_ids.add(rid)
        if not nonempty(rq.get('falsifier')): errors.append(f'{rid}: falsifier must be explicit.')
    datasets=data.get('datasets',[])
    for i,d in enumerate(datasets):
        errors += require_keys(d,['name','version','provenance','license','population_or_system','statistical_unit','split_policy','split_hash','leakage_checks','known_biases'],f'datasets[{i}]')
        if isinstance(d,dict) and not nonempty(d.get('leakage_checks')): errors.append(f'datasets[{i}].leakage_checks must be non-empty.')
    roles=set()
    for i,b in enumerate(data.get('baselines',[])):
        errors += require_keys(b,['name','role','source','tuning_budget','compute_budget','information_access','fairness_notes'],f'baselines[{i}]')
        if isinstance(b,dict): roles.add(b.get('role'))
    if not roles.intersection({'closest','best-known','strong-recent'}):
        warnings.append('No baseline is labeled closest, best-known, or strong-recent; verify frontier fairness.')
    claim_map=data.get('claim_map')
    if not isinstance(claim_map,dict) or not claim_map:
        errors.append('claim_map must be a non-empty object.')
    else:
        for cid,rqs in claim_map.items():
            if not isinstance(rqs,list) or not rqs: errors.append(f'claim_map[{cid}] must map to at least one RQ.')
            for rq in rqs or []:
                if rq not in rq_ids: errors.append(f'claim_map[{cid}] references unknown RQ: {rq}.')
    return errors,warnings


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('contract_json'); args=ap.parse_args()
    return finish(*validate(load_json(args.contract_json)))

if __name__=='__main__': fail_closed(main)
