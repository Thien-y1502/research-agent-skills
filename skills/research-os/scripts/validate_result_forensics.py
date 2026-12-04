#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
from common import fail_closed, finish, load_json, nonempty, require_keys

VALID={'PASS','CONDITIONAL_PASS','FAIL','INCONCLUSIVE','UNRESOLVED'}
PASSLIKE={'PASS','CONDITIONAL_PASS'}


def validate(data):
    errors,warnings=[],[]
    req=['project_id','experiment_id','contract_hash','package_integrity','deviations','research_questions','theory_experiment_alignment','baseline_fairness','statistical_validity','reproducibility','final_test_influenced_redesign','confirmation_evidence','overall_status']
    errors += require_keys(data,req)
    if errors: return errors,warnings
    pi=data.get('package_integrity')
    errors += require_keys(pi,['complete','config_match','split_match','required_runs_complete','exceptions_reviewed','nan_inf_reviewed'],'package_integrity')
    if isinstance(pi,dict):
        for k in ['complete','config_match','split_match','required_runs_complete','exceptions_reviewed','nan_inf_reviewed']:
            if pi.get(k) is not True: errors.append(f'package_integrity.{k} must be true before scientific PASS.')
    rqs=data.get('research_questions')
    if not isinstance(rqs,list) or not rqs: errors.append('research_questions must be non-empty.'); return errors,warnings
    for i,r in enumerate(rqs):
        if not isinstance(r,dict): errors.append(f'research_questions[{i}] must be an object.'); continue
        fields=['id','claim_ids','status','proposed_summary','strongest_baseline','comparison_delta','confidence_interval','statistical_test','effect_size','falsifier_triggered','mechanism_evidence','robustness_evidence','cost_evidence','negative_or_null_findings','scope_limit']
        errors += require_keys(r,fields,f'research_questions[{i}]')
        status=r.get('status')
        if status not in VALID: errors.append(f'{r.get("id")}: invalid status {status!r}.')
        if status in PASSLIKE:
            for k in ['proposed_summary','strongest_baseline','confidence_interval','effect_size','scope_limit']:
                if not nonempty(r.get(k)): errors.append(f'{r.get("id")}: PASS-like result requires {k}.')
            if r.get('falsifier_triggered') is True: errors.append(f'{r.get("id")}: cannot PASS while its registered falsifier is triggered.')
    for k in ['theory_experiment_alignment','baseline_fairness','statistical_validity','reproducibility']:
        if data.get(k) not in VALID: errors.append(f'{k} must use a valid forensic status.')
    overall=data.get('overall_status')
    if overall not in VALID: errors.append(f'Invalid overall_status: {overall!r}.')
    if overall in PASSLIKE:
        for k in ['theory_experiment_alignment','baseline_fairness','statistical_validity','reproducibility']:
            if data.get(k) not in PASSLIKE: errors.append(f'overall {overall} is incompatible with {k}={data.get(k)}.')
    if data.get('final_test_influenced_redesign') is True:
        ce=str(data.get('confirmation_evidence','')).upper()
        if not nonempty(ce) or ce in {'NOT_REQUIRED','NONE','N/A'}:
            errors.append('Final-test-informed redesign requires fresh independent confirmation or explicit demotion of evidence before confirmatory claims.')
    if data.get('deviations'):
        warnings.append('Protocol deviations are recorded; inspect whether confirmatory status or claim scope must be reduced.')
    return errors,warnings


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('result_forensics_json'); args=ap.parse_args()
    return finish(*validate(load_json(args.result_forensics_json)))
if __name__=='__main__': fail_closed(main)
