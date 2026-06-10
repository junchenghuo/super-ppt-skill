#!/usr/bin/env python3
"""Print slide text and rough shape counts from a PPTX."""

from __future__ import annotations

import argparse
import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}


def slide_num(name: str) -> int:
    return int(re.search(r"slide(\d+)\.xml$", name).group(1))


def extract_text(xml: str) -> str:
    root = ET.fromstring(xml)
    return " ".join(t.text or "" for t in root.findall(".//a:t", NS)).strip()


def main() -> int:
    parser = argparse.ArgumentParser(description="Print PPTX quick outline.")
    parser.add_argument("pptx")
    args = parser.parse_args()
    path = Path(args.pptx).expanduser().resolve()
    if not path.exists():
        raise SystemExit(f"File not found: {path}")

    with zipfile.ZipFile(path) as zf:
        slides = sorted(
            [n for n in zf.namelist() if re.match(r"ppt/slides/slide\d+\.xml$", n)],
            key=slide_num,
        )
        for name in slides:
            xml = zf.read(name).decode("utf-8", errors="ignore")
            text = extract_text(xml)
            shape_count = xml.count("<p:sp") + xml.count("<p:cxnSp") + xml.count("<p:pic")
            print(f"slide {slide_num(name)}: shapes={shape_count} text={text[:140]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
