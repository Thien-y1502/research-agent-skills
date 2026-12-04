#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
import re
import zipfile
from pathlib import Path, PurePosixPath
from common import fail_closed, finish

FIG_EXTS = ['.pdf', '.png', '.jpg', '.jpeg', '.eps', '.svg']


def _normalize_rel(raw_ref):
    ref = raw_ref.strip().replace('\\', '/')
    while ref.startswith('./'):
        ref = ref[2:]
    return ref


def _check_main_tex(text, available_files, errors, warnings, flat=False):
    if flat:
        if re.search(r'\\(?:input|include)\s*\{', text):
            errors.append('main.tex uses \\input or \\include; flat mode requires one main.tex.')
        other_tex = sorted(x for x in available_files if x.endswith('.tex') and x != 'main.tex')
        if other_tex:
            errors.append('Additional .tex source files are prohibited in flat mode: ' + ', '.join(other_tex))
    else:
        for inc in re.findall(r'\\(?:input|include)\s*\{([^{}]+)\}', text):
            norm = _normalize_rel(inc)
            candidates = [norm] if norm.endswith('.tex') else [norm + '.tex', norm]
            if not any(c in available_files for c in candidates):
                errors.append(f'Missing included TeX file referenced by main.tex: {inc}.')

    graphics = re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^{}]+)\}', text)
    for g in graphics:
        norm = _normalize_rel(g)
        if flat and ('/' in g or '\\' in g):
            errors.append(f'Figure path must be flat when --flat is enabled, not nested: {g}.')
            continue
        gp = PurePosixPath(norm)
        if gp.suffix:
            if norm not in available_files:
                errors.append(f'Missing figure file referenced by main.tex: {g}.')
        else:
            if not any(norm + ext in available_files for ext in FIG_EXTS):
                errors.append(f'Missing figure file for extensionless reference: {g}.')

    bibs = re.findall(r'\\bibliography\{([^{}]+)\}', text)
    for group in bibs:
        for item in [x.strip() for x in group.split(',') if x.strip()]:
            norm = _normalize_rel(item)
            if flat and ('/' in item or '\\' in item):
                errors.append(f'Bibliography path must be flat when --flat is enabled: {item}.')
                continue
            cand = norm if norm.endswith('.bib') else norm + '.bib'
            if cand not in available_files:
                errors.append(f'Missing bibliography file: {cand}.')


def validate(path, flat=False):
    errors, warnings = [], []
    p = Path(path)
    files = []
    text = None
    if p.is_dir():
        if flat:
            subdirs = [x for x in p.iterdir() if x.is_dir()]
            if subdirs:
                errors.append('Manuscript package contains subfolders under --flat: ' + ', '.join(x.name for x in subdirs[:20]))
            nested = [x for x in p.rglob('*') if x.is_file() and x.parent != p]
            if nested:
                errors.append('Manuscript package contains nested files under --flat: ' + ', '.join(str(x.relative_to(p)) for x in nested[:20]))
            files = [x.name for x in p.iterdir() if x.is_file()]
        else:
            files = [x.relative_to(p).as_posix() for x in p.rglob('*') if x.is_file()]
        if 'main.tex' in files:
            text = (p / 'main.tex').read_text(encoding='utf-8', errors='replace')
    elif zipfile.is_zipfile(p):
        with zipfile.ZipFile(p, 'r') as zf:
            all_members = zf.namelist()
            members = [n for n in all_members if not n.endswith('/')]
            if flat:
                directory_entries = [n for n in all_members if n.endswith('/')]
                if directory_entries:
                    errors.append('Manuscript ZIP contains subfolder entries under --flat: ' + ', '.join(directory_entries[:20]))
                nested = [n for n in members if len(PurePosixPath(n).parts) != 1]
                if nested:
                    errors.append('Manuscript ZIP is not flat under --flat: ' + ', '.join(nested[:20]))
                files = [PurePosixPath(n).name for n in members if len(PurePosixPath(n).parts) == 1]
            else:
                files = [_normalize_rel(n) for n in members]
            if 'main.tex' in files:
                text = zf.read('main.tex').decode('utf-8', errors='replace')
    else:
        return [f'Not a directory or valid ZIP: {p}'], warnings
    if 'main.tex' not in files:
        errors.append('main.tex is required at package root.')
        return errors, warnings
    _check_main_tex(text or '', set(files), errors, warnings, flat=flat)
    return errors, warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('package_or_dir')
    ap.add_argument('--flat', action='store_true', help='Enforce single-directory flat package layout')
    args = ap.parse_args()
    errors, warnings = validate(args.package_or_dir, flat=args.flat)
    return finish(errors, warnings)


if __name__ == '__main__':
    fail_closed(main)
