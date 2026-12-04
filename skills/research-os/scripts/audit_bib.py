#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
import re
from collections import Counter
from pathlib import Path
from common import fail_closed, finish

HEADER = re.compile(r'@([A-Za-z]+)\s*\{\s*([^,\s]+)\s*,', re.M)
FIELD = lambda name: re.compile(rf'\b{name}\s*=\s*[{{\"]([^}}\"]+)', re.I | re.S)


def _field(block, name):
    m = FIELD(name).search(block)
    return re.sub(r'\s+', ' ', m.group(1)).strip() if m else None


def validate(path):
    errors, warnings = [], []
    text = Path(path).read_text(encoding='utf-8', errors='replace')
    matches = list(HEADER.finditer(text))
    if not matches:
        return ['No BibTeX entries found.'], warnings
    keys = [m.group(2) for m in matches]
    for key, n in Counter(keys).items():
        if n > 1:
            errors.append(f'Duplicate BibTeX key: {key}.')
    doi_map = {}
    for i, m in enumerate(matches):
        typ = m.group(1).lower()
        key = m.group(2)
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        block = text[m.start():end]
        title = _field(block, 'title')
        author = _field(block, 'author')
        year = _field(block, 'year')
        doi = _field(block, 'doi')
        journal = _field(block, 'journal')
        booktitle = _field(block, 'booktitle')
        if not title or not author or not year:
            errors.append(f'{key}: title, author, and year are required.')
        if typ == 'article' and not journal:
            errors.append(f'{key}: article entry missing journal.')
        if typ in {'inproceedings', 'conference'} and not booktitle:
            errors.append(f'{key}: conference entry missing booktitle.')
        if doi:
            d = doi.strip()
            if re.search(r'doi\.org/\s*https?://doi\.org/', d, re.I):
                errors.append(f'{key}: malformed duplicated DOI prefix: {d}.')
            if d.lower().startswith('http://doi.org/') or d.lower().startswith('https://doi.org/'):
                warnings.append(f'{key}: DOI field contains a URL; prefer a bare DOI identifier.')
                d = re.sub(r'^https?://doi\.org/', '', d, flags=re.I)
            if not re.match(r'^10\.\d{4,9}/\S+$', d):
                warnings.append(f'{key}: DOI syntax looks unusual: {doi}.')
            norm = d.lower().rstrip('. ')
            if norm in doi_map:
                errors.append(f'Duplicate DOI in {key} and {doi_map[norm]}: {d}.')
            doi_map[norm] = key
        elif typ == 'article':
            warnings.append(f'{key}: journal article has no DOI field; verify metadata manually.')
        if typ in {'misc', 'unpublished'} and re.search(r'arxiv|eprint', block, re.I):
            warnings.append(f'{key}: preprint-like entry detected; check whether a published archival version exists.')
    warnings.append('This validator checks structure/duplicates only. Semantic citation support and current venue quality must still be verified against live sources.')
    return errors, warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('bib_file')
    args = ap.parse_args()
    errors, warnings = validate(args.bib_file)
    return finish(errors, warnings)


if __name__ == '__main__':
    fail_closed(main)
