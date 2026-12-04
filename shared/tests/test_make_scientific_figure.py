#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Runtime smoke tests use synthetic fixture CSVs ONLY for software validation.
They are NOT research results or evidence for a manuscript.
"""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

P = Path(__file__).resolve().parents[1] / 'scripts' / 'make_scientific_figure.py'
spec = importlib.util.spec_from_file_location('figure_factory', P)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def csvfile(tmp_path, name, content):
    path = tmp_path / name
    path.write_text(content, encoding='utf-8')
    return str(path)


class MakeScientificFigureTests(unittest.TestCase):
    def test_point_interval_exports_all_formats(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            inp = csvfile(tmp_path, 'sample.csv', 'method,score,low,high\nA,0.41,0.36,0.47\nB,0.44,0.40,0.48\n')
            folder = tmp_path / 'out'
            rc = mod.main([
                'interval', '--csv', inp, '--label-col', 'method', '--value-col', 'score',
                '--low-col', 'low', '--high-col', 'high', '--outdir', str(folder),
            ])
            self.assertEqual(rc, 0)
            self.assertTrue(all((folder / f'figure.{ext}').stat().st_size > 100 for ext in ('png', 'pdf', 'svg')))
            data = json.loads((folder / 'figure-build.json').read_text(encoding='utf-8'))
            self.assertTrue(data['plot_procedure']['error_bar_semantics'].startswith('Supplied'))
            self.assertEqual(data['input_row_count'], 2)
            self.assertTrue(data['no_statistical_validation'])

    def test_incorrect_interval_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            inp = csvfile(tmp_path, 'bad.csv', 'method,score,low,high\nA,0.41,0.50,0.60\n')
            rc = mod.main([
                'interval', '--csv', inp, '--value-col', 'score', '--low-col', 'low',
                '--high-col', 'high', '--outdir', str(tmp_path / 'out'),
            ])
            self.assertEqual(rc, 1)
            self.assertFalse((tmp_path / 'out' / 'figure.png').exists())

    def test_paired_requires_complete_pairs(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            inp = csvfile(tmp_path, 'bad.csv', 'pair_id,method,score\nx,A,0.4\nx,B,0.5\ny,A,0.45\n')
            rc = mod.main([
                'paired', '--csv', inp, '--value-col', 'score',
                '--methods', 'A', 'B', '--outdir', str(tmp_path / 'out'),
            ])
            self.assertEqual(rc, 1)
            self.assertFalse((tmp_path / 'out' / 'figure.png').exists())

    def test_paired_differences_export_and_direction(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            inp = csvfile(tmp_path, 'pairs.csv', 'pair_id,method,score\nx,A,0.40\nx,B,0.45\ny,A,0.43\ny,B,0.47\n')
            rc = mod.main([
                'paired', '--csv', inp, '--value-col', 'score',
                '--methods', 'A', 'B', '--outdir', str(tmp_path / 'out'),
            ])
            self.assertEqual(rc, 0)
            doc = json.loads((tmp_path / 'out' / 'figure-build.json').read_text(encoding='utf-8'))
            self.assertEqual(doc['plot_procedure']['difference'], 'B - A')
            self.assertEqual(doc['plot_procedure']['pair_count'], 2)

    def test_matrix_missing_cell_explicit(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            inp = csvfile(tmp_path, 'matrix.csv', 'row,column,value\na,x,0.4\na,y,0.5\nb,x,0.9\n')
            rc = mod.main(['matrix', '--csv', inp, '--outdir', str(tmp_path / 'out')])
            self.assertEqual(rc, 0)
            doc = json.loads((tmp_path / 'out' / 'figure-build.json').read_text(encoding='utf-8'))
            self.assertEqual(doc['plot_procedure']['missing_cells_marked_NA'], 1)

    def test_curve_no_smoothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            inp = csvfile(tmp_path, 'curves.csv', 'method,run_id,step,value\nA,1,0,0.4\nA,1,1,0.6\nA,2,0,0.5\nA,2,1,0.7\n')
            rc = mod.main(['curve', '--csv', inp, '--run-col', 'run_id', '--outdir', str(tmp_path / 'out')])
            self.assertEqual(rc, 0)
            doc = json.loads((tmp_path / 'out' / 'figure-build.json').read_text(encoding='utf-8'))
            self.assertEqual(doc['plot_procedure']['smoothing'], 'NONE')
            self.assertEqual(doc['plot_procedure']['run_count'], 2)

    def test_no_output_overwrite_without_permission(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            inp = csvfile(tmp_path, 'sample.csv', 'method,value\nA,0.4\n')
            args = ['interval', '--csv', inp, '--outdir', str(tmp_path / 'out')]
            self.assertEqual(mod.main(args), 0)
            self.assertEqual(mod.main(args), 1)


if __name__ == '__main__':
    unittest.main()
