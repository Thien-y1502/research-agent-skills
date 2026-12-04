#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
from common import fail_closed, finish, load_json, nonempty, require_keys

META={'VERIFIED','PARTIAL','UNVERIFIED','RETRACTED_OR_CORRECTED'}
SEM={'VERIFIED','PARTIALLY_SUPPORTS','MISMATCH','SECONDARY_ONLY','OUTDATED','UNVERIFIED'}
SUP={'VERIFIED','PARTIALLY_SUPPORTS','MISMATCH','UNVERIFIED'}
TYPES={'journal','conference','preprint','review','book','standard','dataset','other'}


def validate(data):
    errors,warnings=[],[]
    errors += require_keys(data,['project_id','policy','references'])
    refs=data.get('references') if isinstance(data,dict) else None
    if not isinstance(refs,list) or not refs:
        errors.append('references must be a non-empty list.'); return errors,warnings
    ids=set(); journals=confs=0
    for i,r in enumerate(refs):
        if not isinstance(r,dict): errors.append(f'references[{i}] must be an object.'); continue
        req=['id','citekey','title','authors','year','venue','publication_type','primary_source','metadata_status','semantic_status','quartile_claim','quartile_verification','claim_links']
        errors += require_keys(r,req,f'references[{i}]')
        rid=r.get('id')
        if rid in ids: errors.append(f'Duplicate reference id: {rid}.')
        ids.add(rid)
        typ=str(r.get('publication_type','')).lower()
        if typ not in TYPES: errors.append(f'{rid}: invalid publication_type {typ!r}.')
        journals += typ=='journal'; confs += typ=='conference'
        if r.get('metadata_status') not in META: errors.append(f'{rid}: invalid metadata_status.')
        if r.get('semantic_status') not in SEM: errors.append(f'{rid}: invalid semantic_status.')
        if r.get('metadata_status')!='VERIFIED': warnings.append(f'{rid}: bibliographic metadata not fully verified.')
        if r.get('semantic_status') in {'MISMATCH','UNVERIFIED'}: errors.append(f'{rid}: semantic support is {r.get("semantic_status")}.')
        q=r.get('quartile_claim')
        if q and not nonempty(r.get('quartile_verification')):
            errors.append(f'{rid}: quartile_claim requires dated live-verification provenance.')
        links=r.get('claim_links')
        if not isinstance(links,list) or not links:
            warnings.append(f'{rid}: no manuscript claim linkage recorded.')
        else:
            for j,l in enumerate(links):
                if not isinstance(l,dict): errors.append(f'{rid}.claim_links[{j}] must be an object.'); continue
                errors += require_keys(l,['claim_id','manuscript_location','supported_scope','support_status','notes'],f'{rid}.claim_links[{j}]')
                if l.get('support_status') not in SUP: errors.append(f'{rid}.claim_links[{j}]: invalid support_status.')
                if l.get('support_status') in {'MISMATCH','UNVERIFIED'}: errors.append(f'{rid}.claim_links[{j}]: cited source does not verify the linked claim.')
    return errors,warnings


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('citation_ledger_json'); args=ap.parse_args()
    return finish(*validate(load_json(args.citation_ledger_json)))
if __name__=='__main__': fail_closed(main)
