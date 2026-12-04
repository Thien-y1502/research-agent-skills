#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Generate honest vector/raster plots from an AUTHOR-SUPPLIED CSV only.

This tool never invents error bars, computes p-values, smooths curves or runs experiments.
It emits SVG, PDF, PNG and a build manifest. A plot is NOT a scientific validation.
Requires matplotlib and numpy. See references/FIGURE_IMPLEMENTATION.md.
"""
import argparse
import csv
import hashlib
import json
import math
from collections import defaultdict
from pathlib import Path


def require_float(value, where):
    try:
        out = float(value)
    except (TypeError, ValueError):
        raise ValueError(f'{where}: expected numeric, got {value!r}') from None
    if not math.isfinite(out):
        raise ValueError(f'{where}: non-finite numeric value {value!r}')
    return out


def read_csv(path):
    with path.open('r', encoding='utf-8-sig', newline='') as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError('Input CSV requires a header row')
        rows = list(reader)
    if not rows:
        raise ValueError('Input CSV has no data rows')
    return rows, reader.fieldnames


def must_have(fields, columns):
    missing = sorted({col for col in columns if col and col not in fields})
    if missing:
        raise ValueError('Missing CSV column(s): ' + ', '.join(missing))


def plot_interval(ax, rows, args, cols):
    must_have(cols, [args.label_col, args.value_col, args.low_col, args.high_col])
    if bool(args.low_col) != bool(args.high_col):
        raise ValueError('--low-col and --high-col must be given together')
    labels = [row[args.label_col] for row in rows]
    if len(set(labels)) != len(labels):
        raise ValueError('Interval labels must be unique; use facets or an explicit key')
    values = [require_float(r[args.value_col], f'{args.value_col} row {i}') for i, r in enumerate(rows, 1)]
    y = list(range(len(rows)))
    if args.low_col:
        low = [require_float(r[args.low_col], f'{args.low_col} row {i}') for i, r in enumerate(rows, 1)]
        high = [require_float(r[args.high_col], f'{args.high_col} row {i}') for i, r in enumerate(rows, 1)]
        for i, (a, b, c) in enumerate(zip(low, values, high), 1):
            if a > b or b > c:
                raise ValueError(f'row {i}: require low <= estimate <= high')
        ax.errorbar(values, y, xerr=[[v-l for v,l in zip(values,low)], [h-v for h,v in zip(high,values)]],
                    fmt='o', capsize=3, linewidth=1.5)
    else:
        ax.plot(values, y, 'o', markersize=5)
    ax.set_yticks(y, labels)
    ax.invert_yaxis()
    ax.set_xlabel(args.xlabel or args.value_col)
    ax.set_ylabel(args.ylabel)
    ax.grid(axis='x', alpha=0.22)
    return {'figure_type': 'point-interval' if args.low_col else 'point-estimate',
            'error_bar_semantics': 'Supplied lower/upper columns; method must be documented by author' if args.low_col else 'No error bars'}


def plot_paired(ax, rows, args, cols):
    must_have(cols, [args.pair_col, args.method_col, args.value_col])
    a, b = args.methods
    if a == b:
        raise ValueError('--methods must contain two different method names')
    paired = defaultdict(dict)
    for i, r in enumerate(rows, 1):
        method = r[args.method_col]
        if method not in {a,b}:
            continue
        pair_id = r[args.pair_col].strip()
        if not pair_id:
            raise ValueError(f'row {i}: blank pair ID')
        if method in paired[pair_id]:
            raise ValueError(f'row {i}: repeated pair_id/method: {pair_id}/{method}')
        paired[pair_id][method] = require_float(r[args.value_col], f'{args.value_col} row {i}')
    if not paired:
        raise ValueError('No rows for the selected pair of methods')
    incomplete = [pid for pid, obs in paired.items() if set(obs) != {a,b}]
    if incomplete:
        raise ValueError('Incomplete method pairs (no rows are silently dropped): ' + ', '.join(incomplete[:12]))
    ids = sorted(paired)
    deltas = [paired[pid][b] - paired[pid][a] for pid in ids]
    ax.axhline(0, linewidth=1, linestyle='--', color='0.35')
    ax.plot(range(len(ids)), deltas, 'o', markersize=5)
    if len(ids) <= 15:
        ax.set_xticks(range(len(ids)), ids, rotation=65 if len(ids) > 7 else 0, ha='right' if len(ids) > 7 else 'center')
        ax.set_xlabel(args.xlabel or args.pair_col)
    else:
        ax.set_xticks([])
        ax.set_xlabel(args.xlabel or f'{len(ids)} paired units (IDs retained in source CSV)')
    ax.set_ylabel(args.ylabel or f'{b} minus {a} ({args.value_col})')
    ax.grid(axis='y', alpha=0.2)
    return {'figure_type': 'paired-raw-difference', 'pair_count': len(ids), 'difference': f'{b} - {a}',
            'inference': 'Descriptive per-pair differences only; no CI or p-value computed'}


def plot_curve(ax, rows, args, cols):
    must_have(cols, [args.x_col, args.value_col, args.method_col, args.run_col])
    groups = defaultdict(list)
    for i, r in enumerate(rows, 1):
        name = r[args.method_col]
        run = r[args.run_col] if args.run_col else ''
        x = require_float(r[args.x_col], f'{args.x_col} row {i}')
        y = require_float(r[args.value_col], f'{args.value_col} row {i}')
        groups[(name,run)].append((x,y))
    n_methods = len({method for method,run in groups})
    palette = __import__('matplotlib').colormaps['tab10']
    colors = {name:palette(i % 10) for i,name in enumerate(sorted({method for method,run in groups}))}
    observed_method = set()
    for (method,run), points in sorted(groups.items()):
        xs = [x for x,y in points]
        if len(set(xs)) != len(xs):
            raise ValueError(f'{method}/{run}: duplicate x positions (cannot average implicitly)')
        points.sort(key=lambda t: t[0])
        label = (f'{method} | {run}' if run else method)
        if len(groups)>12:
            label = method if method not in observed_method else '_nolegend_'
        observed_method.add(method)
        ax.plot([x for x,y in points], [y for x,y in points], marker='o', markersize=2.8,
                color=colors[method], alpha=0.72 if args.run_col else 1.0,
                linewidth=1.25, label=label)
    ax.set_xlabel(args.xlabel or args.x_col)
    ax.set_ylabel(args.ylabel or args.value_col)
    ax.grid(alpha=0.2)
    if len(groups) <= 12 or n_methods <= 12:
        ax.legend(frameon=False, fontsize=7)
    return {'figure_type': 'raw-observed-curve', 'run_count': len(groups),
            'smoothing': 'NONE', 'interpolation': 'Only straight segments between observed x coordinates; not measured intermediate points'}


def plot_matrix(ax, rows, args, cols):
    import numpy as np
    must_have(cols, [args.row_col, args.column_col, args.value_col])
    names_y = list(dict.fromkeys(r[args.row_col] for r in rows))
    names_x = list(dict.fromkeys(r[args.column_col] for r in rows))
    matrix = np.full((len(names_y), len(names_x)), np.nan)
    ids_x = {k:i for i,k in enumerate(names_x)}
    ids_y = {k:i for i,k in enumerate(names_y)}
    for i, r in enumerate(rows, 1):
        iy, ix = ids_y[r[args.row_col]], ids_x[r[args.column_col]]
        if not np.isnan(matrix[iy,ix]):
            raise ValueError(f'row {i}: duplicate matrix cell; aggregate explicitly upstream')
        matrix[iy,ix] = require_float(r[args.value_col], f'{args.value_col} row {i}')
    cmap = __import__('matplotlib').colormaps['viridis'].copy()
    cmap.set_bad('0.9')
    obj = ax.imshow(np.ma.masked_invalid(matrix), interpolation='nearest', cmap=cmap, aspect='auto')
    ax.figure.colorbar(obj, ax=ax, label=args.value_col, fraction=0.04, pad=0.04)
    ax.set_xticks(range(len(names_x)), names_x, rotation=50 if len(names_x)>4 else 0, ha='right' if len(names_x)>4 else 'center')
    ax.set_yticks(range(len(names_y)), names_y)
    ax.set_xlabel(args.xlabel or args.column_col)
    ax.set_ylabel(args.ylabel or args.row_col)
    for i in range(len(names_y)):
        for j in range(len(names_x)):
            cell = matrix[i,j]
            if np.isnan(cell):
                ax.text(j,i,'NA',ha='center',va='center',fontsize=7)
            elif len(names_x)*len(names_y) <= 120:
                ax.text(j,i,f'{cell:.3g}',ha='center',va='center',fontsize=7,
                        color='white' if (cell < np.nanmin(matrix) + 0.58*(np.nanmax(matrix)-np.nanmin(matrix))) else 'black')
    missing = int(np.isnan(matrix).sum())
    return {'figure_type':'matrix-observed-values', 'missing_cells_marked_NA':missing,
            'normalization':'NONE: input values displayed unchanged'}


def plot_scatter(ax, rows, args, cols):
    must_have(cols, [args.x_col, args.value_col, args.label_col])
    points = []
    for i, r in enumerate(rows, 1):
        x = require_float(r[args.x_col], f'{args.x_col} row {i}')
        y = require_float(r[args.value_col], f'{args.value_col} row {i}')
        points.append((x,y,r[args.label_col] if args.label_col else ''))
    ax.scatter([x for x,y,l in points], [y for x,y,l in points], s=35)
    if args.label_col:
        for x,y,label in points:
            ax.annotate(label, (x,y), xytext=(3,3), textcoords='offset points', fontsize=7)
    ax.set_xlabel(args.xlabel or args.x_col)
    ax.set_ylabel(args.ylabel or args.value_col)
    ax.grid(alpha=0.2)
    return {'figure_type':'scatter-raw-pairs', 'pareto_front':'NOT_COMPUTED', 'point_count':len(points)}


def construct_parser():
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest='kind', required=True)
    for kind in ('interval','paired','curve','matrix','scatter'):
        sub = subparsers.add_parser(kind)
        sub.add_argument('--csv', required=True, type=Path, help='Actual source CSV; no synthetic generation')
        sub.add_argument('--outdir', required=True, type=Path)
        sub.add_argument('--xlabel', default='')
        sub.add_argument('--ylabel', default='')
        sub.add_argument('--title', default='')
        sub.add_argument('--value-col', default='value')
        sub.add_argument('--width-mm', type=float, default=130.0, help='Working width, NOT a venue rule')
        sub.add_argument('--height-mm', type=float, default=85.0)
        sub.add_argument('--dpi', type=int, default=300)
        sub.add_argument('--overwrite', action='store_true', help='Explicitly allow replacing output exports')
        if kind == 'interval':
            sub.add_argument('--label-col', default='method')
            sub.add_argument('--low-col', default='')
            sub.add_argument('--high-col', default='')
        elif kind == 'paired':
            sub.add_argument('--pair-col', default='pair_id')
            sub.add_argument('--method-col', default='method')
            sub.add_argument('--methods', nargs=2, required=True)
        elif kind == 'curve':
            sub.add_argument('--x-col', default='step')
            sub.add_argument('--method-col', default='method')
            sub.add_argument('--run-col', default='')
        elif kind == 'matrix':
            sub.add_argument('--row-col', default='row')
            sub.add_argument('--column-col', default='column')
        elif kind == 'scatter':
            sub.add_argument('--x-col', default='x')
            sub.add_argument('--label-col', default='')
    return parser


def main(argv=None):
    args = construct_parser().parse_args(argv)
    if args.width_mm <= 20 or args.height_mm <= 20 or args.dpi < 72 or args.dpi > 1200:
        raise SystemExit('ERROR: invalid physical size or DPI')
    try:
        rows, fields = read_csv(args.csv)
        files = [args.outdir / ('figure.'+ext) for ext in ('svg','pdf','png')]
        files += [args.outdir / 'figure-build.json']
        if not args.overwrite and any(p.exists() for p in files):
            raise ValueError('Output already exists; use a fresh folder or --overwrite explicitly')
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,
                             'axes.labelsize':9, 'xtick.labelsize':8, 'ytick.labelsize':8,
                             'svg.fonttype':'none','pdf.fonttype':42,
                             'savefig.facecolor':'white'})
        fig, ax = plt.subplots(figsize=(args.width_mm/25.4,args.height_mm/25.4), layout='constrained')
        recipes = {'interval':plot_interval,'paired':plot_paired,'curve':plot_curve,
                   'matrix':plot_matrix,'scatter':plot_scatter}
        metadata = recipes[args.kind](ax,rows,args,fields)
        if args.kind != 'matrix':
            ax.spines['top'].set_visible(False)
            ax.spines['right'].set_visible(False)
            ax.tick_params(length=3)
        if args.title:
            ax.set_title(args.title, fontsize=10)
        args.outdir.mkdir(parents=True, exist_ok=True)
        for p in files[:3]:
            fig.savefig(p, dpi=args.dpi)
        plt.close(fig)
        build = {
            'source_csv':str(args.csv.resolve()),
            'source_sha256':hashlib.sha256(args.csv.read_bytes()).hexdigest(),
            'input_header':fields, 'input_row_count':len(rows), 'kind':args.kind,
            'width_mm':args.width_mm, 'height_mm':args.height_mm, 'raster_dpi':args.dpi,
            'outputs':[str(p.resolve()) for p in files[:3]],
            'rendering_library':'matplotlib '+matplotlib.__version__,
            'plot_procedure':metadata, 'no_statistical_validation':True,
            'evidence_status':'AUTHOR_SUPPLIED_INPUT_NOT_INDEPENDENTLY_VERIFIED'
        }
        files[3].write_text(json.dumps(build,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
        print('PASS: figure exports generated from supplied CSV; source-truth and venue QA NOT_TESTED')
        for p in files: print(p)
    except (OSError,ValueError,ImportError) as exc:
        print('ERROR:',exc)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
