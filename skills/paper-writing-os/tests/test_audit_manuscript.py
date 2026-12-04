#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import importlib.util
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("audit_tex", ROOT / "scripts/audit_manuscript.py")
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class StaticAuditTests(unittest.TestCase):
    def test_valid_tex_and_bib(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            tex = root / "main.tex"
            bib = root / "refs.bib"
            tex.write_text(r"\section{Results}\label{sec:r} As shown in \ref{sec:r} and \citep{valid}.", encoding="utf-8")
            bib.write_text("@article{valid,\n title={Valid},\n year={2024}\n}", encoding="utf-8")
            self.assertEqual(mod.lint(tex, bib), ([], []))

    def test_unknown_citation_and_placeholder(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            tex = root / "main.tex"
            bib = root / "refs.bib"
            tex.write_text(r"Result TODO \cite{missing}.", encoding="utf-8")
            bib.write_text("@article{valid, title={Valid}}", encoding="utf-8")
            errors, _ = mod.lint(tex, bib)
            self.assertTrue(any("absent" in x for x in errors))
            self.assertTrue(any("placeholders" in x for x in errors))

    def test_comment_filter(self):
        text = "x \\% a % TODO comment\ny"
        self.assertEqual(mod.uncomment(text), "x \\% a \ny")

    def test_duplicate_label(self):
        with tempfile.TemporaryDirectory() as folder:
            tex = Path(folder) / "main.tex"
            tex.write_text(r"\label{one} \label{one}", encoding="utf-8")
            errors, _ = mod.lint(tex)
            self.assertTrue(any("Duplicate" in x for x in errors))


if __name__ == "__main__":
    unittest.main()
