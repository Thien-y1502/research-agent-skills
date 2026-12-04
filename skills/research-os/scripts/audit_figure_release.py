#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Check deterministic figure package completeness, provenance, basic vector/raster structure."""
import argparse, csv, hashlib, json, sys, xml.etree.ElementTree as ET
from pathlib import Path

def digest(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def audit(folder, require_visual):
    p=Path(folder).resolve(); issues=[]
    for name in ['plot_data.csv','figure_spec.json','caption_en.md','provenance.json','plot.py','requirements.figure.txt']:
        if not (p/name).is_file():issues.append(f'Missing {name}')
    if issues:return issues
    try:
        spec=json.loads((p/'figure_spec.json').read_text(encoding='utf-8'))
        provenance=json.loads((p/'provenance.json').read_text(encoding='utf-8'))
        ident=spec['figure_id']
        for name in [f'{ident}.pdf',f'{ident}.svg',f'{ident}.png']:
            path=p/name
            if not path.is_file():issues.append(f'Missing {name}');continue
            if path.stat().st_size == 0:issues.append(f'Empty {name}');continue
            if provenance.get('outputs',{}).get(name)!=digest(path):issues.append(f'Checksum mismatch {name}')
        if (p/f'{ident}.pdf').is_file() and not (p/f'{ident}.pdf').read_bytes().startswith(b'%PDF'):
            issues.append('Not a PDF file')
        if (p/f'{ident}.svg').is_file():
            svg=ET.parse(p/f'{ident}.svg').getroot()
            if not svg.tag.endswith('svg'):issues.append('Invalid SVG root')
            if not any(e.tag.endswith('text') for e in svg.iter()):
                issues.append('SVG has no editable text nodes')
        if (p/f'{ident}.png').is_file():
            from PIL import Image
            with Image.open(p/f'{ident}.png') as im:
                if im.width < 700 or im.height < 450:issues.append('PNG preview too small for requested print-scale QA')
                im.verify()
        expected=provenance.get('source_sha256')
        if expected!=spec.get('source_sha256'):issues.append('Source fingerprint differs from spec')
        raw=Path(provenance.get('source_csv',''))
        if not raw.is_file() or digest(raw)!=expected:issues.append('Original input missing or altered')
        if digest(p/'plot_data.csv') != expected:
            issues.append('Plot-ready data differs from immutable original')
        with (p/'plot_data.csv').open(newline='',encoding='utf-8-sig') as f:
            recs=list(csv.DictReader(f))
        if not recs:issues.append('No plot data rows')
        if len(recs)!=provenance.get('rows'):issues.append('Row count differs from manifest')
        if require_visual and provenance.get('qa_human_visual')!='PASS':
            issues.append('Human visual QA has not been recorded as PASS')
        elif not require_visual and provenance.get('qa_human_visual')!='PASS':
            print('NOTE: Human visual QA remains NOT_TESTED; do not report final figure release.')
    except Exception as error:
        issues.append(f'Parser/validation failure (not PASS): {type(error).__name__}: {error}')
    return issues

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('folder');ap.add_argument('--require-visual',action='store_true')
    a=ap.parse_args();issues=audit(a.folder,a.require_visual)
    if issues:
        print('FIGURE AUDIT FAIL');print('\n'.join(' - '+x for x in issues));sys.exit(2)
    print('FIGURE STRUCTURAL AUDIT PASS (scientific/human visual review remains separate)')
