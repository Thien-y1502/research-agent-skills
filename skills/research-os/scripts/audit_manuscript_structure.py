#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
import re
from pathlib import Path
from common import fail_closed, finish


def strip_comments(text):
    out = []
    for line in text.splitlines():
        out.append(re.sub(r'(?<!\\)%.*$', '', line))
    return '\n'.join(out)


def validate(path):
    errors, warnings = [], []
    text = strip_comments(Path(path).read_text(encoding='utf-8', errors='replace'))
    low = text.lower()
    if '\\begin{abstract}' not in low:
        warnings.append('No abstract environment detected; verify venue format.')
    if not re.search(r'\\section\*?\s*\{\s*introduction\s*\}', text, re.I):
        warnings.append('No explicit Introduction section detected.')
    if not re.search(r'\\section\*?\s*\{[^}]*result', text, re.I):
        warnings.append('No Results-like section detected; verify this is appropriate for the article type.')
    if not re.search(r'\\section\*?\s*\{[^}]*conclusion', text, re.I):
        warnings.append('No Conclusion-like section detected.')
    # Contribution list should not be excessive when recognizable.
    contrib_blocks = re.findall(r'contribution[s]?(.*?)(?:\\section|\\subsection|\n\n)', text, re.I | re.S)
    if contrib_blocks:
        items = sum(len(re.findall(r'\\item\b', b)) for b in contrib_blocks)
        if items > 4:
            warnings.append(f'Contribution block appears to contain {items} items; concise manuscript conventions typically prefer at most 3-4 evidence-backed contributions.')
    # Detect obvious internal/report language missed by style audit.
    for pat in [r'\bin this report\b', r'\bwork completed\b', r'\bprogress\b', r'\bversion v\d+\b']:
        if re.search(pat, low, re.I):
            errors.append(f'Report/internal phrasing detected: {pat}')
    # Detect unlabeled displayed equation environments.
    for env in ['equation', 'align', 'gather']:
        for m in re.finditer(rf'\\begin\{{{env}\*?\}}(.*?)\\end\{{{env}\*?\}}', text, re.S):
            if '\\label{' not in m.group(1):
                warnings.append(f'Unlabeled {env} environment near character {m.start()}; label if referenced or central.')
    return errors, warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('main_tex')
    args = ap.parse_args()
    return finish(*validate(args.main_tex))


if __name__ == '__main__':
    fail_closed(main)
