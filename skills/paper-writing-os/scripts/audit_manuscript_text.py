#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Deterministic manuscript text audit.

This script only detects structural/writing red flags. It does NOT judge novelty,
proof correctness, citation semantics, or scientific validity.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

EXTS = {".tex", ".md", ".txt"}

RULES = [
    ("HIGH", "internal_language", re.compile(r"\b(notebook|code cell|uploaded artifact|overleaf package|latest run|smoke test|handoff|local path|checkpoint)\b", re.I),
     "Internal workflow language should not remain in manuscript prose."),
    ("HIGH", "version_language", re.compile(r"\b(current version|final version|latest version|version\s+v?\d+|v\d+(?:\.\d+)*)\b", re.I),
     "Version/process language is usually inappropriate in manuscript prose."),
    ("HIGH", "overclaim_first", re.compile(r"\b(our method is the first|we are the first|the first framework|the first method)\b", re.I),
     "First/novelty claims require explicit literature verification."),
    ("HIGH", "overclaim_universal", re.compile(r"\b(universally generalizes|universal(?:ly)?\s+(?:robust|reliable|optimal|generalization)|guarantees reliable predictions|deployment-ready|real-world ready)\b", re.I),
     "Universal/deployment claims require evidence beyond ordinary experiments."),
    ("HIGH", "quantum_advantage", re.compile(r"\b(demonstrates? quantum advantage|shows? quantum advantage|quantum advantage)\b", re.I),
     "Quantum-advantage language requires strong classical/resource-matched evidence."),
    ("MED", "unsupported_significance_word", re.compile(r"\b(clearly|obviously|it is evident|groundbreaking|revolutionary|seamless|holistic)\b", re.I),
     "Avoid promotional or unsupported certainty language."),
    ("MED", "internal_claim_language", re.compile(r"\b(strong claim|good result|looks good|fix later|tune later|todo check)\b", re.I),
     "Internal evaluation notes should not appear in manuscript prose."),
    ("MED", "hardcoded_crossref", re.compile(r"\b(?:Figure|Table|Equation|Fig\.|Eq\.|Tab\.)\s+\d+\b"),
     "Possible hard-coded cross-reference; prefer LaTeX labels/references."),
]

BEGIN_BIB = re.compile(r"\\begin\{thebibliography\}")
END_BIB = re.compile(r"\\end\{thebibliography\}")


def strip_tex_comments(line: str) -> str:
    out = []
    escaped = False
    for ch in line:
        if ch == "%" and not escaped:
            break
        out.append(ch)
        escaped = (ch == "\\" and not escaped)
        if ch != "\\":
            escaped = False
    return "".join(out)


def files_from_path(path: Path):
    if path.is_file():
        return [path]
    return sorted(p for p in path.rglob("*") if p.is_file() and p.suffix.lower() in EXTS)


def audit_file(path: Path):
    findings = []
    in_bib = False
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except Exception as exc:
        return [{"severity": "HIGH", "rule": "read_error", "file": str(path), "line": 0,
                 "message": f"Could not read file: {exc}", "excerpt": ""}]

    seen_fig = seen_figure = seen_eq = seen_equation = seen_tab = seen_table = False

    for lineno, raw in enumerate(text.splitlines(), 1):
        line = strip_tex_comments(raw) if path.suffix.lower() == ".tex" else raw
        if BEGIN_BIB.search(line):
            in_bib = True
        if in_bib:
            if END_BIB.search(line):
                in_bib = False
            continue
        if "\\bibitem" in line or line.lstrip().startswith("# References"):
            continue

        seen_fig |= "Fig." in line
        seen_figure |= bool(re.search(r"\bFigure\b", line))
        seen_eq |= "Eq." in line
        seen_equation |= bool(re.search(r"\bEquation\b", line))
        seen_tab |= "Tab." in line
        seen_table |= bool(re.search(r"\bTable\b", line))

        for severity, rule, pattern, message in RULES:
            for m in pattern.finditer(line):
                excerpt = line.strip()
                if len(excerpt) > 220:
                    excerpt = excerpt[:217] + "..."
                findings.append({
                    "severity": severity,
                    "rule": rule,
                    "file": str(path),
                    "line": lineno,
                    "message": message,
                    "excerpt": excerpt,
                    "match": m.group(0),
                })

    if seen_fig and seen_figure:
        findings.append({"severity": "MED", "rule": "mixed_figure_naming", "file": str(path), "line": 0,
                         "message": "Both 'Fig.' and 'Figure' appear; keep one venue-consistent naming system.", "excerpt": ""})
    if seen_eq and seen_equation:
        findings.append({"severity": "MED", "rule": "mixed_equation_naming", "file": str(path), "line": 0,
                         "message": "Both 'Eq.' and 'Equation' appear; keep one venue-consistent naming system.", "excerpt": ""})
    if seen_tab and seen_table:
        findings.append({"severity": "MED", "rule": "mixed_table_naming", "file": str(path), "line": 0,
                         "message": "Both 'Tab.' and 'Table' appear; keep one venue-consistent naming system.", "excerpt": ""})
    return findings


def main(argv=None):
    ap = argparse.ArgumentParser(description="Audit manuscript text for deterministic style/red-flag patterns.")
    ap.add_argument("path", help="A .tex/.md/.txt file or directory")
    ap.add_argument("--json", action="store_true", help="Emit JSON")
    ap.add_argument("--strict", action="store_true", help="Exit 2 when HIGH-severity findings exist")
    args = ap.parse_args(argv)

    root = Path(args.path)
    if not root.exists():
        print(f"ERROR: path not found: {root}", file=sys.stderr)
        return 2

    findings = []
    files = files_from_path(root)
    for f in files:
        findings.extend(audit_file(f))

    counts = {sev: sum(1 for x in findings if x["severity"] == sev) for sev in ("HIGH", "MED", "LOW")}
    if args.json:
        print(json.dumps({"files_scanned": len(files), "counts": counts, "findings": findings}, ensure_ascii=False, indent=2))
    else:
        print(f"Scanned {len(files)} file(s). HIGH={counts['HIGH']} MED={counts['MED']} LOW={counts['LOW']}")
        for x in findings:
            loc = f"{x['file']}:{x['line']}" if x['line'] else x['file']
            print(f"[{x['severity']}] {x['rule']} @ {loc}\n  {x['message']}")
            if x.get("excerpt"):
                print(f"  > {x['excerpt']}")

    if args.strict and counts["HIGH"]:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
