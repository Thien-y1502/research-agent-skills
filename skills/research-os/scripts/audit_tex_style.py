#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
import re
from pathlib import Path
from common import fail_closed, finish


def strip_comments(text):
    out = []
    for line in text.splitlines():
        buf, esc = [], False
        for ch in line:
            if ch == '%' and not esc:
                break
            buf.append(ch)
            esc = (ch == '\\' and not esc)
            if ch != '\\':
                esc = False
        out.append(''.join(buf))
    return '\n'.join(out)


def strip_math(text):
    out = text
    for env in ['equation', 'align', 'gather', 'multline', 'eqnarray', 'displaymath']:
        out = re.sub(rf'\\begin\{{{env}\*?\}}.*?\\end\{{{env}\*?\}}', ' ', out, flags=re.S)
    out = re.sub(r'\\\[(.*?)\\\]', ' ', out, flags=re.S)
    out = re.sub(r'\\\((.*?)\\\)', ' ', out, flags=re.S)
    out = re.sub(r'(?<!\\)\$(?:\\.|[^$])*?(?<!\\)\$', ' ', out, flags=re.S)
    return out


def line_of(text, pos):
    return text.count('\n', 0, pos) + 1


def add_matches(target, text, pattern, label, flags=re.I | re.M):
    for m in re.finditer(pattern, text, flags):
        snippet = re.sub(r'\s+', ' ', text[max(0, m.start() - 40):m.end() + 55]).strip()
        target.append(f'{label} at line {line_of(text, m.start())}: {snippet}')


def validate(path):
    errors, warnings = [], []
    raw = Path(path).read_text(encoding='utf-8', errors='replace')
    text = strip_comments(raw)
    # Remove label/ref/citation payloads so style checks target prose rather than keys.
    prose = re.sub(r'\\(?:cite\w*|ref|eqref|label)\s*\{[^{}]*\}', ' ', text)
    prose = re.sub(r'\\(?:url|href)\s*\{[^{}]*\}(?:\{[^{}]*\})?', ' ', prose)
    prose = strip_math(prose)

    internal_patterns = [
        r'\bcurrent version\b', r'\blatest run\b', r'\bnotebook\b', r'\bcheckpoint\b',
        r'\bresult package\b', r'\bRun All\b', r'\bcode cell\b', r'\bOverleaf package\b',
        r'\buploaded artifact\b', r'\binternal audit\b', r'\bhandoff\b', r'\bPASS/FAIL\b',
        r'\bworkflow stage\b', r'\breran the notebook\b', r'\bnotebook-generated\b',
        r'\bin this report\b', r'\bwork completed\b', r'\bprogress update\b', r'\bexperiment version\b'
    ]
    for pat in internal_patterns:
        add_matches(errors, prose, pat, 'Internal/report-production language is prohibited')

    # Warn on mixed cross-reference conventions within the same document.
    if re.search(r'\bFigs?\.(?=\s|~|$)', prose) and re.search(r'\bFigures?\b', prose):
        warnings.append('Mixed Figure/Fig. cross-reference naming detected; keep one convention consistent.')
    if re.search(r'\bEqs?\.(?=\s|~|$)', prose) and re.search(r'\bEquations?\b', prose):
        warnings.append('Mixed Equation/Eq. cross-reference naming detected; keep one convention consistent.')
    if re.search(r'\bTabs?\.(?=\s|~|$)', prose) and re.search(r'\bTables?\b', prose):
        warnings.append('Mixed Table/Tab. cross-reference naming detected; keep one convention consistent.')

    promotional = ['groundbreaking', 'remarkable', 'highly effective', 'revolutionary', 'unprecedented', 'powerful']
    for word in promotional:
        add_matches(warnings, prose, rf'\b{re.escape(word)}\b', 'Potentially promotional wording; verify evidence or rewrite')
    for word in ['clearly', 'obviously', 'evidently']:
        add_matches(warnings, prose, rf'\b{word}\b', 'Assertion-strength word detected; replace with evidence-specific wording')

    plain = re.sub(r'\\[A-Za-z@]+\*?(?:\[[^\]]*\])?', ' ', prose)
    plain = re.sub(r'[{}$]', ' ', plain)
    compact = re.sub(r'\s+', ' ', plain)
    sentences = re.split(r'(?<=[.!?])\s+', compact)
    for s in sentences:
        words = re.findall(r"\b[A-Za-z0-9_'-]+\b", s)
        if len(words) > 45:
            warnings.append(f'Long sentence ({len(words)} words): {s[:200]}...')
        if s.count(';') >= 3:
            warnings.append(f'Sentence has {s.count(";")} semicolons; inspect for overloaded logic: {s[:200]}...')

    # Repetitive sentence-opening heuristic.
    openings = []
    for s in sentences:
        toks = re.findall(r"\b[A-Za-z][A-Za-z'-]*\b", s)
        if len(toks) >= 3:
            openings.append(' '.join(t.lower() for t in toks[:3]))
    for i in range(len(openings) - 2):
        if openings[i] == openings[i + 1] == openings[i + 2]:
            warnings.append(f'Repetitive sentence opening detected three times: "{openings[i]}".')
            break
    return errors, warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('main_tex')
    args = ap.parse_args()
    return finish(*validate(args.main_tex))


if __name__ == '__main__':
    fail_closed(main)
