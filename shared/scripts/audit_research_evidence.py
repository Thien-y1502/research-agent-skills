#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Fail-closed auditor for an evidence artifact manifest (SHA-256 + observed execution)."""
import argparse, hashlib, json, sys
from pathlib import Path

def sha256(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
    return h.hexdigest()

def audit(manifest_path, require_level=None):
    manifest_path=Path(manifest_path).resolve();m=json.loads(manifest_path.read_text(encoding='utf-8'))
    errs=[]
    root=(manifest_path.parent/m.get('artifact_root','.')).resolve()
    files=m.get('artifacts')
    if not isinstance(files,list) or not files:errs.append('Missing nonempty artifacts list');files=[]
    seen=set()
    for k,entry in enumerate(files):
        path_val=entry.get('path','')
        if not path_val:errs.append(f'artifact {k} has no path');continue
        path=(root/path_val).resolve()
        if not path.is_relative_to(root):errs.append(f'artifact {k}: unsafe parent traversal');continue
        if path in seen:errs.append(f'duplicate path: {path_val}')
        seen.add(path)
        if not path.is_file():errs.append(f'missing file: {path_val}');continue
        if not entry.get('role'):errs.append(f'missing role: {path_val}')
        h=entry.get('sha256')
        if not isinstance(h,str) or len(h)!=64 or h!=sha256(path):
            errs.append(f'missing/bad SHA-256: {path_val}')
        if path.stat().st_size==0:errs.append(f'empty artifact: {path_val}')
    level=m.get('reproducibility_level')
    levels=['R0_UNINSPECTABLE','R1_INSPECTABLE','R2_RESULTS_REGENERATED','R3_END_TO_END_RERUN','R4_INDEPENDENT_REPLICATION']
    if level not in levels:errs.append('Invalid reproducibility_level')
    else:
        if require_level and (require_level not in levels or levels.index(level)<levels.index(require_level)):
            errs.append(f'Level {level} is lower than required {require_level}')
        if level in levels[2:]:
            for field in ['execution_command','execution_environment','execution_log','verified_by','verification_timestamp']:
                if not m.get(field):errs.append(f'{level} requires {field}')
            log=m.get('execution_log')
            if log and not (root/log).is_file():errs.append('Execution log not present')
        if level in levels[3:]:
            if m.get('execution_scope')!='end_to_end':errs.append('R3/R4 requires observed end_to_end execution')
        if level==levels[4] and not m.get('independent_replication_reference'):
            errs.append('R4 requires independent_replication_reference')
    return errs

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('manifest');ap.add_argument('--require-level');args=ap.parse_args()
    try:errors=audit(args.manifest,args.require_level)
    except Exception as e:errors=[f'Unverifiable manifest: {type(e).__name__}: {e}']
    print('\n'.join(errors) if errors else 'EVIDENCE MANIFEST STRUCTURAL PASS — scientific validity requires separate review')
    sys.exit(2 if errors else 0)
