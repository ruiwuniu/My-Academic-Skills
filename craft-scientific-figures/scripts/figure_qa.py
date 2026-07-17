"""Run conservative mechanical QA on PDF/SVG/PNG scientific-figure exports."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET


def _result(name: str, passed: bool, detail: str) -> dict[str, object]:
    return {"check": name, "passed": passed, "detail": detail}


def check_pdf(path: Path, width: float | None, height: float | None, tolerance: float) -> list[dict[str, object]]:
    checks = [_result("pdf_exists", path.is_file() and path.stat().st_size > 0, str(path))]
    if not checks[-1]["passed"]:
        return checks
    try:
        from pypdf import PdfReader
        page = PdfReader(str(path)).pages[0]
        width_points = float(page.mediabox.width)
        height_points = float(page.mediabox.height)
    except ImportError:
        try:
            from PyPDF2 import PdfReader
            page = PdfReader(str(path)).pages[0]
            width_points = float(page.mediabox.width)
            height_points = float(page.mediabox.height)
        except ImportError:
            match = re.search(
                rb"/MediaBox\s*\[\s*[-+]?\d*\.?\d+\s+[-+]?\d*\.?\d+\s+([-+]?\d*\.?\d+)\s+([-+]?\d*\.?\d+)\s*\]",
                path.read_bytes(),
            )
            if match is None:
                checks.append(_result("pdf_dimensions", False, "Could not locate a PDF media box; install pypdf for broader PDF support"))
                return checks
            width_points, height_points = (float(value) for value in match.groups())
    actual_w = width_points / 72.0
    actual_h = height_points / 72.0
    passed = True
    if width is not None:
        passed &= abs(actual_w - width) <= tolerance
    if height is not None:
        passed &= abs(actual_h - height) <= tolerance
    checks.append(_result("pdf_dimensions", passed, f"{actual_w:.3f} x {actual_h:.3f} in"))
    return checks


def check_png(path: Path, width: float | None, height: float | None, min_dpi: float) -> list[dict[str, object]]:
    checks = [_result("png_exists", path.is_file() and path.stat().st_size > 0, str(path))]
    if not checks[-1]["passed"]:
        return checks
    try:
        from PIL import Image, ImageOps, ImageStat
    except ImportError:
        checks.append(_result("png_quality", False, "Install Pillow to inspect raster output"))
        return checks
    with Image.open(path) as image:
        px_w, px_h = image.size
        dpi_x = px_w / width if width else float(image.info.get("dpi", (0.0, 0.0))[0])
        dpi_y = px_h / height if height else float(image.info.get("dpi", (0.0, 0.0))[1])
        checks.append(_result("png_density", min(dpi_x, dpi_y) + 0.5 >= min_dpi, f"{px_w} x {px_h} px; approximately {dpi_x:.1f} x {dpi_y:.1f} dpi"))
        gray = ImageOps.grayscale(image.convert("RGB"))
        extrema = gray.getextrema()
        stddev = float(ImageStat.Stat(gray).stddev[0])
        checks.append(_result("grayscale_range", extrema[1] - extrema[0] >= 80 and stddev >= 8.0, f"range={extrema}; standard deviation={stddev:.2f}"))
    return checks


def check_svg(path: Path) -> list[dict[str, object]]:
    checks = [_result("svg_exists", path.is_file() and path.stat().st_size > 0, str(path))]
    if not checks[-1]["passed"]:
        return checks
    try:
        root = ET.parse(path).getroot()
        view_box = root.attrib.get("viewBox", "")
        checks.append(_result("svg_parse", bool(view_box), f"viewBox={view_box or 'missing'}"))
    except ET.ParseError as exc:
        checks.append(_result("svg_parse", False, str(exc)))
    return checks


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stem", required=True, type=Path, help="Common output stem without an extension")
    parser.add_argument("--expected-width-in", type=float)
    parser.add_argument("--expected-height-in", type=float)
    parser.add_argument("--size-tolerance-in", type=float, default=0.03)
    parser.add_argument("--min-dpi", type=float, default=300.0)
    parser.add_argument("--json-output", type=Path)
    args = parser.parse_args()

    stem = args.stem.with_suffix("")
    checks: list[dict[str, object]] = []
    checks.extend(check_pdf(stem.with_suffix(".pdf"), args.expected_width_in, args.expected_height_in, args.size_tolerance_in))
    checks.extend(check_svg(stem.with_suffix(".svg")))
    checks.extend(check_png(stem.with_suffix(".png"), args.expected_width_in, args.expected_height_in, args.min_dpi))
    report = {
        "stem": str(stem),
        "passed": all(bool(item["passed"]) for item in checks),
        "checks": checks,
        "manual_checks_required": [
            "scientific values and topology",
            "arrow direction and SCC membership",
            "text overlap and clipping at final size",
            "caption and symbol consistency",
            "grayscale semantic readability",
        ],
    }
    encoded = json.dumps(report, indent=2, ensure_ascii=False)
    print(encoded)
    if args.json_output:
        args.json_output.parent.mkdir(parents=True, exist_ok=True)
        args.json_output.write_text(encoded + "\n", encoding="utf-8")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
