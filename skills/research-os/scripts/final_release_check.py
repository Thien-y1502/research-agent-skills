#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
import json
import subprocess
import sys
from pathlib import Path
from common import fail_closed, finish


def run_json(cmd):
    proc = subprocess.run(cmd, capture_output=True, text=True)
    try:
        payload = json.loads(proc.stdout)
    except Exception:
        payload = {'status': 'ERROR', 'errors': [f'Could not parse validator output: {proc.stdout[:500]} {proc.stderr[:500]}'], 'warnings': []}
    return payload


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('manuscript_dir')
    ap.add_argument('--state')
    ap.add_argument('--claims')
    ap.add_argument('--quantum-ledger')
    ap.add_argument('--literature-ledger')
    ap.add_argument('--novelty-ledger')
    ap.add_argument('--assumptions')
    ap.add_argument('--formula-map')
    ap.add_argument('--manuscript-map')
    ap.add_argument('--provenance')
    ap.add_argument('--reproducibility')
    ap.add_argument('--data-audit')
    ap.add_argument('--citation-ledger')
    ap.add_argument('--result-forensics')
    ap.add_argument('--iteration-log')
    ap.add_argument('--venue-profile')
    ap.add_argument('--flat', action='store_true', help='Enforce flat package layout in audit_flat_package.py')
    ap.add_argument('--compile', action='store_true')
    ap.add_argument('--strict-warnings', action='store_true')
    args = ap.parse_args()

    flat_required = bool(args.flat)
    if args.venue_profile and not flat_required:
        try:
            vp = json.loads(Path(args.venue_profile).read_text(encoding='utf-8'))
            if isinstance(vp, dict) and vp.get('flat_package_required') is True:
                flat_required = True
        except Exception:
            pass

    root = Path(args.manuscript_dir)
    scripts = Path(__file__).resolve().parent
    main_tex = root / 'main.tex'
    flat_cmd = [sys.executable, '-B', str(scripts / 'audit_flat_package.py'), str(root)]
    if flat_required:
        flat_cmd.append('--flat')
    checks = [
        ('package_layout', flat_cmd),
        ('tex_style', [sys.executable, '-B', str(scripts / 'audit_tex_style.py'), str(main_tex)]),
        ('crossrefs', [sys.executable, '-B', str(scripts / 'audit_crossrefs.py'), str(main_tex)]),
        ('manuscript_structure', [sys.executable, '-B', str(scripts / 'audit_manuscript_structure.py'), str(main_tex)]),
        ('placeholders', [sys.executable, '-B', str(scripts / 'audit_no_placeholders.py'), str(main_tex)]),
    ]
    if (root / 'references.bib').exists():
        checks.append(('bib', [sys.executable, '-B', str(scripts / 'audit_bib.py'), str(root / 'references.bib')]))
    mappings = [
        ('research_state', 'validate_research_state.py', args.state),
        ('claim_ledger', 'validate_claim_ledger.py', args.claims),
        ('quantum_ledger', 'validate_quantum_ledger.py', args.quantum_ledger),
        ('literature_ledger', 'validate_literature_ledger.py', args.literature_ledger),
        ('novelty_ledger', 'validate_novelty_ledger.py', args.novelty_ledger),
        ('assumptions', 'validate_assumption_ledger.py', args.assumptions),
        ('formula_map', 'validate_formula_code_map.py', args.formula_map),
        ('manuscript_map', 'validate_manuscript_map.py', args.manuscript_map),
        ('reproducibility', 'validate_reproducibility_manifest.py', args.reproducibility),
        ('data_audit', 'validate_data_audit.py', args.data_audit),
        ('citation_ledger', 'validate_citation_ledger.py', args.citation_ledger),
        ('result_forensics', 'validate_result_forensics.py', args.result_forensics),
        ('iteration_log', 'validate_iteration_log.py', args.iteration_log),
    ]
    for name, script, arg in mappings:
        if arg:
            checks.append((name, [sys.executable, '-B', str(scripts / script), arg]))
    if args.venue_profile:
        checks.append(('venue_profile', [sys.executable, '-B', str(scripts / 'validate_venue_profile.py'), args.venue_profile, '--final']))
    if args.provenance:
        checks.append(('figure_table_provenance', [sys.executable, '-B', str(scripts / 'validate_figure_table_provenance.py'), args.provenance]))
        checks.append(('provenance_vs_tex', [sys.executable, '-B', str(scripts / 'audit_provenance_against_tex.py'), str(main_tex), args.provenance]))
    if args.compile:
        checks.append(('latex_compile', [sys.executable, '-B', str(scripts / 'compile_latex.py'), str(root)]))

    errors, warnings, details = [], [], {}
    for name, cmd in checks:
        payload = run_json(cmd)
        details[name] = payload
        if payload.get('status') != 'PASS':
            errors.append(f'{name}: {payload.get("status")}')
        w = [f'{name}: {x}' for x in payload.get('warnings', [])]
        warnings.extend(w)
        if args.strict_warnings and w:
            errors.append(f'{name}: unresolved warnings under --strict-warnings')
    return finish(errors, warnings, details)


if __name__ == '__main__':
    fail_closed(main)
