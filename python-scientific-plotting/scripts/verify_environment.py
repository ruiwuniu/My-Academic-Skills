#!/usr/bin/env python3
"""Check scientific plotting dependencies and optionally render a PNG smoke test."""

from __future__ import annotations

import argparse
import importlib
import sys
import tempfile
from pathlib import Path


MODULES = {
    "matplotlib": "matplotlib",
    "seaborn": "seaborn",
    "plotly": "plotly",
    "cartopy": "cartopy",
    "basemap": "mpl_toolkits.basemap",
    "pyvista": "pyvista",
}


def check_modules() -> bool:
    """Import each required module and print its version."""
    success = True
    for label, module_name in MODULES.items():
        try:
            module = importlib.import_module(module_name)
        except Exception as exc:
            print(f"{label}: FAILED ({exc})")
            success = False
            continue
        version = getattr(module, "__version__", "version unavailable")
        print(f"{label}: {version}")
    return success


def render_smoke_test() -> None:
    """Save a small raster plot without needing a display server."""
    import matplotlib

    matplotlib.use("Agg", force=True)
    import matplotlib.pyplot as plt

    with tempfile.TemporaryDirectory() as temp_dir:
        output = Path(temp_dir) / "matplotlib-smoke.png"
        fig, ax = plt.subplots(figsize=(2, 1.5), constrained_layout=True)
        ax.plot([0, 1], [0, 1], color="#0072B2")
        ax.set(xlabel="x", ylabel="y")
        fig.savefig(output, dpi=100)
        plt.close(fig)
        if not output.exists() or output.stat().st_size == 0:
            raise RuntimeError("Matplotlib did not produce a non-empty PNG.")
    print("matplotlib render smoke test: passed")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verify core scientific plotting packages."
    )
    parser.add_argument(
        "--render-smoke",
        action="store_true",
        help="also create a temporary headless Matplotlib PNG",
    )
    args = parser.parse_args()

    installed = check_modules()
    if installed and args.render_smoke:
        try:
            render_smoke_test()
        except Exception as exc:
            print(f"matplotlib render smoke test: FAILED ({exc})")
            return 1
    return 0 if installed else 1


if __name__ == "__main__":
    sys.exit(main())
