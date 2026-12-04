#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Audit structural object-level editability of scientific figure source files.

Usage:
  python3 scripts/audit_editable_master.py figure.drawio --svg figure.svg \
      --pdf figure.pdf --png figure.png --json qa.json

This is a deterministic *structure* audit. It cannot establish correct scientific
meaning, print-scale aesthetics, or whether a GUI editor imported the file.
"""

from __future__ import annotations

import argparse
import base64
import copy
import hashlib
import json
import re
import sys
import urllib.parse
import xml.etree.ElementTree as ET
import zlib
from pathlib import Path

SVG_NS = "http://www.w3.org/2000/svg"
RASTER_URI_RE = re.compile(r"data\s*:\s*image\s*/", re.I)
IMAGE_STYLE_RE = re.compile(r"(?:^|;)\s*(?:image|shape)\s*=\s*(?:data:image/|image(?:;|$))", re.I)
SVG_RE = re.compile(r"\.svg$", re.I)


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fail_if_missing(path: Path) -> None:
    if not path.is_file():
        raise ValueError(f"Input not found: {path}")


def drawio_models(root: ET.Element) -> list[ET.Element]:
    if root.tag == "mxGraphModel":
        return [root]
    if root.tag == "diagram":
        diagrams = [root]
    elif root.tag == "mxfile":
        diagrams = root.findall("diagram")
    else:
        raise ValueError("Not an mxfile, diagram or mxGraphModel document")
    models: list[ET.Element] = []
    for diagram in diagrams:
        direct = diagram.find("mxGraphModel")
        if direct is not None:
            models.append(direct)
            continue
        payload = (diagram.text or "").strip()
        if not payload:
            raise ValueError("Drawio diagram has no mxGraphModel or compressed XML")
        try:
            binary = base64.b64decode(payload)
            decoded = zlib.decompress(binary, -15).decode("utf-8")
            xml = urllib.parse.unquote(decoded)
            models.append(ET.fromstring(xml))
        except Exception as ex:
            raise ValueError(f"Drawio compressed model cannot be decoded: {ex}") from ex
    if not models:
        raise ValueError("No diagram models were found")
    return models


def cell_label(cell: ET.Element, parent_map: dict[ET.Element, ET.Element]) -> str:
    value = cell.get("value", "")
    if value:
        return value
    parent = parent_map.get(cell)
    if parent is not None and parent.tag.lower() in ("object", "userobject"):
        return parent.get("label", "") or parent.get("value", "")
    return ""


def audit_drawio(path: Path) -> dict:
    fail_if_missing(path)
    root = ET.parse(path).getroot()
    models = drawio_models(root)
    vertices, edges, text_nodes = 0, 0, 0
    ids: list[str] = []
    bad_images: list[str] = []
    missing_geometry: list[str] = []
    examples: list[tuple[ET.Element, ET.Element | None, ET.Element | None]] = []
    dangling = 0
    for mi, model in enumerate(models):
        parent_map = {c: p for p in model.iter() for c in p}
        cells = list(model.iter("mxCell"))
        local_ids = {c.get("id") for c in cells if c.get("id")}
        for cell in cells:
            cid = cell.get("id", "")
            if cid:
                ids.append(f"{mi}:{cid}")
            label = cell_label(cell, parent_map)
            style = cell.get("style", "")
            if RASTER_URI_RE.search(style) or IMAGE_STYLE_RE.search(style) or \
               "shape=image" in style.lower() or "image=" in style.lower() or \
               "<img" in label.lower() or RASTER_URI_RE.search(label):
                bad_images.append(cid or "anonymous")
            if cell.get("vertex") == "1":
                vertices += 1
                if label.strip():
                    text_nodes += 1
                    examples.append((cell, parent_map.get(cell), cell.find("mxGeometry")))
                if cell.find("mxGeometry") is None:
                    missing_geometry.append(cid)
            elif cell.get("edge") == "1":
                edges += 1
                for end in ("source", "target"):
                    link = cell.get(end)
                    if link and link not in local_ids:
                        dangling += 1
        for tag in model.iter():
            if tag.tag.lower() in ("image", "img"):
                bad_images.append(tag.get("id", "image tag"))
    duplicates = len(ids) - len(set(ids))
    errors = []
    if not vertices:
        errors.append("No native editable vertices")
    if not text_nodes:
        errors.append("No native editable labels")
    if bad_images:
        errors.append(f"Embedded/non-native image objects: {len(bad_images)}")
    if duplicates:
        errors.append(f"Duplicated model-local cell IDs: {duplicates}")
    if missing_geometry:
        errors.append(f"Vertices without native geometry: {len(missing_geometry)}")
    if dangling:
        errors.append(f"Unresolved explicit edge endpoints: {dangling}")
    # A harmless mutation of a cloned in-memory object checks the presence of
    # independently addressable native label and move attributes; not a GUI test.
    mutation_test = "NOT_TESTED"
    movement = "NOT_TESTED"
    if examples:
        target, parent, geom = examples[0]
        if parent is not None and parent.tag.lower() in ("object", "userobject") and \
           (parent.get("label") or parent.get("value")):
            clone_parent = copy.deepcopy(parent)
            key = "label" if parent.get("label") else "value"
            original = clone_parent.get(key, "")
            clone_parent.set(key, original + " [QA edit]")
            label_changed = clone_parent.get(key) != parent.get(key)
            cloned = next((x for x in clone_parent.iter("mxCell")), None)
        else:
            cloned = copy.deepcopy(target)
            original = cloned.get("value", "")
            cloned.set("value", original + " [QA edit]")
            label_changed = cloned.get("value") != target.get("value")
        if geom is not None and geom.get("x") is not None and cloned is not None:
            oldx = geom.get("x")
            new_geom = cloned.find("mxGeometry")
            if new_geom is not None:
                new_geom.set("x", str(float(oldx) + 7))
                movement = "PASS" if new_geom.get("x") != oldx and geom.get("x") == oldx else "FAIL"
        mutation_test = "PASS" if label_changed else "FAIL"
    return {
        "status": "FAIL" if errors else "PASS",
        "sha256": sha256(path),
        "model_count": len(models),
        "native_vertices": vertices,
        "native_edges": edges,
        "native_nonempty_labels": text_nodes,
        "embedded_images": len(bad_images),
        "duplicate_ids": duplicates,
        "unresolved_explicit_edges": dangling,
        "label_clone_mutation": mutation_test,
        "native_geometry_mutation": movement,
        "gui_import_and_edit": "NOT_TESTED",
        "errors": errors,
    }


def audit_svg(path: Path) -> dict:
    fail_if_missing(path)
    root = ET.parse(path).getroot()
    if root.tag not in ("svg", f"{{{SVG_NS}}}svg"):
        raise ValueError("File is not an SVG root")
    tags = {"text": 0, "tspan": 0, "path": 0, "line": 0,
            "rect": 0, "circle": 0, "ellipse": 0, "image": 0}
    embedded = []
    external = []
    ids: list[str] = []
    for el in root.iter():
        local = el.tag.split("}")[-1]
        if local in tags:
            tags[local] += 1
        if el.get("id"):
            ids.append(el.get("id"))
        href = el.get("href", "") or el.get("{http://www.w3.org/1999/xlink}href", "")
        if local in ("image", "foreignObject") or RASTER_URI_RE.search(href):
            embedded.append(local)
        if href.lower().startswith(("http://", "https://", "file:")):
            external.append(href[:100])
    errors = []
    if not tags["text"]:
        errors.append("SVG has no editable text elements; labels may be paths or raster")
    if not (tags["path"] + tags["line"] + tags["rect"] + tags["circle"] + tags["ellipse"]):
        errors.append("SVG has no native geometric shapes")
    if embedded:
        errors.append("Embedded image/foreignObject elements in SVG")
    if external:
        errors.append("External href resources in SVG")
    if len(set(ids)) != len(ids):
        errors.append("Repeated SVG element IDs")
    return {
        "status": "FAIL" if errors else "PASS",
        "sha256": sha256(path),
        "native_svg_elements": tags,
        "embedded_or_foreign_images": len(embedded),
        "external_references": external,
        "errors": errors,
    }


def audit_pdf(path: Path) -> dict:
    fail_if_missing(path)
    try:
        import fitz
    except ImportError:
        return {"status": "NOT_TESTED", "reason": "PyMuPDF not installed"}
    pdf = fitz.open(path)
    imgs = sum(len(page.get_images(full=True)) for page in pdf)
    lines = sum(len(page.get_drawings()) for page in pdf)
    text_chars = sum(len(page.get_text()) for page in pdf)
    errors = []
    if not lines:
        errors.append("PDF has no detectable vector drawing commands")
    if imgs:
        errors.append("PDF contains embedded raster images; inspect if intentional scientific evidence")
    return {"status": "FAIL" if errors else "PASS",
            "sha256": sha256(path), "pages": len(pdf),
            "raster_image_objects": imgs, "vector_drawing_objects": lines,
            "searchable_text_chars": text_chars, "errors": errors}


def audit_png(path: Path) -> dict:
    fail_if_missing(path)
    try:
        from PIL import Image
    except ImportError:
        return {"status": "NOT_TESTED", "reason": "Pillow not installed"}
    with Image.open(path) as img:
        w, h = img.size
        dpi = img.info.get("dpi")
    errors = []
    if w < 400 or h < 250:
        errors.append("Preview is too small for ordinary figure inspection")
    return {"status": "FAIL" if errors else "PASS",
            "sha256": sha256(path), "width": w, "height": h,
            "dpi_metadata": dpi, "role": "preview-only", "errors": errors}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("master", type=Path, help="Native .drawio or .svg authoritative master")
    parser.add_argument("--svg", type=Path, help="Optional independently editable SVG")
    parser.add_argument("--pdf", type=Path, help="Optional exported PDF vector")
    parser.add_argument("--png", type=Path, help="Optional exported PNG preview")
    parser.add_argument("--source", type=Path, help="Optional evidence source to hash")
    parser.add_argument("--json", type=Path, help="Write machine-readable QA report")
    args = parser.parse_args(argv)
    suffix = args.master.suffix.lower()
    try:
        if suffix in (".drawio", ".xml"):
            report = {"master_kind": "drawio", "master": audit_drawio(args.master)}
        elif suffix == ".svg":
            report = {"master_kind": "svg", "master": audit_svg(args.master)}
        else:
            raise ValueError("Master must be .drawio, .xml or native .svg (never .png)")
        if args.svg:
            report["svg"] = audit_svg(args.svg)
        if args.pdf:
            report["pdf"] = audit_pdf(args.pdf)
        if args.png:
            report["png"] = audit_png(args.png)
        if args.source:
            fail_if_missing(args.source)
            report["source_sha256"] = sha256(args.source)
        report["science_semantics"] = "NOT_TESTED (requires paper/algorithm review)"
        report["actual_editor_import"] = "NOT_TESTED (requires a GUI round trip)"
        report["print_visual_inspection"] = "NOT_TESTED (requires human evaluation)"
        report["overall_structural_status"] = "FAIL" if any(
            isinstance(v, dict) and v.get("status") == "FAIL" for v in report.values()
        ) else "PASS"
    except (ValueError, ET.ParseError, OSError) as exc:
        report = {"overall_structural_status": "FAIL", "error": str(exc)}
    payload = json.dumps(report, indent=2, ensure_ascii=True)
    print(payload)
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(payload + "\n", encoding="utf-8")
    return 0 if report["overall_structural_status"] == "PASS" else 2


if __name__ == "__main__":
    sys.exit(main())
