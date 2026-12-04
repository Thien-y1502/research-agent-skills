# SPDX-License-Identifier: MIT
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('validate_top_conf_gate', ROOT / 'scripts' / 'validate_top_conf_gate.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def template():
    return json.loads((ROOT / 'assets' / 'top_conf_gate_record.template.json').read_text(encoding='utf-8'))


class TestTopConfGate(unittest.TestCase):
    def test_template_structurally_valid_but_not_submission_ready(self):
        record = template()
        errors, warnings = mod.validate(record)
        self.assertEqual(errors, [])
        self.assertTrue(any('not be presented as submission-ready' in w for w in warnings))

    def test_submission_gate_fails_closed_without_evidence(self):
        record = template()
        record['gates']['G8_venue_submission'] = 'PASS'
        errors, _ = mod.validate(record)
        self.assertTrue(any('G6_evidence_inspected' in e for e in errors))
        self.assertTrue(any('official HTTPS policy' in e for e in errors))

    def test_blocking_concern_prevents_submission_gate(self):
        record = template()
        for k in mod.GATE_KEYS:
            record['gates'][k] = 'PASS'
        record['venue'].update({
            'official_policy_url': 'https://icml.cc/Conferences/2026/ReviewerInstructions',
            'policy_verified_on': '2026-11-17',
        })
        record['judgments']['scientifically_credible'] = 'SUPPORTED'
        record['judgments']['venue_competitive'] = 'SUPPORTED'
        record['blocking_issues'] = ['Unresolved theorem gap']
        errors, _ = mod.validate(record)
        self.assertTrue(any('blocking_issues' in e for e in errors))

    def test_simulated_reviews_cannot_be_acceptance_probability(self):
        record = template()
        record['review_sources'] = [{'source_kind': 'INTERNAL_OR_AI_SIMULATION', 'id': 'sim-1'}]
        record['acceptance_probability'] = 0.97
        errors, _ = mod.validate(record)
        self.assertTrue(any('acceptance' in e.lower() for e in errors))

    def test_valid_scoped_submission_record(self):
        record = template()
        record['venue'].update({
            'name': 'ICML',
            'year': '2026',
            'track': 'Main',
            'contribution_type': 'General',
            'official_policy_url': 'https://icml.cc/Conferences/2026/ReviewerInstructions',
            'policy_verified_on': '2026-11-17',
        })
        for k in mod.GATE_KEYS:
            record['gates'][k] = 'PASS'
        record['judgments']['scientifically_credible'] = 'SUPPORTED'
        record['judgments']['venue_competitive'] = 'SUPPORTED'
        errors, _ = mod.validate(record)
        self.assertEqual(errors, [], errors)


if __name__ == '__main__':
    unittest.main()
