#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
import json
import shutil
import subprocess
import tempfile
from pathlib import Path
from common import fail_closed, finish


def run(cmd,cwd):
    return subprocess.run(cmd,cwd=cwd,capture_output=True,text=True)


def validate(root):
    root=Path(root)
    errors=[]; warnings=[]; details={}
    if not (root/'main.tex').exists():
        return ['main.tex missing.'],warnings,details
    engine=shutil.which('pdflatex') or shutil.which('xelatex') or shutil.which('lualatex')
    if not engine:
        return ['No LaTeX engine is available; compilation is UNRESOLVED, not PASS.'],warnings,details
    with tempfile.TemporaryDirectory() as td:
        work=Path(td)
        for p in root.iterdir():
            if p.is_file(): shutil.copy2(p,work/p.name)
        cmd=[engine,'-interaction=nonstopmode','-halt-on-error','main.tex']
        p1=run(cmd,work); details['first_pass_rc']=p1.returncode
        if p1.returncode!=0:
            errors.append('LaTeX first pass failed: '+(p1.stdout+p1.stderr)[-1500:])
            return errors,warnings,details
        # BibTeX if bibliography appears to require it.
        if (work/'references.bib').exists() and shutil.which('bibtex'):
            b=run(['bibtex','main'],work); details['bibtex_rc']=b.returncode
            if b.returncode!=0:
                errors.append('BibTeX failed: '+(b.stdout+b.stderr)[-1200:])
        for i in range(2):
            p=run(cmd,work); details[f'pass_{i+2}_rc']=p.returncode
            if p.returncode!=0:
                errors.append('LaTeX subsequent pass failed: '+(p.stdout+p.stderr)[-1500:])
                break
        log=(work/'main.log').read_text(encoding='utf-8',errors='replace') if (work/'main.log').exists() else ''
        for marker in ['Undefined control sequence','There were undefined references','Citation `']:
            if marker in log:
                errors.append(f'LaTeX log contains: {marker}')
        overfull=sum(1 for line in log.splitlines() if 'Overfull \\hbox' in line)
        if overfull: warnings.append(f'LaTeX log contains {overfull} overfull hbox warning(s); visually inspect.')
        if not (work/'main.pdf').exists(): errors.append('main.pdf was not produced.')
    return errors,warnings,details


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('manuscript_dir'); args=ap.parse_args()
    e,w,d=validate(args.manuscript_dir); return finish(e,w,d)

if __name__=='__main__': fail_closed(main)
