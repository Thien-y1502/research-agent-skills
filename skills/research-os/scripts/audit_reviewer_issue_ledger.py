#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Audit traceable reviewer comments without claiming scientific issue resolution."""
import argparse,json,sys
from pathlib import Path
FIELDS=('issue_id','source_kind','source_reference','exact_location','root_cause','scientific_impact',
        'required_evidence','response_or_fix','affected_artifacts','verification_state')
ALLOWED={'EXTERNAL_EDITORIAL','INDEPENDENT_HUMAN','INTERNAL_REVIEW','AI_ASSISTED_DRAFT','AUTHOR_RESPONSE'}
STATES={'OPEN','UNRESOLVED','NOT_TESTED','CODE_READY','DOCUMENTED','EVIDENCE_VERIFIED','CLOSED_AFTER_RECHECK'}

def audit(path):
    obj=json.loads(Path(path).read_text(encoding='utf-8')); rows=obj.get('issues',[]); errors=[];seen=set()
    if not rows:return ['No issues in ledger']
    for j,r in enumerate(rows):
        missing=[k for k in FIELDS if not r.get(k)]
        if missing:errors.append(f'{j}: missing {missing}')
        if r.get('issue_id') in seen:errors.append(f'{j}: duplicate id')
        seen.add(r.get('issue_id'))
        if r.get('source_kind') not in ALLOWED:errors.append(f'{j}: unknown source kind')
        if r.get('verification_state') not in STATES:errors.append(f'{j}: unknown verification state')
        if r.get('verification_state') in ('EVIDENCE_VERIFIED','CLOSED_AFTER_RECHECK') and not r.get('verification_evidence'):
            errors.append(f'{j}: asserted closure without evidence')
        if r.get('source_kind') in ('AI_ASSISTED_DRAFT','AUTHOR_RESPONSE') and r.get('external_editorial_decision_verified'):
            errors.append(f'{j}: cannot infer official decision from assistant-authored or response-only source')
    return errors

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('ledger');args=ap.parse_args()
    try:problems=audit(args.ledger)
    except Exception as e:problems=[str(e)]
    print('\n'.join(problems) if problems else 'REVIEW ISSUE LEDGER STRUCTURAL PASS')
    sys.exit(2 if problems else 0)
