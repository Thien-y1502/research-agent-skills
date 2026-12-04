#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Conservative, read-only single-file TeX manuscript preflight.

Checks only obvious citation/label/placeholder and local image-path issues.
Not a TeX compiler, venue validator, DOI checker, or scientific evidence audit.
Usage: python3 audit_manuscript.py main.tex [--bib references.bib]
"""
import argparse
from pathlib import Path
import re

CITE = re.compile(r"\\(?:cite\w*|auto\w*cite|parencite|textcite)\s*(?:\[[^\]]*\]\s*){0,2}\{([^{}]+)\}")
REF = re.compile(r"\\(?:ref|eqref|autoref|cref|Cref|pageref)\s*\{([^{}]+)\}")
LABEL = re.compile(r"\\label\s*\{([^{}]+)\}")
GRAPHIC = re.compile(r"\\includegraphics\s*(?:\[[^\]]*\]\s*)?\{([^{}]+)\}")
BIB_ENTRY = re.compile(r"(?m)^\s*@(?!comment\b|preamble\b|string\b)\w+\s*\{\s*([^,\s{}]+)\s*,", re.I)
PLACEHOLDER = re.compile(r"\b(?:TODO|FIXME|TBD|INSERT\s+HERE)\b|\[\s*(?:TODO|TBD)\s*\]|\?\?\?", re.I)


def uncomment(tex):
    """Strip unescaped LaTeX comments line-by-line; not a full TeX parser."""
    out = []
    for line in tex.splitlines():
        end = len(line)
        for i, ch in enumerate(line):
            if ch == "%":
                prior = i - 1
                slashes = 0
                while prior >= 0 and line[prior] == "\\":
                    slashes += 1
                    prior -= 1
                if slashes % 2 == 0:
                    end = i
                    break
        out.append(line[:end])
    return "\n".join(out)


def duplicates(items):
    observed, out = set(), []
    for item in items:
        if item in observed and item not in out:
            out.append(item)
        observed.add(item)
    return out


def lint(tex_path, bib_path=None):
    problems = []
    notes = []
    text = uncomment(tex_path.read_text(encoding="utf-8"))
    labels = LABEL.findall(text)
    if duplicates(labels):
        problems.append("Duplicate LaTeX labels: " + ", ".join(duplicates(labels)))
    refs = [r for r in REF.findall(text) if r not in labels]
    if refs:
        notes.append("Labels unresolved in this single file (may be in \\input files): " + ", ".join(sorted(set(refs))))
    cites = [name.strip() for group in CITE.findall(text) for name in group.split(",") if name.strip()]
    if bib_path:
        bib = bib_path.read_text(encoding="utf-8")
        keys = BIB_ENTRY.findall(bib)
        if duplicates(keys):
            problems.append("Duplicate BibTeX keys: " + ", ".join(duplicates(keys)))
        absent = sorted(set(cites) - set(keys))
        if absent:
            problems.append("Cited keys absent from supplied BibTeX: " + ", ".join(absent))
    elif cites:
        notes.append("Citations present but no --bib supplied; key resolution NOT_TESTED")
    found = PLACEHOLDER.findall(text)
    if found:
        problems.append("Draft placeholders detected (inspect before submission): " + ", ".join(sorted(set(found), key=str.lower)))
    for image in GRAPHIC.findall(text):
        if "\\" in image or "#" in image:
            notes.append(f"Cannot resolve dynamic image path: {image}")
            continue
        raw = tex_path.parent / image
        candidates = [raw] if raw.suffix else [raw.with_suffix(ext) for ext in (".pdf", ".png", ".jpg", ".jpeg", ".eps", ".svg")]
        if not any(candidate.is_file() for candidate in candidates):
            notes.append(f"Local graphic not found (may use graphicspath): {image}")
    if "\\input" in text or "\\include" in text:
        notes.append("This is a single-file scan; included TeX sources were NOT inspected")
    return problems, notes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tex", type=Path, help="Main .tex source")
    parser.add_argument("--bib", type=Path, help="One .bib file; optional")
    args = parser.parse_args()
    try:
        problems, notes = lint(args.tex, args.bib)
    except (OSError, UnicodeError) as exc:
        print(f"ERROR: {exc}")
        return 2
    for problem in problems:
        print("ERROR:", problem)
    for note in notes:
        print("NOT_TESTED/NOTE:", note)
    print(f"{'FAIL' if problems else 'PASS'}: static single-file check; scientific and venue compliance NOT_TESTED")
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
