"""Find the community tools people link to in issue threads.

A link counts as a candidate fix when it points at a GitHub repository (or a
gist) that is not the vendor's own, and the comment around it reads like a
recommendation: "I built", "workaround", "until this ships", a plugin, a hook,
and so on. Links to other issues, pull requests and commits are ignored.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

# First path segments on github.com that are site pages, not users.
RESERVED_OWNERS = {
    "about", "account", "apps", "codespaces", "collections", "contact",
    "customer-stories", "enterprise", "events", "explore", "features",
    "github-copilot", "issues", "login", "marketplace", "new", "notifications",
    "orgs", "pricing", "pulls", "readme", "search", "security", "settings",
    "site", "sponsors", "topics", "trending", "user-attachments", "users",
    "advisories", "join", "signup", "logout", "dashboard", "stars", "watching",
}

# Second-level paths that mean "this is a thread or a change", not a tool.
NON_TOOL_PATHS = {
    "issues", "pull", "pulls", "discussions", "commit", "commits", "compare",
    "actions", "pulse", "graphs", "network", "projects", "milestone",
    "milestones", "labels", "security", "community",
}

REPO_URL = re.compile(
    r"https?://(?:www\.)?github\.com/"
    r"(?P<owner>[A-Za-z0-9](?:[A-Za-z0-9-]{0,38}))/"
    r"(?P<repo>[A-Za-z0-9._-]{1,100})"
    r"(?P<rest>/[^\s)\]>\"'`]*)?",
)
GIST_URL = re.compile(
    r"https?://gist\.github\.com/(?P<owner>[A-Za-z0-9-]+)/(?P<id>[0-9a-f]{20,40})"
)

INTENT = re.compile(
    r"(?ix)"
    r"\b(?:i|we)\s*(?:'ve|\s+have)?\s+(?:just\s+)?"
    r"(?:built|made|wrote|written|created|published|released|shipped|put\s+together|threw\s+together|hacked)\b"
    r"|\bmy\s+(?:own\s+)?(?:tool|plugin|extension|script|mod|hook|fork|repo|cli|app|skill|package|wrapper|workaround|fix)\b"
    r"|\bdisclosure\b|\bi(?:'m|\s+am)\s+the\s+author\b"
    r"|\bwork-?arounds?\b|\bstop-?gap\b|\bin\s+the\s+meantime\b|\bmeanwhile\b"
    r"|\buntil\s+(?:this|it|native|official|upstream|they|anthropic|openai|google|github)\b"
    r"|\b(?:plugin|extension|hook|mod|script|wrapper|fork|skill|cli|tool|utility)\b"
)


@dataclass(frozen=True)
class Mention:
    kind: str          # "repo" or "gist"
    key: str           # "owner/repo" or "gist:<id>"
    url: str           # canonical URL
    owner: str


def _clean_repo(name: str) -> str:
    name = name.rstrip(".,;:!?")
    if name.endswith(".git"):
        name = name[:-4]
    return name


def extract_mentions(text: str, exclude_owners: set[str] | None = None) -> list[Mention]:
    """Return repo and gist mentions in `text`, de-duplicated, in order."""
    exclude = {o.lower() for o in (exclude_owners or set())}
    seen: set[str] = set()
    out: list[Mention] = []
    if not text:
        return out
    for m in REPO_URL.finditer(text):
        owner, repo, rest = m.group("owner"), _clean_repo(m.group("repo")), m.group("rest") or ""
        if owner.lower() in RESERVED_OWNERS or owner.lower() in exclude:
            continue
        if not repo or repo in {".", ".."}:
            continue
        seg = rest.strip("/").split("/", 1)[0].split("#", 1)[0].split("?", 1)[0].lower()
        if seg in NON_TOOL_PATHS:
            continue
        key = f"{owner}/{repo}"
        if key.lower() in seen:
            continue
        seen.add(key.lower())
        out.append(Mention("repo", key, f"https://github.com/{key}", owner))
    for m in GIST_URL.finditer(text):
        key = f"gist:{m.group('id')}"
        if key in seen or m.group("owner").lower() in exclude:
            continue
        seen.add(key)
        out.append(Mention("gist", key, f"https://gist.github.com/{m.group('owner')}/{m.group('id')}", m.group("owner")))
    return out


def reads_like_recommendation(text: str) -> bool:
    """True when the comment around a link sounds like it offers a fix."""
    return bool(INTENT.search(text or ""))


def strip_quotes(markdown: str) -> str:
    """Drop quoted lines (`> ...`) so a reply quoting someone else's link
    is not counted as a second recommendation by the replier."""
    return "\n".join(line for line in (markdown or "").splitlines() if not line.lstrip().startswith(">"))
