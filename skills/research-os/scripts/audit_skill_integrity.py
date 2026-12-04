#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import argparse
import re
from pathlib import Path
from common import fail_closed, finish

REQUIRED_DIRS = ['agents', 'references', 'scripts', 'assets']
REQUIRED_CORE_REFS = [
    'research_state_machine.md', 'literature_search_protocol.md', 'closest_work_novelty_forensics.md',
    'evidence_claim_provenance.md', 'formalization_algorithm_consistency.md',
    'data_leakage_baseline_fairness.md', 'statistics_power_uncertainty.md',
    'colab_resume_execution.md', 'result_forensics_iteration.md', 'journal_manuscript_style.md',
    'visualization_tables_tikz.md', 'venue_citation_policy.md', 'ml_dl_task_protocols.md',
    'quantum_resource_claims.md', 'qec_ftqc_ai_for_quantum.md', 'peer_review_adversarial.md',
    'worked_research_patterns.md', 'shared_contract.md', 'frozen_evidence_policy.md',
    'handoff_adapter.md', 'quantum_precision.md', 'research_routing.md',
    'top_conference_decision_quality.md'
]
REQUIRED_ASSETS = [
    'research_state.template.json', 'literature_ledger.template.json', 'novelty_ledger.template.json',
    'assumption_ledger.template.json', 'formula_code_map.template.json', 'data_audit.template.json',
    'experiment_contract.template.json', 'colab_resume_template.ipynb', 'result_forensics.template.json',
    'iteration_log.template.json', 'claim_ledger.template.json', 'citation_ledger.template.json',
    'figure_table_provenance.template.json', 'manuscript_map.template.json', 'venue_profile.template.json',
    'reproducibility_manifest.template.json', 'quantum_ledger.template.json', 'peer_review_claim_map.template.json',
    'top_conf_gate_record.template.json'
]
REQUIRED_SCRIPTS = [
    'self_test.py', 'validate_research_state.py', 'validate_literature_ledger.py', 'validate_novelty_ledger.py',
    'validate_assumption_ledger.py', 'validate_formula_code_map.py', 'validate_data_audit.py',
    'validate_experiment_contract.py', 'audit_notebook_code.py', 'validate_colab_notebook.py', 'validate_result_package.py',
    'validate_result_forensics.py', 'validate_iteration_log.py', 'validate_claim_ledger.py',
    'validate_citation_ledger.py', 'validate_quantum_ledger.py', 'validate_venue_profile.py',
    'audit_tex_style.py', 'audit_crossrefs.py', 'audit_flat_package.py', 'final_release_check.py',
    'validate_top_conf_gate.py', 'audit_contract.py', 'validate_handoff.py', 'validate_figure_manifest.py'
]


def validate(root):
    root = Path(root)
    errors, warnings = [], []
    if not (root / 'SKILL.md').exists():
        errors.append('SKILL.md missing.')
        return errors, warnings
    for d in REQUIRED_DIRS:
        if not (root / d).is_dir():
            errors.append(f'Required directory missing: {d}.')
    if not (root / 'agents' / 'openai.yaml').is_file():
        errors.append('agents/openai.yaml missing.')
    for name in REQUIRED_CORE_REFS:
        if not (root / 'references' / name).exists():
            errors.append(f'Required reference missing: references/{name}.')
    for rp in (root / 'references').glob('*.md') if (root / 'references').exists() else []:
        text = rp.read_text(encoding='utf-8', errors='replace')
        if len(text.splitlines()) > 100 and not re.search(r'^##\s+Contents\s*$', text, re.M):
            warnings.append(f'Long reference has no Contents index: references/{rp.name}.')
    for name in REQUIRED_ASSETS:
        if not (root / 'assets' / name).exists():
            errors.append(f'Required asset missing: assets/{name}.')
    for name in REQUIRED_SCRIPTS:
        if not (root / 'scripts' / name).exists():
            errors.append(f'Required script missing: scripts/{name}.')
    skill = (root / 'SKILL.md').read_text(encoding='utf-8', errors='replace')
    fm = re.match(r'^---\s*\n(.*?)\n---\s*\n', skill, re.S)
    if not fm:
        errors.append('SKILL.md frontmatter missing or malformed.')
    else:
        front = fm.group(1)
        if not re.search(r'^name:\s*research-os\s*$', front, re.M):
            errors.append('SKILL.md name must be research-os.')
        if not re.search(r'^description:\s*\S', front, re.M):
            errors.append('SKILL.md description missing.')
    line_count = len(skill.splitlines())
    if line_count > 500:
        errors.append(f'SKILL.md has {line_count} lines; maximum allowed is 500 lines.')
    py_files = list((root / 'scripts').glob('*.py')) if (root / 'scripts').exists() else []
    for p in py_files:
        if p.stat().st_size == 0:
            errors.append(f'Empty script: {p.name}.')
    if not (root / 'scripts' / 'self_test.py').exists():
        errors.append('scripts/self_test.py missing.')
    return errors, warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('skill_root')
    args = ap.parse_args()
    return finish(*validate(args.skill_root))


if __name__ == '__main__':
    fail_closed(main)
