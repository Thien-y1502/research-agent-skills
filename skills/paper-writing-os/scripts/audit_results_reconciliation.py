#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Compare declared displayed table/figure values against specified raw CSV aggregations."""
import argparse,csv,json,math,statistics,sys
from pathlib import Path

def audit(spec_path):
    spec_path=Path(spec_path).resolve();spec=json.loads(spec_path.read_text(encoding='utf-8'));errors=[]
    for ix,rec in enumerate(spec.get('comparisons',[])):
        src=(spec_path.parent/rec['csv']).resolve()
        with src.open(newline='',encoding='utf-8-sig') as f:rows=list(csv.DictReader(f))
        subset=[r for r in rows if all(str(r.get(k))==str(v) for k,v in rec.get('filters',{}).items())]
        if not subset:errors.append(f'{ix}: empty matched subset');continue
        try:values=[float(r[rec['column']]) for r in subset]
        except Exception as e:errors.append(f'{ix}: missing/non-numeric column {e}');continue
        if not all(math.isfinite(x) for x in values):errors.append(f'{ix}: nonfinite inputs');continue
        operation=rec.get('aggregation')
        if operation=='mean':computed=statistics.mean(values)
        elif operation=='sum':computed=sum(values)
        elif operation=='count':computed=len(values)
        elif operation=='median':computed=statistics.median(values)
        elif operation=='identity' and len(values)==1:computed=values[0]
        else:errors.append(f'{ix}: unsupported aggregation or duplicate identity rows');continue
        stated=float(rec['reported_value']);tol=float(rec.get('absolute_tolerance',1e-8))
        if not math.isclose(stated,computed,rel_tol=0,abs_tol=tol):
            errors.append(f'{ix}: reported={stated}, source={computed}, tolerance={tol}')
        if 'expected_rows' in rec and len(subset)!=int(rec['expected_rows']):
            errors.append(f'{ix}: expected_rows={rec["expected_rows"]} actual={len(subset)}')
    if not spec.get('comparisons'):errors.append('No comparisons declared')
    return errors

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('manifest');a=ap.parse_args()
    try:problems=audit(a.manifest)
    except Exception as e:problems=[f'Audit aborted, not PASS: {type(e).__name__}: {e}']
    print('\n'.join(problems) if problems else 'NUMERIC RECONCILIATION PASS (declared comparisons only)')
    sys.exit(2 if problems else 0)
