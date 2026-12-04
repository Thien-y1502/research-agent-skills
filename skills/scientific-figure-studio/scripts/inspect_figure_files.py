#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Read-only technical metadata audit of PDF/SVG/PNG/JPG figure files.

Reports dimensions/pixel density and simple embedded-content counts.
Never claims scientific validity, accessibility, font compliance or venue readiness.
"""
import argparse
import json
from pathlib import Path
import xml.etree.ElementTree as ET


def inspect(path, width_mm=None, min_effective_dpi=None):
    result = {'path':str(path), 'exists':path.is_file(), 'type':path.suffix.lower(),
              'notes':[], 'scientific_validity':'NOT_TESTED', 'publication_policy':'NOT_TESTED'}
    if not path.is_file():
        result['notes'].append('File not found')
        return result
    suffix = path.suffix.lower()
    if suffix in ('.png','.jpg','.jpeg','.tif','.tiff','.webp'):
        try:
            from PIL import Image
            with Image.open(path) as image:
                w,h = image.size
                result.update({'pixel_width':w,'pixel_height':h,'format':image.format,
                               'metadata_dpi':image.info.get('dpi')})
                if width_mm and width_mm > 0:
                    dpi = w / (width_mm / 25.4)
                    result['effective_dpi_at_requested_width'] = round(dpi,1)
                    if min_effective_dpi and dpi + 0.5 < min_effective_dpi:
                        result['notes'].append('Effective DPI below caller-supplied threshold; native detail cannot be recovered by resampling')
        except ImportError:
            result['notes'].append('Pillow unavailable; raster inspection NOT_TESTED')
    elif suffix == '.pdf':
        try:
            import fitz
            with fitz.open(path) as pdf:
                result['pages'] = len(pdf)
                result['page_sizes_mm'] = [[round(p.rect.width*25.4/72,2),round(p.rect.height*25.4/72,2)] for p in pdf]
                result['embedded_raster_images'] = [len(p.get_images(full=True)) for p in pdf]
                result['embedded_font_occurrences'] = [len(p.get_fonts()) for p in pdf]
                result['vector_drawing_objects'] = [len(p.get_drawings()) for p in pdf]
                if all(x == 0 for x in result['vector_drawing_objects']):
                    result['notes'].append('No vector drawing objects detected; inspect manually, not proof of raster-only content')
        except ImportError:
            result['notes'].append('PyMuPDF unavailable; PDF inspection NOT_TESTED')
    elif suffix == '.svg':
        try:
            tree = ET.parse(path)
            root = tree.getroot()
            counts = {}
            for element in root.iter():
                tag = element.tag.rsplit('}',1)[-1]
                counts[tag] = counts.get(tag,0) + 1
            result['svg_viewbox'] = root.attrib.get('viewBox','')
            result['svg_width'] = root.attrib.get('width','')
            result['svg_height'] = root.attrib.get('height','')
            result['svg_content_counts'] = {key:counts.get(key,0) for key in ('text','path','image','line','rect','circle','polyline','polygon')}
            if counts.get('image',0) and not any(counts.get(x,0) for x in ('path','text','line','rect','circle','polyline','polygon')):
                result['notes'].append('SVG may wrap raster image(s) without editable vector content; inspect manually')
        except ET.ParseError as exc:
            result['notes'].append('SVG parsing failed: '+str(exc))
    else:
        result['notes'].append('Unsupported extension for static metadata inspection')
    result['notes'].append('Actual appearance at manuscript size and scientific content are NOT_TESTED')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('files',type=Path,nargs='+')
    parser.add_argument('--width-mm',type=float)
    parser.add_argument('--min-effective-dpi',type=float,help='Caller-specified venue target; no universal default')
    parser.add_argument('--json-out',type=Path)
    args = parser.parse_args()
    if args.width_mm is not None and args.width_mm <= 0:
        parser.error('--width-mm must be positive')
    if args.min_effective_dpi is not None and args.min_effective_dpi <= 0:
        parser.error('--min-effective-dpi must be positive')
    reports = [inspect(f,args.width_mm,args.min_effective_dpi) for f in args.files]
    payload = {'results':reports, 'status':'TECHNICAL_METADATA_ONLY',
               'scientific_and_venue_compliance':'NOT_TESTED'}
    output = json.dumps(payload,indent=2,ensure_ascii=False)
    print(output)
    if args.json_out:
        args.json_out.parent.mkdir(parents=True,exist_ok=True)
        args.json_out.write_text(output+'\n',encoding='utf-8')
    return 1 if any(not r['exists'] for r in reports) else 0


if __name__ == '__main__':
    raise SystemExit(main())
