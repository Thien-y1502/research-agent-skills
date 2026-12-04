#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Unit tests for inspect_figure_files.py using temporary directories."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

P = Path(__file__).resolve().parents[1] / 'scripts' / 'inspect_figure_files.py'
spec = importlib.util.spec_from_file_location('figure_inspect', P)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


class InspectFigureFilesTests(unittest.TestCase):
    def test_missing_reports_missing(self):
        with tempfile.TemporaryDirectory() as tmp:
            report = mod.inspect(Path(tmp) / 'missing.png')
            self.assertIs(report['exists'], False)
            self.assertIn('NOT_TESTED', report['scientific_validity'])

    def test_svg_raster_wrapped_warning(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / 'plot.svg'
            p.write_text(
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10">'
                '<image href="data:image/png;base64,x" width="10" height="10"/></svg>',
                encoding='utf-8',
            )
            report = mod.inspect(p)
            self.assertEqual(report['svg_content_counts']['image'], 1)
            self.assertTrue(any('wrap raster' in item for item in report['notes']))

    def test_png_effective_dpi_computed_from_native_pixels(self):
        from PIL import Image

        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / 'plot.png'
            Image.new('RGB', (1000, 500)).save(p)
            report = mod.inspect(p, width_mm=100, min_effective_dpi=300)
            self.assertEqual(round(report['effective_dpi_at_requested_width']), 254)
            self.assertTrue(any('below caller-supplied' in item for item in report['notes']))


if __name__ == '__main__':
    unittest.main()
