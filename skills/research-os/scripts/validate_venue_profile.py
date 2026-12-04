#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
from common import fail_closed, finish, load_json, nonempty, require_keys


def validate(data, final=False):
    errors, warnings = [], []
    req = [
        'project_id', 'target_venue', 'article_type', 'official_guidelines_source',
        'guidelines_verified_date', 'template_source', 'page_limit',
        'page_limit_user_supplied', 'reference_style', 'anonymity',
        'ai_policy_checked', 'data_code_policy_checked', 'conflicts_or_open_questions'
    ]
    errors += require_keys(data, req)
    if errors:
        return errors, warnings
    for k in ['target_venue', 'article_type', 'official_guidelines_source', 'guidelines_verified_date', 'template_source', 'reference_style', 'anonymity']:
        if not nonempty(data.get(k)):
            errors.append(f'{k} must be non-empty.')

    # Support venue-based keys and legacy *_by_project_rule aliases as booleans.
    app_key = 'appendix_allowed_by_venue' if 'appendix_allowed_by_venue' in data else 'appendix_allowed_by_project_rule'
    sup_key = 'supplement_allowed_by_venue' if 'supplement_allowed_by_venue' in data else 'supplement_allowed_by_project_rule'
    if app_key not in data:
        errors.append('Missing required field: appendix_allowed_by_venue.')
    elif not isinstance(data.get(app_key), bool):
        errors.append(f'{app_key} must be a boolean.')
    if sup_key not in data:
        errors.append('Missing required field: supplement_allowed_by_venue.')
    elif not isinstance(data.get(sup_key), bool):
        errors.append(f'{sup_key} must be a boolean.')

    if data.get('ai_policy_checked') is not True:
        errors.append('Venue AI policy must be checked.')
    if data.get('data_code_policy_checked') is not True:
        errors.append('Venue data/code policy must be checked.')
    if final:
        if data.get('page_limit') is None or data.get('page_limit_user_supplied') is not True:
            errors.append('Final manuscript requires the project-specific page limit supplied/confirmed by the author or official venue guidelines; do not invent a default.')
        if data.get('conflicts_or_open_questions'):
            errors.append('Venue profile still contains unresolved conflicts/open questions.')
    elif data.get('page_limit') is None:
        warnings.append('page_limit is intentionally unresolved until supplied or verified from official venue guidelines.')
    return errors, warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('venue_profile_json')
    ap.add_argument('--final', action='store_true')
    args = ap.parse_args()
    return finish(*validate(load_json(args.venue_profile_json), args.final))


if __name__ == '__main__':
    fail_closed(main)
