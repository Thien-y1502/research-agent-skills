#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import json
import sys
from pathlib import Path

ALLOWED_STAGE_STATES = {
    'NOT_STARTED','IN_PROGRESS','PASS','CONDITIONAL_PASS','FAIL','UNRESOLVED',
    'NOT_TESTED','REDESIGN','RESCOPE','MERGE','DROP','FROZEN',
    'USER_EXECUTION_REQUIRED','INVALIDATED'
}
ALLOWED_NOVELTY_STATES = {
    'HYPOTHESIS','CANDIDATE','PRIOR_ART_SEARCHED','EQUIVALENCE_SEARCHED',
    'ADVERSARIAL_SEARCHED','SURVIVES_DOCUMENTED_SEARCH_BOUNDARY'
}
ALLOWED_CLAIM_STATES = {
    'OBSERVED','DERIVED','PROVEN','SUPPORTED','PARTIALLY_SUPPORTED','INFERRED',
    'HYPOTHESIZED','CONJECTURED','UNVERIFIED','UNRESOLVED','REJECTED'
}
FINAL_CLAIM_STATES = {'PROVEN','SUPPORTED','PARTIALLY_SUPPORTED','REJECTED','UNRESOLVED'}


def load_json(path):
    p = Path(path)
    with p.open('r', encoding='utf-8') as f:
        return json.load(f)


def nonempty(value):
    if value is None:
        return False
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, (list, dict, tuple, set)):
        return len(value) > 0
    return True


def require_keys(obj, keys, prefix=''):
    errors = []
    if not isinstance(obj, dict):
        return [f'{prefix or "object"} must be an object.']
    for key in keys:
        if key not in obj:
            errors.append(f'Missing required field: {prefix + "." if prefix else ""}{key}.')
    return errors


def finish(errors=None, warnings=None, details=None):
    errors = errors or []
    warnings = warnings or []
    payload = {
        'status': 'PASS' if not errors else 'FAIL',
        'errors': errors,
        'warnings': warnings,
    }
    if details is not None:
        payload['details'] = details
    print(json.dumps(payload, indent=2, ensure_ascii=False))
    return 0 if not errors else 1


def fail_closed(main_fn):
    try:
        rc = main_fn()
        raise SystemExit(0 if rc is None else rc)
    except SystemExit:
        raise
    except Exception as exc:
        print(json.dumps({
            'status': 'ERROR',
            'errors': [f'{type(exc).__name__}: {exc}'],
            'warnings': ['Validator error is not a PASS. Resolve the parser/runtime problem.']
        }, indent=2, ensure_ascii=False))
        raise SystemExit(2)
