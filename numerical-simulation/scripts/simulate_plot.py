#!/usr/bin/env python
"""Reusable baseline for numerical simulation and scientific plotting.

This script reads raw tabular data, computes derived summaries, and writes
figures to a separate output directory. It never edits the input file.
"""

from __future__ import annotations

import argparse
import json
import platform
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy
import seaborn as sns


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, type=Path, help="Raw input table (.csv, .tsv, .txt, .xlsx).")
    parser.add_argument("--output", required=True, type=Path, help="Directory for derived outputs.")
    parser.add_argument(
        "--plots",
        default="line,scatter,heatmap",
        help="Comma-separated plot types: line, scatter, pairplot, heatmap.",
    )
    parser.add_argument("--sheet", default=None, help="Excel sheet name or index for .xlsx inputs.")
    parser.add_argument("--seed", default=0, type=int, help="Random seed recorded for reproducibility.")
    parser.add_argument("--x", default=None, help="Optional x column for line/scatter plots.")
    parser.add_argument("--y", default=None, help="Optional y column for line/scatter plots.")
    return parser.parse_args()


def read_table(path: Path, sheet: str | None = None) -> pd.DataFrame:
    suffix = path.suffix.lower()
    if suffix == ".csv":
        return pd.read_csv(path)
    if suffix in {".tsv", ".txt"}:
        return pd.read_csv(path, sep=None, engine="python")
    if suffix in {".xlsx", ".xls"}:
        return pd.read_excel(path, sheet_name=sheet if sheet is not None else 0)
    raise ValueError(f"Unsupported input type: {suffix}")


def choose_xy(numeric: pd.DataFrame, x: str | None, y: str | None) -> tuple[str, str]:
    columns = list(numeric.columns)
    if len(columns) < 2:
        raise ValueError("At least two numeric columns are required for line or scatter plots.")
    x_col = x if x in columns else columns[0]
    y_col = y if y in columns else columns[1]
    return x_col, y_col


def save_current_figure(output_dir: Path, stem: str) -> None:
    plt.savefig(output_dir / f"{stem}.png", dpi=300, bbox_inches="tight")
    plt.savefig(output_dir / f"{stem}.pdf", bbox_inches="tight")
    plt.close()


def plot_line(numeric: pd.DataFrame, output_dir: Path, x_col: str, y_col: str) -> None:
    fig, ax = plt.subplots(figsize=(6.5, 4.0), constrained_layout=True)
    sns.lineplot(data=numeric, x=x_col, y=y_col, marker="o", ax=ax)
    ax.set_xlabel(x_col)
    ax.set_ylabel(y_col)
    ax.set_title(f"{y_col} vs {x_col}")
    save_current_figure(output_dir, "line_plot")


def plot_scatter(numeric: pd.DataFrame, output_dir: Path, x_col: str, y_col: str) -> None:
    fig, ax = plt.subplots(figsize=(5.5, 4.5), constrained_layout=True)
    sns.regplot(data=numeric, x=x_col, y=y_col, ci=95, scatter_kws={"s": 28, "alpha": 0.8}, ax=ax)
    ax.set_xlabel(x_col)
    ax.set_ylabel(y_col)
    ax.set_title(f"{y_col} vs {x_col}")
    save_current_figure(output_dir, "scatter_regression")


def plot_heatmap(correlation: pd.DataFrame, output_dir: Path) -> None:
    size = max(4.0, min(12.0, 0.45 * len(correlation.columns) + 2.5))
    fig, ax = plt.subplots(figsize=(size, size), constrained_layout=True)
    sns.heatmap(correlation, cmap="vlag", center=0.0, square=True, linewidths=0.2, ax=ax)
    ax.set_title("Numeric-column correlation")
    save_current_figure(output_dir, "correlation_heatmap")


def plot_pairplot(numeric: pd.DataFrame, output_dir: Path) -> None:
    sample = numeric.iloc[:, : min(6, numeric.shape[1])].dropna()
    grid = sns.pairplot(sample, corner=True, diag_kind="hist", plot_kws={"s": 18, "alpha": 0.75})
    grid.fig.savefig(output_dir / "pairplot.png", dpi=300, bbox_inches="tight")
    grid.fig.savefig(output_dir / "pairplot.pdf", bbox_inches="tight")
    plt.close(grid.fig)


def normalize_plots(raw: str) -> set[str]:
    allowed = {"line", "scatter", "pairplot", "heatmap"}
    requested = {item.strip().lower() for item in raw.split(",") if item.strip()}
    unknown = requested - allowed
    if unknown:
        raise ValueError(f"Unknown plot type(s): {', '.join(sorted(unknown))}")
    return requested


def package_versions() -> dict[str, str]:
    return {
        "python": platform.python_version(),
        "numpy": np.__version__,
        "pandas": pd.__version__,
        "scipy": scipy.__version__,
        "matplotlib": matplotlib.__version__,
        "seaborn": sns.__version__,
    }


def run_analysis(args: argparse.Namespace) -> dict[str, object]:
    rng = np.random.default_rng(args.seed)
    args.output.mkdir(parents=True, exist_ok=True)

    raw = read_table(args.input, args.sheet)
    numeric = raw.select_dtypes(include=[np.number]).copy()
    if numeric.empty:
        raise ValueError("No numeric columns found in the input data.")

    summary = numeric.describe().T
    summary["missing"] = numeric.isna().sum()
    summary["finite"] = np.isfinite(numeric).sum()
    summary.to_csv(args.output / "numeric_summary.csv")

    correlation = numeric.corr(numeric_only=True)
    correlation.to_csv(args.output / "numeric_correlation.csv")

    requested_plots = normalize_plots(args.plots)
    x_col, y_col = choose_xy(numeric, args.x, args.y) if requested_plots & {"line", "scatter"} else (None, None)

    sns.set_theme(context="paper", style="whitegrid", palette="colorblind")
    if "line" in requested_plots:
        plot_line(numeric, args.output, x_col, y_col)
    if "scatter" in requested_plots:
        plot_scatter(numeric, args.output, x_col, y_col)
    if "heatmap" in requested_plots:
        plot_heatmap(correlation, args.output)
    if "pairplot" in requested_plots:
        plot_pairplot(numeric, args.output)

    random_check = float(rng.normal())
    metadata = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "input": str(args.input.resolve()),
        "output": str(args.output.resolve()),
        "seed": args.seed,
        "random_generator_check": random_check,
        "rows": int(raw.shape[0]),
        "columns": int(raw.shape[1]),
        "numeric_columns": list(numeric.columns),
        "plots": sorted(requested_plots),
        "versions": package_versions(),
    }
    (args.output / "run_metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    return metadata


def main() -> None:
    args = parse_args()
    metadata = run_analysis(args)
    print(json.dumps(metadata, indent=2))


if __name__ == "__main__":
    main()
