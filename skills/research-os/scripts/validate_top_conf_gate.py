#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Structural audit of top conference decision-quality records.

The audit does not certify novelty, correctness, or acceptance probability.
"""
import argparse
import json
from pathlib import Path

GATE_KEYS = (
    'G1_problem', 'G2_prior_art', 'G3_mechanism', 'G4_theory_if_claimed',
    'G5_evidence_plan', 'G6_evidence_inspected', 'G7_adversarial_decision',
    'G8_venue_submission',
)
STATES = {
    'NOT_STARTED', 'IN_PROGRESS', 'PASS', 'CONDITIONAL_PASS', 'FAIL',
    'UNRESOLVED', 'NOT_TESTED', 'REDESIGN', 'RESCOPE', 'MERGE', 'DROP',
    'FROZEN', 'USER_EXECUTION_REQUIRED', 'INVALIDATED',
}
JUDGMENTS = {
    'SUPPORTED', 'PARTIALLY_SUPPORTED', 'UNVERIFIED', 'UNRESOLVED',
    'HYPOTHESIZED', 'REJECTED',
}
EVIDENCE = {
    'OBSERVED', 'DERIVED', 'PROVEN', 'SUPPORTED', 'PARTIALLY_SUPPORTED',
    'INFERRED', 'HYPOTHESIZED', 'CONJECTURED', 'UNVERIFIED',
    'UNRESOLVED', 'REJECTED', 'NOT_TESTED',
}
SOURCE_KINDS = {
    'OFFICIAL_VENUE_POLICY', 'EXTERNAL_EDITORIAL_REVIEW',
    'INDEPENDENT_HUMAN', 'INTERNAL_OR_AI_SIMULATION',
    'AUTHOR_RESPONSE', 'AUTHOR_CLAIM', 'VERIFIED_RAW_RESULT',
    'INDEPENDENT_VERIFICATION',
}
SEVERITIES = {'BLOCKING', 'MAJOR_NONBLOCKING', 'MINOR_OPTIONAL'}
RESOLUTIONS = {'OPEN', 'RESOLVED', 'PARTIAL', 'CLAIM_NARROWED', 'NOT_TESTED'}


def validate(obj):
    errors, warnings = [], []
    if not isinstance(obj, dict):
        return ['Root is not an object'], []
    if obj.get('schema_version') != 'q1-topconf-gate/v1':
        errors.append('schema_version must equal q1-topconf-gate/v1')

    venue = obj.get('venue')
    if not isinstance(venue, dict):
        errors.append('venue must be an object')
        venue = {}
    for k in ('name', 'year', 'track', 'contribution_type', 'official_policy_url', 'policy_verified_on'):
        if not isinstance(venue.get(k), str) or not venue[k].strip():
            errors.append(f'venue.{k} must be a nonempty string')

    study = obj.get('study')
    if not isinstance(study, dict):
        errors.append('study must be an object')
        study = {}
    for k in ('research_question', 'target_audience', 'central_claim',
              'technical_obstruction', 'new_object_or_insight', 'mechanism',
              'distinguishing_prediction', 'kill_or_pivot_condition'):
        if not isinstance(study.get(k), str) or not study[k].strip():
            errors.append(f'study.{k} must be a nonempty string')
    if not isinstance(study.get('closest_prior_work'), list):
        errors.append('study.closest_prior_work must be an array')

    gates = obj.get('gates')
    if not isinstance(gates, dict):
        errors.append('gates must be an object')
        gates = {}
    for key in GATE_KEYS:
        if gates.get(key) not in STATES:
            errors.append(f'gates.{key} must use canonical research state')

    criteria = obj.get('criterion_findings')
    if not isinstance(criteria, dict):
        errors.append('criterion_findings must be an object')
        criteria = {}
    for key in ('originality', 'significance', 'soundness', 'clarity'):
        c = criteria.get(key)
        if not isinstance(c, dict):
            errors.append(f'criterion_findings.{key} must be an object')
            continue
        if c.get('status') not in STATES:
            errors.append(f'criterion_findings.{key}.status invalid')
        if not isinstance(c.get('basis'), str) or not c['basis'].strip():
            errors.append(f'criterion_findings.{key}.basis missing')

    judgments = obj.get('judgments')
    if not isinstance(judgments, dict):
        errors.append('judgments must be an object')
        judgments = {}
    for key in ('scientifically_credible', 'venue_competitive', 'high_impact_potential'):
        if judgments.get(key) not in JUDGMENTS:
            errors.append(f'judgments.{key} invalid')

    for key in ('decision_changing_concerns', 'review_sources', 'blocking_issues', 'residual_uncertainty'):
        if not isinstance(obj.get(key), list):
            errors.append(f'{key} must be an array')

    if not isinstance(obj.get('recommended_next_action'), str) or not obj['recommended_next_action'].strip():
        errors.append('recommended_next_action must be a nonempty string')

    concerns = obj.get('decision_changing_concerns', [])
    if isinstance(concerns, list):
        for i, c in enumerate(concerns):
            if not isinstance(c, dict):
                errors.append(f'concern[{i}] must be an object')
                continue
            for key in ('id', 'claim_affected', 'concern_and_location', 'causal_impact',
                        'decision_changer', 'smallest_sufficient_action', 'counterfactual_if_unfixed'):
                if not isinstance(c.get(key), str) or not c[key].strip():
                    errors.append(f'concern[{i}].{key} required')
            if c.get('severity') not in SEVERITIES:
                errors.append(f'concern[{i}].severity invalid')
            if c.get('evidence_status') not in EVIDENCE:
                errors.append(f'concern[{i}].evidence_status invalid')
            if c.get('resolution') not in RESOLUTIONS:
                errors.append(f'concern[{i}].resolution invalid')
            if c.get('source_kind') not in SOURCE_KINDS:
                errors.append(f'concern[{i}].source_kind invalid')

    sources = obj.get('review_sources', [])
    if isinstance(sources, list):
        for i, src in enumerate(sources):
            if not isinstance(src, dict) or src.get('source_kind') not in SOURCE_KINDS:
                errors.append(f'review_sources[{i}].source_kind invalid or object missing')

    if 'acceptance_probability' in obj or 'guaranteed_accept' in obj or obj.get('proven_novel') is True:
        errors.append('Unsupported acceptance or proven-novel assertions prohibited')

    if gates.get('G8_venue_submission') == 'PASS':
        required_pass = ('G1_problem', 'G2_prior_art', 'G3_mechanism',
                         'G5_evidence_plan', 'G6_evidence_inspected',
                         'G7_adversarial_decision')
        for k in required_pass:
            if gates.get(k) not in ('PASS', 'CONDITIONAL_PASS'):
                errors.append(f'G8 PASS requires prior gate {k} PASS or CONDITIONAL_PASS')
        if gates.get('G6_evidence_inspected') != 'PASS':
            errors.append('G8 PASS requires inspected evidence at G6 PASS')
        if gates.get('G4_theory_if_claimed') in ('FAIL', 'INVALIDATED', 'UNRESOLVED'):
            errors.append('G8 PASS with unresolved claimed theory is prohibited')
        if isinstance(obj.get('blocking_issues'), list) and obj['blocking_issues']:
            errors.append('G8 PASS prohibited while blocking_issues are open')
        url = venue.get('official_policy_url', '')
        if not url.startswith('https://'):
            errors.append('G8 PASS requires an official HTTPS policy URL')
        if venue.get('policy_verified_on') in ('NOT_TESTED', 'UNRESOLVED', ''):
            errors.append('G8 PASS requires official venue policy verified date')
        if judgments.get('scientifically_credible') != 'SUPPORTED':
            errors.append('G8 PASS requires scientifically_credible SUPPORTED')
        if judgments.get('venue_competitive') != 'SUPPORTED':
            errors.append('G8 PASS requires venue_competitive SUPPORTED')
        if isinstance(concerns, list) and any(
            isinstance(c, dict) and c.get('severity') == 'BLOCKING' and c.get('resolution') != 'RESOLVED'
            for c in concerns
        ):
            errors.append('G8 PASS prohibited with unresolved BLOCKING concern')

    if gates.get('G8_venue_submission') in ('NOT_TESTED', 'UNRESOLVED'):
        warnings.append('Submission gate unverified; record must not be presented as submission-ready')
    return errors, warnings


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('json_path')
    args = parser.parse_args()
    try:
        obj = json.loads(Path(args.json_path).read_text(encoding='utf-8'))
    except Exception as e:
        print('FAIL:', e)
        return 1
    errors, warnings = validate(obj)
    for msg in errors:
        print('ERROR:', msg)
    for msg in warnings:
        print('WARN:', msg)
    if errors:
        print('FAIL')
        return 1
    print('PASS: structural consistency only; not proof of acceptance or correctness')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
