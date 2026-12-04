#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
import hashlib
import json
import zipfile
from pathlib import Path, PurePosixPath
from common import fail_closed, finish
from validate_experiment_contract import validate as validate_experiment_contract

REQUIRED_FILES = {
    'README_RESULTS.md','manifest.json','config.json','experiment_contract.json','environment.json','hardware.json'
}
REQUIRED_DIRS = {'raw_results','processed_results','statistics','logs','integrity','figures','figure_data'}
RECOMMENDED_DIRS = {'cost','failures','split_manifest'}


def canonical_hash(obj):
    text=json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=True)
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def _normalize_names(names):
    files=[n for n in names if n and not n.endswith('/')]
    if not files: return []
    first=[PurePosixPath(n).parts[0] for n in files if PurePosixPath(n).parts]
    common=first[0] if first and all(x==first[0] for x in first) else None
    if common and all(len(PurePosixPath(n).parts)>1 for n in files):
        return ['/'.join(PurePosixPath(n).parts[1:]) for n in files]
    return files


def _read_zip_json(zf, originals, target):
    for name in originals:
        if name.endswith('/'+target) or name==target:
            return json.loads(zf.read(name).decode('utf-8'))
    raise KeyError(target)


def _read_dir_json(root,target):
    return json.loads((root/target).read_text(encoding='utf-8'))


def validate(path, quantum=False):
    errors,warnings=[],[]
    p=Path(path)
    names=[]; manifest=config=contract=environment=hardware=None
    try:
        if p.is_dir():
            names=[str(x.relative_to(p)).replace('\\','/') for x in p.rglob('*') if x.is_file()]
            manifest=_read_dir_json(p,'manifest.json')
            config=_read_dir_json(p,'config.json')
            contract=_read_dir_json(p,'experiment_contract.json')
            environment=_read_dir_json(p,'environment.json')
            hardware=_read_dir_json(p,'hardware.json')
        else:
            if not zipfile.is_zipfile(p): return [f'Not a directory or valid ZIP: {p}'], warnings
            with zipfile.ZipFile(p,'r') as zf:
                original=[n for n in zf.namelist() if not n.endswith('/')]
                names=_normalize_names(original)
                manifest=_read_zip_json(zf,original,'manifest.json')
                config=_read_zip_json(zf,original,'config.json')
                contract=_read_zip_json(zf,original,'experiment_contract.json')
                environment=_read_zip_json(zf,original,'environment.json')
                hardware=_read_zip_json(zf,original,'hardware.json')
    except Exception as exc:
        errors.append(f'Could not parse required JSON: {exc}')

    name_set=set(names)
    for req in REQUIRED_FILES:
        if req not in name_set: errors.append(f'Missing required file: {req}.')
    for d in REQUIRED_DIRS:
        if not any(n.startswith(d+'/') for n in names): errors.append(f'Missing or empty required directory: {d}/.')
    for d in RECOMMENDED_DIRS:
        if not any(n.startswith(d+'/') for n in names): warnings.append(f'Recommended evidence directory is absent/empty: {d}/.')
    if quantum and not any(n=='quantum_resources/quantum_ledger.json' or n.endswith('/quantum_resources/quantum_ledger.json') for n in names):
        errors.append('Quantum package missing quantum_resources/quantum_ledger.json.')

    if not isinstance(config,dict): errors.append('config.json must be a JSON object.')
    if not isinstance(contract,dict): errors.append('experiment_contract.json must be a JSON object.')
    else:
        ce,cw=validate_experiment_contract(contract)
        errors.extend('experiment_contract: '+x for x in ce)
        warnings.extend('experiment_contract: '+x for x in cw)
    if not isinstance(environment,dict): errors.append('environment.json must be a JSON object.')
    if not isinstance(hardware,dict): errors.append('hardware.json must be a JSON object.')

    if not isinstance(manifest,dict):
        errors.append('manifest.json must be a JSON object.')
    else:
        required_manifest=['experiment_id','config_hash','contract_hash','scientific_hash','dataset_hash','split_hash','completed_runs','failed_runs']
        for key in required_manifest:
            if key not in manifest or manifest.get(key) in (None,''):
                errors.append(f'manifest.json missing {key}.')
        if isinstance(contract,dict) and manifest.get('experiment_id') and contract.get('experiment_id') and manifest['experiment_id']!=contract['experiment_id']:
            errors.append('manifest experiment_id does not match experiment_contract experiment_id.')
        if isinstance(config,dict) and manifest.get('config_hash') and canonical_hash(config)!=manifest.get('config_hash'):
            errors.append('manifest config_hash does not match canonical config.json hash.')
        if isinstance(contract,dict) and manifest.get('contract_hash') and canonical_hash(contract)!=manifest.get('contract_hash'):
            errors.append('manifest contract_hash does not match canonical experiment_contract.json hash.')
        if all(manifest.get(k) for k in ['config_hash','contract_hash','dataset_hash','split_hash','scientific_hash']):
            expected=canonical_hash({
                'base_config_hash':manifest['config_hash'],
                'contract_hash':manifest['contract_hash'],
                'dataset_hash':manifest['dataset_hash'],
                'split_hash':manifest['split_hash'],
            })
            if expected!=manifest['scientific_hash']:
                errors.append('manifest scientific_hash is inconsistent with config/contract/dataset/split identity.')
        cr=manifest.get('completed_runs')
        if not isinstance(cr,(list,dict)) or len(cr)==0:
            errors.append('manifest completed_runs must contain verified completed run identities.')
        fr=manifest.get('failed_runs')
        if not isinstance(fr,(list,dict)):
            errors.append('manifest failed_runs must be a list or object, including an empty one when no failures occurred.')
        elif len(fr)>0:
            warnings.append(f'manifest records {len(fr)} failed runs; determine whether required repetitions are missing or scientifically informative.')

    error_like=[n for n in names if any(x in n.lower() for x in ['traceback','exception','failed_run'])]
    if error_like:
        warnings.append(f'Failure/error artifacts are present ({len(error_like)}); inspect completeness and relevance before interpreting results.')
    return errors,warnings


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('package'); ap.add_argument('--quantum',action='store_true'); args=ap.parse_args()
    return finish(*validate(args.package,args.quantum))
if __name__=='__main__': fail_closed(main)
