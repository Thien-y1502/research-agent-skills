#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Offline positive/negative checks for the shared handoff validator."""
import copy
import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("handoff_lint", ROOT / "scripts/validate_handoff.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
TEMPLATE = json.loads((ROOT / "assets/research-handoff-template.json").read_text(encoding="utf-8"))


class HandoffTests(unittest.TestCase):
    def test_blank_template_is_structurally_valid(self):
        self.assertEqual(mod.lint(TEMPLATE), [])

    def test_legacy_alias_schema_accepted(self):
        data = copy.deepcopy(TEMPLATE)
        data["schema_version"] = "nckh-handoff/v1"
        self.assertEqual(mod.lint(data), [])

    def test_invalid_schema_rejected(self):
        data = copy.deepcopy(TEMPLATE)
        data["schema_version"] = "invalid-handoff/v1"
        self.assertTrue(any("schema_version" in err for err in mod.lint(data)))

    def test_verified_claim_with_provenance_is_valid(self):
        data = copy.deepcopy(TEMPLATE)
        data["evidence"] = [{"id": "e1", "kind": "table", "locator": "results.csv:row2",
                             "inspected_scope": "row2 metric", "verification_status": "VERIFIED"}]
        data["claims"] = [{"id": "c1", "status": "VERIFIED", "text": "Observed descriptive result",
                            "evidence_ids": ["e1"], "supported_wording": "Observed descriptive result"}]
        self.assertEqual(mod.lint(data), [])

    def test_unverified_claim_cannot_be_promoted(self):
        data = copy.deepcopy(TEMPLATE)
        data["evidence"] = [{"id": "e1", "verification_status": "UNVERIFIED"}]
        data["claims"] = [{"id": "c1", "status": "VERIFIED", "evidence_ids": ["e1"],
                            "supported_wording": "Unsupported"}]
        self.assertTrue(any("non-VERIFIED" in err for err in mod.lint(data)))

    def test_missing_figure_claim_rejected(self):
        data = copy.deepcopy(TEMPLATE)
        data["figures"] = [{"id": "fig1", "claim_id": "missing", "status": "UNVERIFIED"}]
        self.assertTrue(any("unknown claim_id" in err for err in mod.lint(data)))


if __name__ == "__main__":
    unittest.main()
