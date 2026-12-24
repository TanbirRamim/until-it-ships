"""A small GitHub REST client: stdlib only, retries, rate-limit aware."""
from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.github.com"
UA = "until-it-ships (+https://github.com/TanbirRamim/until-it-ships)"


class GitHubError(RuntimeError):
    pass


class GitHub:
    def __init__(self, token: str | None = None, max_wait: int = 900):
        self.token = token or os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
        self.max_wait = max_wait
        self.calls = 0

    def _request(self, url: str) -> tuple[object, dict]:
        headers = {
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": UA,
        }
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        for attempt in range(6):
            req = urllib.request.Request(url, headers=headers)
            try:
                self.calls += 1
                with urllib.request.urlopen(req, timeout=60) as resp:
                    body = resp.read()
                    return (json.loads(body) if body else None), dict(resp.headers)
            except urllib.error.HTTPError as e:
                hdrs = dict(e.headers or {})
                if e.code == 404:
                    return None, hdrs
                if e.code in (403, 429) and (
                    hdrs.get("X-RateLimit-Remaining") == "0" or "Retry-After" in hdrs
                ):
                    wait = int(hdrs.get("Retry-After") or 0)
                    if not wait and hdrs.get("X-RateLimit-Reset"):
                        wait = max(1, int(hdrs["X-RateLimit-Reset"]) - int(time.time()) + 2)
                    wait = wait or 30
                    if wait > self.max_wait:
                        raise GitHubError(f"rate limited for {wait}s on {url}") from e
                    print(f"  rate limited, waiting {wait}s", file=sys.stderr)
                    time.sleep(wait)
                    continue
                if e.code >= 500 or e.code == 403:
                    time.sleep(2 ** attempt)
                    continue
                raise GitHubError(f"HTTP {e.code} on {url}: {e.read()[:300]!r}") from e
            except (urllib.error.URLError, TimeoutError, ConnectionError):
                time.sleep(2 ** attempt)
        raise GitHubError(f"giving up on {url}")

    def get(self, path: str, **params) -> object:
        url = path if path.startswith("http") else API + path
        if params:
            url += ("&" if "?" in url else "?") + urllib.parse.urlencode(params)
        data, _ = self._request(url)
        return data

    def paginate(self, path: str, max_pages: int = 20, **params) -> list:
        params.setdefault("per_page", 100)
        out: list = []
        for page in range(1, max_pages + 1):
            data = self.get(path, page=page, **params)
            if not data:
                break
            out.extend(data)
            if len(data) < params["per_page"]:
                break
        return out

    def search_issues(self, query: str, sort: str = "reactions-+1", per_page: int = 30) -> list[dict]:
        data = self.get("/search/issues", q=query, sort=sort, order="desc", per_page=per_page)
        # The search API allows 30 requests a minute; stay well under it.
        time.sleep(2.2)
        return (data or {}).get("items", [])
