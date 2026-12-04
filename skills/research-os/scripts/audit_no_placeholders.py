#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
import re
from pathlib import Path
from common import fail_closed, finish

PATTERNS = [
    r'\bTODO\b', r'\bTBD\b', r'\bPLACEHOLDER\b', r'\bFIXME\b',
    r'\bConclusions Here\b', r'\bINSERT (?:FIGURE|TABLE|CITATION|RESULT)\b',
    r'\bXX\.XX\b', r'\bREPLACE_WITH_[A-Z0-9_]+\b'
]


def validate(path):
    text=Path(path).read_text(encoding='utf-8',errors='replace')
    errors=[]; warnings=[]
    for pat in PATTERNS:
        for m in re.finditer(pat,text,re.I):
            line=text.count('\n',0,m.start())+1
            errors.append(f'Placeholder detected at line {line}: {m.group(0)}')
    return errors,warnings


def main():
    ap=argparse.ArgumentParser(); ap.add_argument('text_file'); args=ap.parse_args()
    return finish(*validate(args.text_file))

if __name__=='__main__': fail_closed(main)
