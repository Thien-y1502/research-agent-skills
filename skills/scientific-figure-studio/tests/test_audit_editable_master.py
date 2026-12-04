#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Pure-Python regression checks for audit_editable_master.py."""

import base64
import sys
import tempfile
import unittest
import urllib.parse
import zlib
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from audit_editable_master import audit_drawio, audit_svg


MODEL = """<mxGraphModel><root><mxCell id='0'/><mxCell id='1' parent='0'/>
<mxCell id='node-a' value='Input' style='rounded=0;' vertex='1' parent='1'>
<mxGeometry x='1' y='2' width='150' height='60' as='geometry'/></mxCell>
<mxCell id='node-b' value='Output' style='rounded=0;' vertex='1' parent='1'>
<mxGeometry x='210' y='2' width='150' height='60' as='geometry'/></mxCell>
<mxCell id='edge-a' edge='1' parent='1' source='node-a' target='node-b'>
<mxGeometry relative='1' as='geometry'/></mxCell></root></mxGraphModel>"""


class EditabilityTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def file(self, name, content):
        path = self.dir / name
        path.write_text(content, encoding="utf-8")
        return path

    def test_native_drawio_passes(self):
        p = self.file("normal.drawio", f"<mxfile><diagram>{MODEL}</diagram></mxfile>")
        r = audit_drawio(p)
        self.assertEqual(r["status"], "PASS")
        self.assertEqual(r["native_vertices"], 2)
        self.assertEqual(r["native_nonempty_labels"], 2)
        self.assertEqual(r["label_clone_mutation"], "PASS")
        self.assertEqual(r["native_geometry_mutation"], "PASS")

    def test_compressed_drawio_passes(self):
        binary = zlib.compressobj(level=9, wbits=-15)
        payload = urllib.parse.quote(MODEL, safe="")
        compressed = binary.compress(payload.encode("utf-8")) + binary.flush()
        b64 = base64.b64encode(compressed).decode("ascii")
        p = self.file("compressed.drawio", f"<mxfile><diagram>{b64}</diagram></mxfile>")
        self.assertEqual(audit_drawio(p)["status"], "PASS")

    def test_raster_drawio_rejected(self):
        body = MODEL.replace("rounded=0;", "shape=image;image=data:image/png;base64,AA==;", 1)
        p = self.file("raster.drawio", f"<mxfile><diagram>{body}</diagram></mxfile>")
        r = audit_drawio(p)
        self.assertEqual(r["status"], "FAIL")
        self.assertGreater(r["embedded_images"], 0)

    def test_svg_with_text_and_shapes_passes(self):
        p = self.file(
            "native.svg",
            '<svg xmlns="http://www.w3.org/2000/svg"><rect x="1" y="1" width="12" height="12"/><text x="1" y="24">Edit me</text></svg>',
        )
        self.assertEqual(audit_svg(p)["status"], "PASS")

    def test_svg_wrapped_png_rejected(self):
        p = self.file(
            "fake.svg",
            '<svg xmlns="http://www.w3.org/2000/svg"><image href="data:image/png;base64,AA==" width="100" height="100"/></svg>',
        )
        self.assertEqual(audit_svg(p)["status"], "FAIL")

    def test_svg_text_to_paths_rejected(self):
        p = self.file(
            "paths.svg",
            '<svg xmlns="http://www.w3.org/2000/svg"><path d="M0 0 L9 9"/></svg>',
        )
        self.assertEqual(audit_svg(p)["status"], "FAIL")


if __name__ == "__main__":
    unittest.main()
