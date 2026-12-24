#!/usr/bin/env python3
"""Refresh the index from GitHub and regenerate README, chart, site and JSON.

    python scripts/build.py            # fetch + render (needs GITHUB_TOKEN)
    python scripts/build.py --render   # re-render from data/index.json only
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from uis.collect import collect  # noqa: E402
from uis.github import GitHub  # noqa: E402
from uis.render import write_all  # noqa: E402


def load(path: Path, default):
    try:
        return json.loads(path.read_text())
    except FileNotFoundError:
        return default


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--render", action="store_true", help="skip fetching; render from data/index.json")
    args = ap.parse_args(argv)

    data = ROOT / "data"
    if not args.render:
        gh = GitHub()
        if not gh.token:
            print("GITHUB_TOKEN (or GH_TOKEN) is required to fetch", file=sys.stderr)
            return 2
        cache = load(data / "cache.json", {})
        index = collect(gh, load(data / "sources.json", {}), load(data / "curated.json", {}), cache)
        (data / "cache.json").write_text(json.dumps(cache, indent=1, sort_keys=True) + "\n")
        (data / "index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1) + "\n")
        print(f"fetched with {gh.calls} API calls", file=sys.stderr)
    index = load(data / "index.json", None)
    if index is None:
        print("data/index.json is missing; run without --render first", file=sys.stderr)
        return 2
    write_all(ROOT, index)
    print("rendered README.md, README.zh-CN.md, assets/top.svg, docs/index.html, data/lookup.json", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
