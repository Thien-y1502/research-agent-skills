# SPDX-License-Identifier: MIT
"""Structural contract tests; fixture values are invented solely for testing validation.
No fixture is a scientific result.
"""
import importlib.util
import unittest
from pathlib import Path

P = Path(__file__).resolve().parents[1] / 'scripts' / 'validate_figure_manifest.py'
spec = importlib.util.spec_from_file_location('figure_manifest', P)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def empty(schema_version='figure-manifest/v1'):
    return {'schema_version': schema_version, 'project': {'experiment_frozen': False}, 'figures': []}


class FigureManifestTests(unittest.TestCase):
    def test_blank_valid(self):
        errors, notes = mod.validate(empty())
        self.assertEqual(errors, [])
        self.assertEqual(notes, [])

    def test_legacy_alias_schema_accepted(self):
        errors, notes = mod.validate(empty('nckh-figure-manifest/v1'))
        self.assertEqual(errors, [])
        self.assertEqual(notes, [])

    def test_invalid_schema_rejected(self):
        errors, _ = mod.validate(empty('unknown-manifest/v1'))
        self.assertTrue(any('schema_version' in e for e in errors))

    def test_duplicate_figure_id_fails(self):
        obj = empty()
        obj['figures'] = [{'id': 'F1'}, {'id': 'F1'}]
        errors, _ = mod.validate(obj)
        self.assertTrue(any('Duplicate figure id' in e for e in errors))

    def test_verified_figure_needs_source(self):
        obj = empty()
        obj['figures'] = [{'id': 'F1', 'status': 'VERIFIED', 'panels': []}]
        errors, _ = mod.validate(obj)
        self.assertTrue(any('requires source_files' in e for e in errors))

    def test_duplicate_panel_id_fails(self):
        obj = empty()
        obj['figures'] = [{'id': 'F1', 'panels': [{'id': 'a'}, {'id': 'a'}]}]
        errors, _ = mod.validate(obj)
        self.assertTrue(any('duplicate panel id' in e for e in errors))

    def test_handoff_reference_check(self):
        obj = empty()
        obj['figures'] = [{'id': 'F1', 'claim_id': 'C9', 'panels': [{'id': 'a', 'evidence_id': 'E9'}]}]
        handoff = {'claims': [{'id': 'C1'}], 'evidence': [{'id': 'E1'}]}
        errors, _ = mod.validate(obj, handoff=handoff)
        self.assertTrue(any('claim_id' in e for e in errors))
        self.assertTrue(any('evidence_id' in e for e in errors))

    def test_uncertainty_semantics_warn(self):
        obj = empty()
        obj['figures'] = [{
            'id': 'F1',
            'panels': [{
                'id': 'a',
                'quantitative': True,
                'metric': 'score',
                'unit_of_analysis': 'run',
                'n_units': 1,
                'uncertainty': {'type': 'CI'},
            }],
        }]
        errors, notes = mod.validate(obj)
        self.assertEqual(errors, [])
        self.assertTrue(any('CI' in n for n in notes))


if __name__ == '__main__':
    unittest.main()
