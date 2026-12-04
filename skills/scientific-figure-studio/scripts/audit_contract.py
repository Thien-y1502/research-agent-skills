#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Read-only, cross-skill structural/freeze audit. No scientific truth validation."""
import argparse
import json
from pathlib import Path
from validate_handoff import lint
from validate_figure_manifest import validate


def audit(handoff, manifest, change_kind=None):
    errors, notes = lint(handoff), []
    e, n = validate(manifest, handoff)
    errors += e
    notes += n
    frozen = handoff.get('experiment', {}).get('frozen') is True
    if manifest.get('project', {}).get('experiment_frozen') is not None and frozen != manifest['project']['experiment_frozen']:
        errors.append('Freeze mismatch: experiment.frozen differs from figure manifest experiment_frozen')
    changes = handoff.get('experiment', {}).get('authorized_changes', [])
    if frozen and change_kind == 'NEW_EXPERIMENT':
        errors.append('FROZEN: NEW_EXPERIMENT requires new explicit authorization; this audit grants none')
    if frozen and change_kind == 'READ_ONLY_RECALCULATION' and 'READ_ONLY_RECALCULATION' not in changes:
        errors.append('FROZEN: READ_ONLY_RECALCULATION not listed in authorized_changes')
    claims = {c.get('id'):c for c in handoff.get('claims',[]) if isinstance(c, dict)}
    evidence = {e.get('id'):e for e in handoff.get('evidence',[]) if isinstance(e, dict)}
    refs = {f.get('id'):f for f in handoff.get('figures',[]) if isinstance(f,dict)}
    for fig in manifest.get('figures', []):
        if not isinstance(fig,dict): continue
        name = fig.get('id')
        if refs and name not in refs:
            notes.append(f'{name}: not present in handoff figures[] (optional until cross-skill publication)')
        if fig.get('status') == 'VERIFIED':
            checks = fig.get('checks',{})
            if checks.get('evidence') != 'PASS':
                errors.append(f'{name}: VERIFIED needs checks.evidence=PASS with documented inspected source')
            if any(p.get('status') not in ('VERIFIED',) for p in fig.get('panels',[]) if isinstance(p,dict)):
                errors.append(f'{name}: VERIFIED figure contains an unverified panel')
        for p in fig.get('panels',[]):
            if not isinstance(p,dict): continue
            eid=p.get('evidence_id')
            if p.get('status')=='VERIFIED' and eid and evidence.get(eid,{}).get('verification_status')!='VERIFIED':
                errors.append(f'{name}.{p.get("id")}: VERIFIED panel linked to unverified evidence {eid}')
            cid=fig.get('claim_id')
            if fig.get('status') == 'VERIFIED' and cid and claims.get(cid,{}).get('status') != 'VERIFIED':
                errors.append(f'{name}: VERIFIED figure linked to non-VERIFIED claim {cid}')
    return errors,notes


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--handoff',required=True,type=Path)
    ap.add_argument('--manifest',required=True,type=Path)
    ap.add_argument('--change-kind',choices=['DISPLAY_ONLY','READ_ONLY_RECALCULATION','NEW_EXPERIMENT'])
    a=ap.parse_args()
    try:
        h=json.loads(a.handoff.read_text(encoding='utf-8'))
        m=json.loads(a.manifest.read_text(encoding='utf-8'))
        errs, notes=audit(h,m,a.change_kind)
    except (OSError,ValueError,AttributeError,TypeError) as ex:
        print('FAIL: could not structurally audit input:',ex)
        return 2
    for e in errs: print('ERROR:',e)
    for n in notes: print('NOTE/NOT_TESTED:',n)
    print(('FAIL' if errs else 'PASS')+': cross-skill structural checks only; scientific and visual truth NOT_TESTED')
    return int(bool(errs))

if __name__=='__main__':
    raise SystemExit(main())
