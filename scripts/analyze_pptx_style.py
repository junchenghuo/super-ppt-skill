#!/usr/bin/env python3
"""Lightweight PPTX style analyzer for SuperPPT."""

from __future__ import annotations

import argparse
import collections
import re
import zipfile
from pathlib import Path


COLOR_RE = re.compile(r'<a:srgbClr val="([0-9A-Fa-f]{6})"')
FONT_RE = re.compile(r'typeface="([^"]+)"')
SHAPE_RE = re.compile(r'<a:prstGeom prst="([^"]+)"')


def analyze(path: Path) -> dict[str, object]:
    with zipfile.ZipFile(path) as zf:
        names = zf.namelist()
        slide_files = sorted(n for n in names if re.match(r"ppt/slides/slide\d+\.xml$", n))
        media_files = [n for n in names if n.startswith("ppt/media/")]
        colors: collections.Counter[str] = collections.Counter()
        fonts: collections.Counter[str] = collections.Counter()
        shapes: collections.Counter[str] = collections.Counter()

        for slide in slide_files:
            xml = zf.read(slide).decode("utf-8", errors="ignore")
            colors.update(c.upper() for c in COLOR_RE.findall(xml))
            fonts.update(FONT_RE.findall(xml))
            shapes.update(SHAPE_RE.findall(xml))

    return {
        "slides": len(slide_files),
        "media_files": len(media_files),
        "colors": colors.most_common(12),
        "fonts": fonts.most_common(12),
        "shapes": shapes.most_common(12),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze PPTX style hints.")
    parser.add_argument("pptx")
    args = parser.parse_args()
    path = Path(args.pptx).expanduser().resolve()
    if not path.exists():
        raise SystemExit(f"File not found: {path}")
    result = analyze(path)
    for key, value in result.items():
        print(f"{key}: {value}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
