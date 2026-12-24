"""Collect the most-upvoted open issues and the community fixes linked in them."""
from __future__ import annotations

import datetime as dt
import sys

from .github import GitHub
from .links import extract_mentions, reads_like_recommendation, strip_quotes

# Repos with this many stars are general-purpose projects (editors, shells,
# frameworks) that people mention in passing. They only count as a fix when
# their own author recommends them in the thread, or when curated.
BIG_PROJECT_STARS = 40_000
# A repo whose author links it from this many different tracked issues is
# being promoted broadly; it stays in the data but is not shown in the README.
WIDE_PROMO_ISSUES = 6
META_TTL_DAYS = 1


def _date(s: str | None) -> dt.datetime | None:
    if not s:
        return None
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def _issue_record(item: dict) -> dict:
    return {
        "number": item["number"],
        "title": item["title"].strip(),
        "url": item["html_url"],
        "upvotes": (item.get("reactions") or {}).get("+1", 0),
        "comments": item.get("comments", 0),
        "created_at": item["created_at"],
        "updated_at": item["updated_at"],
        "closed_at": item.get("closed_at"),
        "state_reason": item.get("state_reason"),
        "labels": [l["name"] for l in item.get("labels", []) if isinstance(l, dict)],
    }


def mentions_in_thread(issue: dict, comments: list[dict], exclude_owners: set[str]) -> list[dict]:
    """Every recommended repo or gist in an issue body and its comments."""
    found: dict[str, dict] = {}
    posts = [{
        "body": issue.get("body") or "",
        "user": (issue.get("user") or {}).get("login", ""),
        "created_at": issue.get("created_at"),
        "html_url": issue.get("html_url"),
    }] + comments
    for post in posts:
        login = ((post.get("user") or {}).get("login") if isinstance(post.get("user"), dict) else post.get("user")) or ""
        if login.endswith("[bot]"):
            continue
        body = strip_quotes(post.get("body") or "")
        for m in extract_mentions(body, exclude_owners):
            by_author = login.lower() == m.owner.lower()
            if not (by_author or reads_like_recommendation(body)):
                continue
            rec = found.setdefault(m.key.lower(), {
                "key": m.key, "kind": m.kind, "url": m.url, "owner": m.owner,
                "first_by": login, "first_at": post.get("created_at"),
                "comment_url": post.get("html_url"), "by_author": False,
                "recommenders": [],
            })
            rec["by_author"] = rec["by_author"] or by_author
            if login and login not in rec["recommenders"]:
                rec["recommenders"].append(login)
    return list(found.values())


def fetch_meta(gh: GitHub, key: str, kind: str, cache: dict, today: str) -> dict | None:
    hit = cache.get(key)
    if hit is not None and hit.get("_fetched") == today:
        return hit.get("meta")
    if kind == "gist":
        g = gh.get(f"/gists/{key.split(':', 1)[1]}")
        meta = None if not g else {
            "name": (g.get("description") or "gist").strip()[:80] or "gist",
            "description": (g.get("description") or "").strip(),
            "stars": None, "pushed_at": g.get("updated_at"), "created_at": g.get("created_at"),
            "archived": False, "fork": False, "license": None, "language": None,
            "html_url": g.get("html_url"),
        }
    else:
        r = gh.get(f"/repos/{key}")
        meta = None if not r else {
            "name": r["name"], "full_name": r["full_name"],
            "description": (r.get("description") or "").strip(),
            "stars": r.get("stargazers_count", 0), "pushed_at": r.get("pushed_at"),
            "created_at": r.get("created_at"), "archived": r.get("archived", False),
            "fork": r.get("fork", False),
            "license": ((r.get("license") or {}).get("spdx_id") if r.get("license") else None),
            "language": r.get("language"), "html_url": r.get("html_url"),
            "topics": r.get("topics", [])[:8],
        }
    cache[key] = {"_fetched": today, "meta": meta}
    return meta


def thread_mentions(gh: GitHub, repo: str, item: dict, cache: dict, exclude: set[str]) -> list[dict]:
    """Mentions for one issue, re-reading comments only when the thread changed."""
    ck = f"{repo}#{item['number']}"
    hit = cache.get(ck)
    if hit and hit.get("comments") == item.get("comments") and hit.get("updated_at") == item.get("updated_at"):
        return hit["mentions"]
    comments = gh.paginate(f"/repos/{repo}/issues/{item['number']}/comments", max_pages=30) if item.get("comments") else []
    mentions = mentions_in_thread(item, comments, exclude)
    cache[ck] = {"comments": item.get("comments"), "updated_at": item.get("updated_at"), "mentions": mentions}
    return mentions


def collect(gh: GitHub, sources: dict, curated: dict, cache: dict, now: dt.datetime | None = None) -> dict:
    now = now or dt.datetime.now(dt.timezone.utc)
    today = now.date().isoformat()
    top_n = sources.get("top_n", 30)
    default_min = sources.get("min_upvotes", 25)
    threads = cache.setdefault("threads", {})
    metas = cache.setdefault("repos", {})
    hidden_global = {k.lower() for k in curated.get("hide", [])}
    tracked = {a["repo"].lower() for a in sources["agents"]}

    agents_out = []
    for agent in sources["agents"]:
        repo = agent["repo"]
        owner = repo.split("/")[0]
        min_up = agent.get("min_upvotes", default_min)
        exclude = {owner} | set(curated.get("vendor_owners", []))
        print(f"{repo}: open issues", file=sys.stderr)
        items = [i for i in gh.search_issues(f"repo:{repo} is:issue is:open", per_page=min(100, top_n))
                 if "pull_request" not in i]
        issues = []
        for item in items:
            rec = _issue_record(item)
            if rec["upvotes"] < min_up:
                continue
            rec["mentions"] = thread_mentions(gh, repo, item, threads, exclude)
            issues.append(rec)

        since = (now - dt.timedelta(days=sources.get("shipped_window_days", 45))).date().isoformat()
        shipped = [_issue_record(i) for i in gh.search_issues(
            f"repo:{repo} is:issue is:closed reason:completed closed:>={since}", per_page=20)]
        shipped = [s for s in shipped if s["upvotes"] >= min_up]

        since_d = (now - dt.timedelta(days=sources.get("declined_window_days", 120))).date().isoformat()
        declined_items = gh.search_issues(
            f'repo:{repo} is:issue is:closed reason:"not planned" closed:>={since_d}', per_page=15)
        declined = []
        for item in declined_items:
            rec = _issue_record(item)
            if rec["upvotes"] < min_up:
                continue
            rec["mentions"] = thread_mentions(gh, repo, item, threads, exclude)
            declined.append(rec)

        agents_out.append({**agent, "issues": issues, "shipped": shipped, "declined": declined})

    # Resolve every mentioned repo once, then attach the ones that qualify.
    promo: dict[str, set[str]] = {}
    for a in agents_out:
        for iss in a["issues"] + a["declined"]:
            for m in iss["mentions"]:
                if m["by_author"]:
                    promo.setdefault(m["key"].lower(), set()).add(f"{a['repo']}#{iss['number']}")

    for a in agents_out:
        for iss in a["issues"] + a["declined"]:
            ikey = f"{a['repo']}#{iss['number']}"
            cur = curated.get("issues", {}).get(ikey, {})
            hide = hidden_global | {k.lower() for k in cur.get("hide", [])}
            pins = [p for p in cur.get("pin", [])]
            mentions = list(iss.pop("mentions"))
            known = {m["key"].lower() for m in mentions}
            for p in pins:
                if p.lower() not in known:
                    mentions.append({"key": p, "kind": "gist" if p.startswith("gist:") else "repo",
                                     "url": f"https://github.com/{p}", "owner": p.split("/")[0],
                                     "first_by": None, "first_at": None, "comment_url": None,
                                     "by_author": False, "recommenders": []})
            fixes = []
            seen_full: set[str] = set()
            for m in mentions:
                k = m["key"].lower()
                if k in hide or k in tracked:
                    continue
                meta = fetch_meta(gh, m["key"], m["kind"], metas, today)
                if not meta:
                    continue
                if meta.get("full_name") and meta["full_name"].lower() in tracked:
                    continue
                full = (meta.get("full_name") or m["key"]).lower()
                if full in seen_full or full in hide:
                    continue
                seen_full.add(full)
                pinned = any(p.lower() in (k, full) for p in pins)
                big = (meta.get("stars") or 0) >= BIG_PROJECT_STARS
                if big and not (m["by_author"] or pinned):
                    continue
                fixes.append({
                    "key": meta.get("full_name") or m["key"], "kind": m["kind"],
                    "url": meta.get("html_url") or m["url"], "name": meta["name"],
                    "description": meta["description"], "stars": meta["stars"],
                    "pushed_at": meta["pushed_at"], "created_at": meta["created_at"],
                    "archived": meta["archived"], "fork": meta["fork"],
                    "license": meta["license"], "language": meta.get("language"),
                    "by_author": m["by_author"], "recommenders": m["recommenders"],
                    "comment_url": m["comment_url"], "first_at": m["first_at"],
                    "curated": pinned,
                    "wide_promo": len(promo.get(k, ())) >= WIDE_PROMO_ISSUES,
                })
            fixes.sort(key=lambda f: (not f["curated"], f["archived"], -(f["stars"] or 0)))
            iss["fixes"] = fixes
            iss["note"] = cur.get("note")
            iss["vendor_only"] = bool(cur.get("vendor_only"))

    return {
        "generated_at": now.replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "min_upvotes": default_min,
        "shipped_window_days": sources.get("shipped_window_days", 45),
        "declined_window_days": sources.get("declined_window_days", 120),
        "agents": agents_out,
    }
