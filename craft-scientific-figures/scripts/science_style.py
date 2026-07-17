"""Reusable Matplotlib style and export helpers for scientific figures."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Iterable

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np


IEEE_SINGLE_IN = 3.50
IEEE_DOUBLE_IN = 7.16

OKABE_ITO = {
    "black": "#000000",
    "orange": "#E69F00",
    "sky": "#56B4E9",
    "green": "#009E73",
    "yellow": "#F0E442",
    "blue": "#0072B2",
    "vermilion": "#D55E00",
    "purple": "#CC79A7",
}

SEMANTIC = {
    "ink": "#27323A",
    "muted": "#66717E",
    "grid": "#D7DDE2",
    "flow": OKABE_ITO["blue"],
    "feedback": OKABE_ITO["vermilion"],
    "stock": OKABE_ITO["green"],
    "flow_tint": "#EAF3F8",
    "feedback_tint": "#FCEFEA",
    "paper": "#FFFFFF",
}


def apply_ieee_style(base_font_size: float = 8.0) -> None:
    """Apply a restrained, portable journal style with embedded TrueType fonts."""
    mpl.rcParams.update(
        {
            "font.family": "serif",
            "font.serif": ["STIX Two Text", "Times New Roman", "STIXGeneral", "DejaVu Serif"],
            "mathtext.fontset": "stix",
            "font.size": base_font_size,
            "axes.titlesize": base_font_size + 0.5,
            "axes.labelsize": base_font_size,
            "xtick.labelsize": base_font_size - 0.5,
            "ytick.labelsize": base_font_size - 0.5,
            "legend.fontsize": base_font_size - 0.5,
            "axes.linewidth": 0.8,
            "lines.linewidth": 1.2,
            "patch.linewidth": 0.9,
            "xtick.major.width": 0.8,
            "ytick.major.width": 0.8,
            "xtick.direction": "out",
            "ytick.direction": "out",
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.grid": False,
            "savefig.facecolor": "white",
            "figure.facecolor": "white",
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
            "svg.fonttype": "none",
        }
    )


def figure_size(width: str | float = "single", aspect: float = 0.62) -> tuple[float, float]:
    """Return an exact `(width, height)` in inches for final-size design."""
    if isinstance(width, str):
        choices = {"single": IEEE_SINGLE_IN, "double": IEEE_DOUBLE_IN}
        if width not in choices:
            raise ValueError(f"width must be one of {tuple(choices)} or a positive number")
        width_in = choices[width]
    else:
        width_in = float(width)
    if width_in <= 0 or aspect <= 0:
        raise ValueError("width and aspect must be positive")
    return width_in, width_in * aspect


def export_figure(
    fig: mpl.figure.Figure,
    stem: str | Path,
    formats: Iterable[str] = ("pdf", "svg", "png"),
    dpi: int = 600,
    transparent: bool = False,
) -> list[Path]:
    """Export vector and raster artifacts while preserving the exact canvas size."""
    stem = Path(stem)
    stem.parent.mkdir(parents=True, exist_ok=True)
    outputs: list[Path] = []
    for raw_format in formats:
        fmt = raw_format.lower().lstrip(".")
        if fmt not in {"pdf", "svg", "png"}:
            raise ValueError(f"unsupported format: {raw_format}")
        output = stem.with_suffix(f".{fmt}")
        fig.savefig(
            output,
            format=fmt,
            dpi=dpi if fmt == "png" else None,
            transparent=transparent,
            facecolor="none" if transparent else "white",
            bbox_inches=None,
        )
        outputs.append(output)
    return outputs


def _smoke_figure(stem: Path) -> list[Path]:
    apply_ieee_style()
    x = np.linspace(0.0, 4.0, 180)
    fig, ax = plt.subplots(figsize=figure_size("single", aspect=0.62), constrained_layout=True)
    ax.plot(x, np.exp(-x), color=SEMANTIC["flow"], label="direct transport")
    ax.plot(
        x,
        np.exp(-0.55 * x),
        color=SEMANTIC["feedback"],
        linestyle="--",
        label="feedback retention",
    )
    ax.set(xlabel="Time", ylabel="Normalized perturbation", xlim=(0, 4), ylim=(0, 1.03))
    ax.legend(frameon=False)
    ax.text(0.02, 0.06, "color + line-style redundancy", transform=ax.transAxes, color=SEMANTIC["muted"])
    outputs = export_figure(fig, stem, dpi=400)
    plt.close(fig)
    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--smoke-output", type=Path, help="Output stem for a self-test figure")
    args = parser.parse_args()
    if args.smoke_output is None:
        parser.print_help()
        return 0
    for path in _smoke_figure(args.smoke_output):
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
