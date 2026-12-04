#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("audit_manuscript_text", ROOT / "scripts" / "audit_manuscript_text.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class AuditManuscriptTextTests(unittest.TestCase):
    def test_strict_detects_overclaims_and_internal_language(self):
        with tempfile.TemporaryDirectory() as folder:
            tex = Path(folder) / "main.tex"
            tex.write_text(
                "Our method is the first framework. The approach is deployment-ready.\n"
                "Figure 3 summarizes the latest run from the notebook.\n"
                "The baseline looks good here, fix later.\n",
                encoding="utf-8",
            )
            findings = mod.audit_file(tex)
            rules = {f["rule"] for f in findings}
            self.assertIn("overclaim_first", rules)
            self.assertIn("overclaim_universal", rules)
            self.assertIn("internal_language", rules)
            self.assertIn("hardcoded_crossref", rules)
            self.assertIn("internal_claim_language", rules)
            self.assertEqual(mod.main([str(tex), "--strict"]), 2)

    def test_neutral_academic_prose_passes(self):
        with tempfile.TemporaryDirectory() as folder:
            tex = Path(folder) / "main.tex"
            tex.write_text(
                r"\section{Introduction}" + "\n"
                r"We propose a calibration procedure and evaluate its error under shift. "
                r"It reduces variance across held-out folds. "
                r"\textbf{Main observation.} Figure~\ref{fig:overview} summarizes the pipeline." + "\n"
                r"\appendix" + "\n"
                r"\section{Extended Proofs}" + "\n",
                encoding="utf-8",
            )
            findings = mod.audit_file(tex)
            self.assertEqual(findings, [])
            self.assertEqual(mod.main([str(tex), "--strict"]), 0)

    def test_mixed_crossref_naming_flagged(self):
        with tempfile.TemporaryDirectory() as folder:
            tex = Path(folder) / "main.tex"
            tex.write_text(
                r"Fig.~\ref{fig:a} shows inputs, whereas Figure~\ref{fig:b} shows outputs." + "\n",
                encoding="utf-8",
            )
            rules = {f["rule"] for f in mod.audit_file(tex)}
            self.assertIn("mixed_figure_naming", rules)


if __name__ == "__main__":
    unittest.main()
