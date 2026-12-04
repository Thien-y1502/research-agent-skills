#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Cross-skill checks; fixtures are not scientific results."""
import copy
import importlib.util
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location('audit_contract', ROOT / 'scripts/audit_contract.py')
sys.path.insert(0, str(ROOT / 'scripts'))
mod = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mod)
H = json.loads((ROOT / 'assets/research-handoff-template.json').read_text(encoding='utf-8'))
M = json.loads((ROOT / 'assets/figure-manifest-template.json').read_text(encoding='utf-8'))


class ContractTests(unittest.TestCase):
    def test_empty_schema_passes_only_structural_checks(self):
        self.assertEqual(mod.audit(copy.deepcopy(H), copy.deepcopy(M))[0], [])

    def test_frozen_new_experiment_blocked(self):
        h = copy.deepcopy(H)
        m = copy.deepcopy(M)
        h['experiment']['frozen'] = True
        m['project']['experiment_frozen'] = True
        self.assertTrue(any('NEW_EXPERIMENT' in x for x in mod.audit(h, m, 'NEW_EXPERIMENT')[0]))

    def test_frozen_mismatch_blocked(self):
        h = copy.deepcopy(H)
        h['experiment']['frozen'] = True
        self.assertTrue(any('Freeze mismatch' in x for x in mod.audit(h, copy.deepcopy(M))[0]))

    def test_unverified_evidence_cannot_become_verified_figure(self):
        h = copy.deepcopy(H)
        m = copy.deepcopy(M)
        h['evidence'] = [{'id': 'E1', 'verification_status': 'UNVERIFIED'}]
        h['claims'] = [{'id': 'C1', 'status': 'UNVERIFIED', 'evidence_ids': ['E1']}]
        m['figures'] = [{
            'id': 'F1',
            'claim_id': 'C1',
            'status': 'VERIFIED',
            'source_files': ['actual.csv'],
            'checks': {'evidence': 'NOT_TESTED'},
            'panels': [{'id': 'a', 'status': 'VERIFIED', 'source_files': ['actual.csv'], 'evidence_id': 'E1'}],
        }]
        self.assertTrue(mod.audit(h, m)[0])


if __name__ == '__main__':
    unittest.main()
