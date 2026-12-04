#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Generate reproducible publication graphics from EXPLICITLY plot-ready CSV data.

No interpolation, smoothing, fabricated uncertainty or implicit aggregation occurs.
Example: python3 scripts/publication_figure.py path/to/figure_spec.json --out output_dir
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import shutil
import sys

COLORS = ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9", "#555555"]
MARKERS = ["o", "s", "^", "D", "v", "P", "X"]
STYLES = ["-", "--", "-.", ":", "-", "--", "-."]
WIDTH_IN = {"ieee_single": 3.5, "ieee_double": 7.16, "nature_single": 89 / 25.4,
            "nature_double": 183 / 25.4, "custom": None}


def fail(message):
    raise ValueError(message)


def sha256(path):
    obj = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for part in iter(lambda: stream.read(1024 * 1024), b""):
            obj.update(part)
    return obj.hexdigest()


def number(value, label):
    try:
        n = float(value)
    except (ValueError, TypeError) as error:
        raise ValueError(f"Non-numeric {label}: {value!r}") from error
    if not math.isfinite(n):
        fail(f"Nonfinite {label}: {value!r}")
    return n


def require(record, fields, where):
    missing = [key for key in fields if key not in record or record[key] in (None, "", [])]
    if missing:
        fail(f"Missing {where}: {', '.join(missing)}")


def source(spec, spec_path):
    require(spec, ["figure_id", "research_question", "scientific_message", "source_csv",
                   "source_sha256", "data_level", "aggregation_description", "caption_en",
                   "venue_profile", "panels"], "figure specification")
    if spec["data_level"] != "plot_ready":
        fail("Only data_level=plot_ready supported. Prepare and document aggregation upstream.")
    path = (spec_path.parent / spec["source_csv"]).resolve()
    if not path.is_file() or path.suffix.lower() != ".csv":
        fail(f"Source CSV is missing: {path}")
    actual = sha256(path)
    if actual != spec["source_sha256"]:
        fail(f"Input checksum mismatch: expected {spec['source_sha256']}; observed {actual}")
    with path.open("r", newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        cols = reader.fieldnames
        if cols is None or len(cols) != len(set(cols)):
            fail("Missing or duplicated CSV column names")
        rows = list(reader)
    if not rows:
        fail("No observations in source CSV")
    if not isinstance(spec["panels"], list) or len(spec["panels"]) < 1 or len(spec["panels"]) > 8:
        fail("panels must have between 1 and 8 entries")
    for i, p in enumerate(spec["panels"]):
        require(p, ["type", "x", "y", "x_label", "y_label", "scientific_role"], f"panel {i}")
        if p["type"] not in ("line", "scatter", "pareto", "interval", "heatmap"):
            fail(f"Unsupported panel type {p['type']}")
        check = [p["x"], p["y"]]
        if "series" in p: check.append(p["series"])
        if "lower" in p or "upper" in p:
            if not (p.get("lower") and p.get("upper")):
                fail("Uncertainty requires explicitly provided lower and upper columns")
            check.extend([p["lower"], p["upper"]])
        for col in check:
            if col not in cols:
                fail(f"Panel {i} references missing column {col}")
        if p["type"] == "heatmap" and p.get("series"):
            fail("Heatmap must use x and y as category axes; third value column in 'value'")
        if p["type"] == "heatmap" and p.get("value") not in cols:
            fail("Heatmap requires a declared numeric value column")
    return path, rows


def plot(spec, rows, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    from matplotlib.ticker import MaxNLocator
    matplotlib.rcParams.update({"svg.fonttype": "none", "pdf.fonttype": 42,
                                 "font.family": "DejaVu Sans", "axes.spines.top": False,
                                 "axes.spines.right": False,
                                 "axes.linewidth": 0.55, "axes.labelsize": 7,
                                 "xtick.labelsize": 6.4, "ytick.labelsize": 6.4,
                                 "legend.fontsize": 6.2, "lines.linewidth": 1.15,
                                 "savefig.facecolor": "white"})
    pcount = len(spec["panels"])
    key = spec["venue_profile"]
    if key not in WIDTH_IN:
        fail(f"Unknown venue profile {key}; use documented profile or custom")
    width = WIDTH_IN[key] or number(spec.get("custom_width_in"), "custom_width_in")
    if width < 3.0 or width > 15.0:
        fail("Figure width must be between 3 and 15 inches")
    if pcount > 2 and width < 6.0:
        fail("Three or more panels require 2-column width or deliberate custom wider width")
    ncols = min(2, pcount)
    nrows = math.ceil(pcount / ncols)
    height = float(spec.get("height_in") or (2.6 * nrows))
    if height <= 1.5 or height >= 14:
        fail("Unusable figure height")
    fig, axes = plt.subplots(nrows, ncols, figsize=(width, height), squeeze=False, layout="constrained")
    for ix, panel in enumerate(spec["panels"]):
        ax = axes[ix // ncols][ix % ncols]
        ptype = panel["type"]
        xlabel, ylabel = panel["x_label"], panel["y_label"]
        if ptype == "heatmap":
            xs = sorted(set(r[panel["x"]] for r in rows)); ys = sorted(set(r[panel["y"]] for r in rows))
            lookup = {(r[panel["x"]], r[panel["y"]]): number(r[panel["value"]], panel["value"]) for r in rows}
            if len(lookup) != len(rows):
                fail(f"Panel {ix}: duplicate heatmap cells (implicit aggregation forbidden)")
            if len(lookup) != len(xs) * len(ys):
                fail(f"Panel {ix}: incomplete heatmap grid; no implicit imputation")
            arr = [[lookup[(x, y)] for x in xs] for y in ys]
            im = ax.imshow(arr, aspect="auto", cmap="viridis", interpolation="nearest")
            ax.set_xticks(range(len(xs)), xs, rotation=35, ha="right")
            ax.set_yticks(range(len(ys)), ys)
            fig.colorbar(im, ax=ax, fraction=.06, pad=.04, label=panel.get("value_label", panel["value"]))
        else:
            scol = panel.get("series")
            names = sorted({r[scol] for r in rows}) if scol else ["all"]
            if len(names) > len(COLORS):
                fail(f"Panel {ix}: more than {len(COLORS)} series; simplify or facet")
            for k, name in enumerate(names):
                recs = [r for r in rows if (r[scol] if scol else "all") == name]
                pair = [(number(r[panel["x"]], panel["x"]), number(r[panel["y"]], panel["y"]), r) for r in recs]
                if ptype in ("line", "interval"):
                    pair.sort(key=lambda t: t[0])
                    if len({v[0] for v in pair}) != len(pair):
                        fail(f"Panel {ix}/{name}: duplicate x for line; upstream aggregation required")
                xs = np.array([p[0] for p in pair]); ys = np.array([p[1] for p in pair])
                color=COLORS[k]; marker=MARKERS[k]; ls=STYLES[k]
                if ptype in ("line", "interval"):
                    ax.plot(xs, ys, color=color, marker=marker, linestyle=ls, markersize=3.2,
                            markeredgewidth=.55, label=name if scol else None)
                else:
                    ax.scatter(xs, ys, color=color, marker=marker, s=18,
                               edgecolors="white", linewidths=.25, label=name if scol else None)
                if ptype == "pareto":
                    # Points are shown; no undocumented optimization direction or fabricated frontier.
                    if not panel.get("x_direction") in ("min", "max") or not panel.get("y_direction") in ("min", "max"):
                        fail("Pareto scatter requires both optimization directions; cannot infer frontier")
                if panel.get("lower"):
                    lo=np.array([number(t[2][panel["lower"]], panel["lower"]) for t in pair])
                    hi=np.array([number(t[2][panel["upper"]], panel["upper"]) for t in pair])
                    if np.any(lo > ys) or np.any(hi < ys):
                        fail("Uncertainty bounds fail lower <= y <= upper")
                    if ptype in ("line", "interval"):
                        ax.fill_between(xs,lo,hi,alpha=.14,color=color,linewidth=0)
                    else:
                        ax.errorbar(xs, ys, yerr=np.array([ys-lo,hi-ys]), fmt="none", color=color,
                                    alpha=.7, linewidth=.75, capsize=1.9)
            if scol:
                ax.legend(loc="upper left",bbox_to_anchor=(1.01,1.01),frameon=False,borderaxespad=0)
            ax.xaxis.set_major_locator(MaxNLocator(nbins=5))
            ax.yaxis.set_major_locator(MaxNLocator(nbins=5))
            ax.grid(True,alpha=.18,linewidth=.5)
        ax.set_xlabel(xlabel); ax.set_ylabel(ylabel)
        ax.text(-0.14,1.045,f"({chr(97+ix)})", transform=ax.transAxes, fontsize=8,
                weight="bold", va="bottom", ha="left", clip_on=False)
        if panel.get("x_scale") in ("log", "symlog"):ax.set_xscale(panel["x_scale"])
        if panel.get("y_scale") in ("log", "symlog"):ax.set_yscale(panel["y_scale"])
    for ix in range(pcount, nrows*ncols):axes[ix//ncols][ix%ncols].axis("off")
    basename=spec["figure_id"]
    for extension in ["pdf", "svg", "png"]:
        fig.savefig(out/f"{basename}.{extension}", dpi=450 if extension=="png" else 300)
    plt.close(fig)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec",type=Path);parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    spec_path=args.spec.resolve()
    spec=json.loads(spec_path.read_text(encoding="utf-8"))
    raw, rows=source(spec,spec_path)
    out=args.out.resolve();out.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(raw,out/"plot_data.csv")
    shutil.copyfile(Path(__file__).resolve(), out/"plot.py")
    plot(spec,rows,out)
    (out/"caption_en.md").write_text(spec["caption_en"].rstrip()+"\n",encoding="utf-8")
    # Export a standalone spec pointing to the byte-identical plot_data.csv copy.
    standalone_spec=dict(spec)
    standalone_spec["source_csv"]="plot_data.csv"
    (out/"figure_spec.json").write_text(json.dumps(standalone_spec,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    import platform, importlib.metadata
    installed={name:importlib.metadata.version(name) for name in ("matplotlib","numpy","pillow")}
    (out/"requirements.figure.txt").write_text("".join(f"{name}=={version}\n" for name,version in installed.items()),encoding="utf-8")
    inputs={"source_csv":str(raw),"source_sha256":sha256(raw),"python_version":platform.python_version(),
            "environment_packages":installed,"data_level":spec["data_level"],
            "aggregation_description":spec["aggregation_description"],"rows":len(rows),
            "qa_human_visual":"NOT_TESTED", "plot_script":"publication_figure.py",
            "outputs":{p.name:sha256(p) for p in out.iterdir() if p.is_file() and p.name!="provenance.json"}}
    (out/"provenance.json").write_text(json.dumps(inputs,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(f"GENERATED {spec['figure_id']}: {len(rows)} actual plot-ready CSV rows; visual QA NOT_TESTED")

if __name__=="__main__":
    try:main()
    except (ValueError,FileNotFoundError,json.JSONDecodeError) as error:
        print(f"FAIL: {error}",file=sys.stderr);sys.exit(2)
