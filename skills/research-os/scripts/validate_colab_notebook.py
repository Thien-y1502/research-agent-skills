#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
import json
import re
from pathlib import Path
from common import fail_closed, finish


def validate(path, template_mode=False):
    errors,warnings=[],[]
    data=json.loads(Path(path).read_text(encoding='utf-8'))
    if data.get('nbformat')!=4: errors.append('Notebook must use nbformat 4.')
    cells=data.get('cells')
    if not isinstance(cells,list) or not cells:
        errors.append('Notebook has no cells.'); return errors,warnings
    code='\n'.join(''.join(c.get('source',[])) for c in cells if c.get('cell_type')=='code')
    checks={
        'Google Drive mount':[r'from\s+google\.colab\s+import\s+drive',r'drive\.mount\s*\('],
        'persistent ResearchRuns root':[r'ResearchRuns'],
        'base configuration hash':[r'BASE_CONFIG_HASH',r'sha256'],
        'dataset identity':[r'dataset_hash',r'bind_data_identity'],
        'split identity':[r'split_hash',r'bind_data_identity'],
        'scientific identity':[r'scientific_hash'],
        'persistent state':[r'state\.json|STATE_PATH'],
        'resume logic':[r'RESUME',r'load_state'],
        'invalidated state handling':[r'INVALIDATED'],
        'seed-level skip':[r'def\s+completed\s*\(',r'if\s+completed\s*\('],
        'atomic state write':[r'os\.replace',r'atomic_json_write'],
        'mid-training checkpoint save':[r'def\s+save_torch_checkpoint',r'optimizer_state',r'rng_state'],
        'checkpoint compatibility load':[r'def\s+load_torch_checkpoint',r'scientific_hash'],
        'result ZIP generation':[r'make_archive',r'RESULT_PACKAGE'],
        'incomplete-package refusal':[r'require_nonempty',r'Required evidence is absent'],
        'environment metadata':[r'pip_freeze',r'environment\.json'],
        'hardware metadata':[r'nvidia-smi|nvidia_smi',r'hardware\.json'],
        'figure source data':[r'figure_data'],
        'smoke test':[r'def\s+smoke_test'],
        'durable Drive ZIP copy':[r'drive_copy'],
        'browser download hook':[r'files\.download'],
    }
    for name,patterns in checks.items():
        if not all(re.search(p,code,re.I) for p in patterns): errors.append(f'Missing required notebook capability: {name}.')
    if not template_mode:
        placeholder_patterns=[r'NotImplementedError',r'\bTODO\b',r'PROJECT_ID',r'EXP_ID',r'REPLACE_WITH_',r'DATASET_VERSION',r'SPLIT_POLICY',r'PROPOSED_METHOD',r'BASELINE_1',r'\bMETRIC\b']
        for pat in placeholder_patterns:
            if re.search(pat,code,re.I): errors.append(f'Delivery notebook contains unresolved template placeholder: {pat}.')
    # Executed outputs embedded in the delivery notebook can be misleading; warn rather than fail because an author may return an executed notebook.
    if any(c.get('cell_type')=='code' and c.get('outputs') for c in cells):
        warnings.append('Notebook contains embedded outputs. Distinguish a returned executed notebook from a clean delivery notebook.')
    return errors,warnings


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('notebook'); ap.add_argument('--template',action='store_true'); args=ap.parse_args()
    return finish(*validate(args.notebook,args.template))
if __name__=='__main__': fail_closed(main)
