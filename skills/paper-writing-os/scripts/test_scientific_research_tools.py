#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Synthetic fixture tests. Generated observations are NOT research results."""
import csv
import hashlib
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parent


def run(args, success=True):
    proc = subprocess.run(
        [sys.executable, str(ROOT / args[0]), *map(str, args[1:])],
        capture_output=True,
        text=True,
    )
    if (proc.returncode == 0) != success:
        raise AssertionError(
            f"unexpected outcome: {args}\nstdout={proc.stdout}\nstderr={proc.stderr}"
        )
    return proc


class ScientificResearchToolsTests(unittest.TestCase):
    def test_end_to_end_pipeline_and_negative_cases(self):
        with tempfile.TemporaryDirectory(prefix="scientific-viz-qa-") as tmp:
            td = pathlib.Path(tmp)
            dat = td / "synthetic_qa_ONLY.csv"
            with dat.open("w", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                w.writerow(["x", "y", "lower", "upper", "series"])
                for s, offset in [("A", 0.0), ("B", 0.8)]:
                    for x in range(1, 7):
                        y = 2.0 + offset + x * 0.3
                        w.writerow([x, y, y - 0.16, y + 0.16, s])
            fingerprint = hashlib.sha256(dat.read_bytes()).hexdigest()
            spec = {
                "figure_id": "synthetic_qa_only",
                "research_question": "Does plotting preserve synthetic fixture values?",
                "scientific_message": "Pipeline integrity smoke test, not a scientific experiment.",
                "source_csv": dat.name,
                "source_sha256": fingerprint,
                "data_level": "plot_ready",
                "aggregation_description": "No aggregation; synthetic test generator only.",
                "caption_en": (
                    "Synthetic QA-only values for graphics tool testing; all bands are explicitly "
                    "supplied fixture columns, not estimated scientific confidence intervals."
                ),
                "venue_profile": "ieee_double",
                "panels": [
                    {
                        "type": "line",
                        "x": "x",
                        "y": "y",
                        "series": "series",
                        "lower": "lower",
                        "upper": "upper",
                        "x_label": "Fixture level (arbitrary units)",
                        "y_label": "Synthetic response (arbitrary units)",
                        "scientific_role": "Check faithful line plotting",
                    },
                    {
                        "type": "scatter",
                        "x": "x",
                        "y": "y",
                        "series": "series",
                        "x_label": "Fixture level (arbitrary units)",
                        "y_label": "Synthetic response (arbitrary units)",
                        "scientific_role": "Check scatter identities",
                    },
                ],
            }
            sp = td / "figure_spec.json"
            sp.write_text(json.dumps(spec, indent=2), encoding="utf-8")
            out = td / "rendered"
            run(["publication_figure.py", sp, "--out", out])
            run(["audit_figure_release.py", out])
            run(["audit_figure_release.py", out, "--require-visual"], success=False)
            self.assertTrue(
                all((out / f"synthetic_qa_only.{ext}").is_file() for ext in ("pdf", "svg", "png"))
            )
            self.assertEqual((out / "plot_data.csv").read_bytes(), dat.read_bytes())

            source = dat.read_bytes()
            dat.write_bytes(source.replace(b"2.3", b"9.3", 1))
            run(["audit_figure_release.py", out], success=False)
            dat.write_bytes(source)

            registry = {
                "metrics": [
                    {
                        "metric_id": "m",
                        "formula": "sum observed values / number of records",
                        "population": "synthetic QA inputs",
                        "conditioning": "none",
                        "numerator": "sum(y)",
                        "denominator": "n rows",
                        "unit": "arbitrary",
                        "orientation": "diagnostic",
                        "independent_unit": "single synthetic point",
                        "aggregation": "mean across rows",
                        "undefined_policy": "UNDEFINED",
                        "data_source": "synthetic_qa_ONLY.csv:y",
                    }
                ]
            }
            mr = td / "metric.json"
            mr.write_text(json.dumps(registry), encoding="utf-8")
            run(["audit_metric_registry.py", mr])

            ledger = {
                "issues": [
                    {
                        "issue_id": "E1",
                        "source_kind": "AUTHOR_RESPONSE",
                        "source_reference": "synthetic smoke test only",
                        "exact_location": "QA record",
                        "root_cause": "example",
                        "scientific_impact": "none, test only",
                        "required_evidence": "example data",
                        "response_or_fix": "not a real revision",
                        "affected_artifacts": ["synthetic_qa_ONLY.csv"],
                        "verification_state": "NOT_TESTED",
                    }
                ]
            }
            lp = td / "reviews.json"
            lp.write_text(json.dumps(ledger), encoding="utf-8")
            run(["audit_reviewer_issue_ledger.py", lp])

            evidence = {
                "project_id": "synthetic QA only",
                "artifact_root": ".",
                "reproducibility_level": "R1_INSPECTABLE",
                "artifacts": [{"path": dat.name, "role": "test input", "sha256": fingerprint}],
            }
            ev = td / "evidence.json"
            ev.write_text(json.dumps(evidence), encoding="utf-8")
            run(["audit_research_evidence.py", ev])
            run(
                ["audit_research_evidence.py", ev, "--require-level", "R3_END_TO_END_RERUN"],
                success=False,
            )

            rec = {
                "comparisons": [
                    {
                        "csv": dat.name,
                        "column": "x",
                        "filters": {"series": "A"},
                        "aggregation": "mean",
                        "reported_value": 3.5,
                        "expected_rows": 6,
                        "absolute_tolerance": 1e-10,
                    }
                ]
            }
            rp = td / "reconcile.json"
            rp.write_text(json.dumps(rec), encoding="utf-8")
            run(["audit_results_reconciliation.py", rp])
            rec["comparisons"][0]["reported_value"] = 999
            rp.write_text(json.dumps(rec), encoding="utf-8")
            run(["audit_results_reconciliation.py", rp], success=False)

            spec["source_sha256"] = "0" * 64
            sp.write_text(json.dumps(spec), encoding="utf-8")
            run(["publication_figure.py", sp, "--out", out], success=False)


def main():
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(ScientificResearchToolsTests)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)
    print(
        "PASS: synthetic figure generation, SVG/PDF/PNG, source equality, manifest checks and six fail-closed negative cases"
    )


if __name__ == "__main__":
    main()
