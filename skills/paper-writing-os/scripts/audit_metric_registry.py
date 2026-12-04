#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Static registry audit for precision, denominators, statistics and information access."""
import argparse,json,sys
from pathlib import Path
FIELDS=['metric_id','formula','population','conditioning','numerator','denominator',
        'unit','orientation','independent_unit','aggregation','undefined_policy','data_source']

def audit(path):
    spec=json.loads(Path(path).read_text(encoding='utf-8'))
    rows=spec.get('metrics');issues=[]
    if not isinstance(rows,list) or not rows:
        return ['Registry has no metric entries']
    seen=set()
    for i,row in enumerate(rows):
        missing=[k for k in FIELDS if not isinstance(row.get(k),str) or not row[k].strip()]
        if missing:issues.append(f'metric {i} missing: {missing}')
        mid=row.get('metric_id')
        if mid in seen:issues.append(f'duplicate metric: {mid}')
        seen.add(mid)
        if row.get('undefined_policy') not in ('UNDEFINED','NOT_APPLICABLE','CONVENTION_WITH_JUSTIFICATION'):
            issues.append(f'{mid} has undefined_policy invalid/missing')
        if row.get('orientation') not in ('minimize','maximize','diagnostic','neither'):
            issues.append(f'{mid} orientation missing/invalid')
        if row.get('numerator')=='none' and row.get('denominator')!='none':
            issues.append(f'{mid} numerator/denominator mismatch')
    return issues

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('registry');args=ap.parse_args()
    try:problems=audit(args.registry)
    except Exception as e:problems=[str(e)]
    print('\n'.join(problems) if problems else 'METRIC REGISTRY STRUCTURAL PASS')
    sys.exit(2 if problems else 0)
