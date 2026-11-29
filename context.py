#!/usr/bin/env python3
"""Print the current [位置] / [天气] lines (or the snapshot as JSON) for any bot to paste into its prompt.

  python3 context.py            # [位置] …\n[天气] …   (empty output when location is switched off)
  python3 context.py --json     # {"context": "...", "snapshot": {...}}  — the snapshot is the latest.json view
  python3 context.py --config /etc/hereabouts/config.json --latest /var/lib/hereabouts/latest.json

The formatting lives in integrations/hermes-plugin/hereabouts_location/__init__.py (no Hermes needed to import it).
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FORMATTER = ROOT / "integrations" / "hermes-plugin" / "hereabouts_location" / "__init__.py"


def load_formatter(config: Path | None = None, latest: Path | None = None, places: Path | None = None):
    spec = importlib.util.spec_from_file_location("hereabouts_formatter", FORMATTER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if config:
        mod.CONFIG = Path(config)
    if latest:
        mod.LATEST = Path(latest)
    if places:
        mod.PLACES = Path(places)
    return mod


def build(mod, now: float | None = None) -> dict:
    """{"context": "<lines>", "snapshot": <latest.json view or None>}; context is "" when location is off."""
    now = time.time() if now is None else now
    snapshot = mod.current(mod._load(mod.CONFIG), mod._load(mod.LATEST))
    parts = [mod.format_location(snapshot, now, mod.load_places()), mod.format_weather(snapshot, now)]
    return {"context": "\n".join(p for p in parts if p), "snapshot": snapshot or None}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--config"); ap.add_argument("--latest"); ap.add_argument("--places")
    a = ap.parse_args(argv)
    mod = load_formatter(a.config, a.latest, a.places)
    out = build(mod)
    if a.json:
        print(json.dumps(out, ensure_ascii=False))
    elif out["context"]:
        print(out["context"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
