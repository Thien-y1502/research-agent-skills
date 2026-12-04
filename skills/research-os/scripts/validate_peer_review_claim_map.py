#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
from common import fail_closed, finish, load_json, nonempty, require_keys

VALID = {'VERIFIED_AT_REVIEW_LEVEL','SUPPORTED','PARTIALLY_SUPPORTED','LIKELY_GAP','CLEAR_ERROR','UNRESOLVED','NOT_ENOUGH_DETAIL','NOT_APPLICABLE'}


def validate(data):
    errors,warnings=[],[]
    errors += require_keys(data,['manuscript_id','claims'])
    claims=data.get('claims') if isinstance(data,dict) else None
    if not isinstance(claims,list) or not claims:
        errors.append('claims must be a non-empty list.')
        return errors,warnings
    ids=set()
    for i,c in enumerate(claims):
        if not isinstance(c,dict):
            errors.append(f'claims[{i}] must be an object.')
            continue
        errors += require_keys(c,['id','location','text','type','claimed_support','review_status','concerns'],f'claims[{i}]')
        cid=c.get('id')
        if cid in ids: errors.append(f'Duplicate claim id: {cid}.')
        ids.add(cid)
        if c.get('review_status') not in VALID:
            errors.append(f'{cid}: invalid review_status {c.get("review_status")!r}.')
        if not nonempty(c.get('location')) or not nonempty(c.get('text')):
            errors.append(f'{cid}: location and text are required.')
        if c.get('review_status') in {'LIKELY_GAP','CLEAR_ERROR'} and not nonempty(c.get('concerns')):
            errors.append(f'{cid}: adverse review status requires specific concerns.')
    return errors,warnings


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('review_map_json'); args=ap.parse_args()
    return finish(*validate(load_json(args.review_map_json)))

if __name__=='__main__': fail_closed(main)
