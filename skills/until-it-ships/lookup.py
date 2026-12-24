#!/usr/bin/env python3
"""Search the until-it-ships index for a known issue and its community fixes."""
import argparse
import json
import re
import sys
import urllib.request

URL = "https://raw.githubusercontent.com/TanbirRamim/until-it-ships/main/data/lookup.json"


def load(path):
    if path:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    req = urllib.request.Request(URL, headers={"User-Agent": "until-it-ships-skill"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def words(text):
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def score(query, title, extra=""):
    q = words(query)
    if not q:
        return 0
    t, e = words(title), words(extra)
    hits = sum(2 for w in q if w in t) + sum(1 for w in q if w not in t and w in e)
    prefix = sum(1 for w in q if w not in t and any(x.startswith(w) for x in t if len(w) >= 4))
    return (hits + prefix) / (2 * len(q))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("query", help="a few words describing the problem")
    ap.add_argument("--agent", help="claude-code, codex, gemini-cli, opencode or copilot-cli")
    ap.add_argument("--file", help="read a local lookup.json instead of downloading it")
    ap.add_argument("-n", type=int, default=5, help="how many matches to show")
    args = ap.parse_args(argv)

    data = load(args.file)
    found = []
    for a in data["agents"]:
        if args.agent and a["id"] != args.agent:
            continue
        for status, key in (("open", "issues"), ("shipped", "shipped"), ("declined", "declined")):
            for i in a.get(key, []):
                extra = " ".join(i.get("labels", []) + [f["name"] + " " + (f["description"] or "") for f in i.get("fixes", [])])
                s = score(args.query, i["title"], extra)
                if s >= 0.34:
                    found.append((s, i["upvotes"], a, status, i))
    found.sort(key=lambda x: (-x[0], -x[1]))
    if not found:
        print(f"No known issue matches {args.query!r} (index from {data['generated_at'][:10]}).")
        return 1
    print(f"index updated {data['generated_at'][:10]}; community fixes are not tested or endorsed\n")
    for s, up, a, status, i in found[: args.n]:
        when = f" on {i['closed_at'][:10]}" if i.get("closed_at") else ""
        label = {"open": "OPEN", "shipped": "SHIPPED" + when, "declined": "DECLINED (not planned)" + when}[status]
        print(f"[{a['name']}] {i['title']}")
        print(f"  {label} · {up} votes · {i['url']}")
        fixes = [f for f in i.get("fixes", []) if not f.get("wide_promo")]
        for f in fixes[:5]:
            stars = "gist" if f["stars"] is None else f"{f['stars']} stars"
            who = ", posted by its author" if f.get("by_author") else ""
            pushed = f", last commit {f['pushed_at'][:10]}" if f.get("pushed_at") else ""
            print(f"  fix: {f['key']} ({stars}{pushed}{who}) {f['url']}")
            if f.get("description"):
                print(f"       {f['description'][:140]}")
        if status == "open" and not fixes:
            print("  no community fix linked yet")
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
