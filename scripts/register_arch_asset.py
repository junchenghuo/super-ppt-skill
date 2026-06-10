#!/usr/bin/env python3
"""Register an architecture diagram HTML file as a SuperPPT deck asset."""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Register architecture diagram asset manifest entry.")
    parser.add_argument("diagram", help="Architecture diagram HTML file")
    parser.add_argument("--manifest", required=True, help="Manifest JSON output path")
    parser.add_argument("--mode", choices=["native-blueprint", "embedded-image"], default="native-blueprint")
    parser.add_argument("--note", default="", help="Optional note")
    args = parser.parse_args()

    diagram = Path(args.diagram).expanduser().resolve()
    manifest = Path(args.manifest).expanduser().resolve()
    if not diagram.exists():
        raise SystemExit(f"Diagram not found: {diagram}")

    data = {"assets": []}
    if manifest.exists():
        data = json.loads(manifest.read_text(encoding="utf-8"))
        data.setdefault("assets", [])

    entry = {
        "type": "architecture-diagram",
        "path": str(diagram),
        "mode": args.mode,
        "note": args.note,
        "registered_at": datetime.now(timezone.utc).isoformat(),
    }
    data["assets"].append(entry)

    manifest.parent.mkdir(parents=True, exist_ok=True)
    manifest.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(manifest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
