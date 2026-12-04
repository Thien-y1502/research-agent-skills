#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
import re
from pathlib import Path
from common import fail_closed, finish, load_json


def validate(tex_path, provenance_path):
    errors, warnings = [], []
    text = Path(tex_path).read_text(encoding='utf-8', errors='replace')
    data = load_json(provenance_path)
    arts = data.get('artifacts', []) if isinstance(data, dict) else []
    mapped_files = {a.get('filename') for a in arts if isinstance(a,dict)}
    mapped_ids = {a.get('id') for a in arts if isinstance(a,dict)}
    graphics = re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^{}]+)\}', text)
    for g in graphics:
        base = Path(g).name
        if Path(base).suffix:
            if base not in mapped_files:
                errors.append(f'Figure file {base} is used in main.tex but missing from provenance ledger.')
        else:
            candidates = [f for f in mapped_files if f and Path(f).stem == base]
            if not candidates:
                errors.append(f'Extensionless figure reference {base} has no provenance mapping.')
    figure_labels = re.findall(r'\\label\{(fig:[^{}]+)\}', text)
    table_labels = re.findall(r'\\label\{(tab:[^{}]+)\}', text)
    label_map = {a.get('latex_label') for a in arts if isinstance(a,dict) and a.get('latex_label')}
    if label_map:
        for label in figure_labels + table_labels:
            if label not in label_map:
                errors.append(f'LaTeX artifact label {label} is missing from provenance ledger.')
    else:
        warnings.append('Provenance ledger has no latex_label fields; file-level mapping only was checked.')
    if not mapped_ids:
        errors.append('No provenance artifacts were found.')
    return errors, warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('main_tex')
    ap.add_argument('provenance_json')
    args = ap.parse_args()
    return finish(*validate(args.main_tex, args.provenance_json))


if __name__ == '__main__':
    fail_closed(main)
