#!/usr/bin/env python3
"""Basic PPTX validation for SuperPPT outputs."""

from __future__ import annotations

import argparse
import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET


NS = {"a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
PLACEHOLDER_RE = re.compile(r"\b(TBD|TODO|lorem|ipsum|xxxx)\b", re.IGNORECASE)


def extract_text(xml: str) -> str:
    root = ET.fromstring(xml)
    return " ".join(t.text or "" for t in root.findall(".//a:t", NS)).strip()


def validate(path: Path) -> list[str]:
    issues: list[str] = []
    with zipfile.ZipFile(path) as zf:
        names = zf.namelist()
        slides = sorted(n for n in names if re.match(r"ppt/slides/slide\d+\.xml$", n))
        if not slides:
            issues.append("no slides found")

        for idx, slide in enumerate(slides, start=1):
            xml = zf.read(slide).decode("utf-8", errors="ignore")
            text = extract_text(xml)
            shape_count = xml.count("<p:sp") + xml.count("<p:cxnSp") + xml.count("<p:pic")
            if not text:
                issues.append(f"slide {idx}: no text")
            if PLACEHOLDER_RE.search(text):
                issues.append(f"slide {idx}: placeholder text detected")
            if shape_count < 2:
                issues.append(f"slide {idx}: very low shape count ({shape_count})")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate PPTX file.")
    parser.add_argument("pptx")
    args = parser.parse_args()
    path = Path(args.pptx).expanduser().resolve()
    if not path.exists():
        raise SystemExit(f"File not found: {path}")
    issues = validate(path)
    if issues:
        print("FAIL")
        for issue in issues:
            print(f"- {issue}")
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
