#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
import json
from pathlib import Path
from common import fail_closed, finish


def normalize_ipython(src):
    kept=[]; skipped=[]
    for lineno,line in enumerate(src.splitlines(),1):
        stripped=line.lstrip()
        if stripped.startswith('!') or stripped.startswith('%'):
            skipped.append(lineno)
            kept.append('pass  # IPython magic/shell line skipped by static compiler')
        else:
            kept.append(line)
    return '\n'.join(kept),skipped


def validate(path):
    errors,warnings=[],[]
    data=json.loads(Path(path).read_text(encoding='utf-8'))
    cells=data.get('cells',[])
    for i,c in enumerate(cells):
        if c.get('cell_type')!='code': continue
        src=''.join(c.get('source',[]))
        normalized,skipped=normalize_ipython(src)
        try:
            compile(normalized,f'{Path(path).name}:cell_{i}','exec')
        except SyntaxError as exc:
            errors.append(f'Code cell {i} syntax error at line {exc.lineno}: {exc.msg}.')
        if skipped:
            warnings.append(f'Code cell {i} contains IPython magic/shell syntax on lines {skipped}; static Python compilation skipped those lines.')
    return errors,warnings


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('notebook'); args=ap.parse_args()
    return finish(*validate(args.notebook))
if __name__=='__main__': fail_closed(main)
