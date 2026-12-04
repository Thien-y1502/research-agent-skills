#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
import re
from collections import Counter
from pathlib import Path
from common import fail_closed, finish

ENV_PREFIX = {'figure':'fig:', 'table':'tab:', 'equation':'eq:', 'align':'eq:', 'gather':'eq:'}


def validate(path):
    errors, warnings = [], []
    text = Path(path).read_text(encoding='utf-8', errors='replace')
    labels = re.findall(r'\\label\{([^{}]+)\}', text)
    counts = Counter(labels)
    for label, n in counts.items():
        if n > 1:
            errors.append(f'Duplicate label {label!r} appears {n} times.')
    refs = re.findall(r'\\(?:ref|eqref|autoref)\{([^{}]+)\}', text)
    label_set, ref_set = set(labels), set(refs)
    for ref in sorted(ref_set - label_set):
        errors.append(f'Undefined reference: {ref}.')

    # Find labels inside important environments.
    env_labels = {}
    for env, prefix in ENV_PREFIX.items():
        pattern = re.compile(rf'\\begin\{{{env}\*?\}}(.*?)\\end\{{{env}\*?\}}', re.S)
        for m in pattern.finditer(text):
            found = re.findall(r'\\label\{([^{}]+)\}', m.group(1))
            if env in {'figure','table'} and not found:
                errors.append(f'Unlabeled {env} environment near character {m.start()}.')
            for label in found:
                env_labels[label] = (env, m.start())
                if not label.startswith(prefix):
                    errors.append(f'Label {label!r} in {env} should start with {prefix!r}.')

    for label, (env, obj_pos) in env_labels.items():
        # Every labeled scientific object should be referenced.
        if label not in ref_set:
            errors.append(f'Orphan labeled {env}: {label} is never referenced.')
        if env in {'figure','table'}:
            positions = [m.start() for m in re.finditer(rf'\\(?:ref|autoref)\{{{re.escape(label)}\}}', text)]
            if positions and min(positions) > obj_pos:
                errors.append(f'{env.title()} {label} is not introduced in prose before the float.')

    # Labeled equations outside parsed environments still need use.
    for label in labels:
        if label.startswith('eq:') and label not in ref_set:
            errors.append(f'Orphan labeled equation: {label} is never referenced.')

    # Prefix sanity for common labels.
    valid_prefixes = ('fig:','tab:','eq:','sec:','alg:','thm:','lem:','prop:','cor:')
    for label in labels:
        if ':' in label and not label.startswith(valid_prefixes):
            warnings.append(f'Nonstandard label prefix: {label}.')
    return errors, warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('main_tex')
    args = ap.parse_args()
    errors, warnings = validate(args.main_tex)
    return finish(errors, warnings)

if __name__ == '__main__':
    fail_closed(main)
