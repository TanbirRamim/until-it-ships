import datetime as dt
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from uis.collect import collect, mentions_in_thread
from uis.render import BEGIN, END, render_markdown, render_site, render_svg, splice

ROOT = Path(__file__).resolve().parent.parent
NOW = dt.datetime(2026, 12, 24, tzinfo=dt.timezone.utc)


def issue(n, up, title="Copy from terminal adds indentation", comments=2, **kw):
    d = {"number": n, "title": title, "html_url": f"https://github.com/acme/agent/issues/{n}",
         "reactions": {"+1": up}, "comments": comments, "created_at": "2026-01-14T00:00:00Z",
         "updated_at": "2026-12-20T00:00:00Z", "closed_at": None, "state_reason": None,
         "labels": [{"name": "bug"}], "body": "", "user": {"login": "reporter"}}
    d.update(kw)
    return d


class FakeGitHub:
    """Answers the handful of endpoints collect() uses, from fixtures."""

    def __init__(self):
        self.calls = 0
        self.comments = {
            1: [
                {"body": "Disclosure: I built https://github.com/maker/cleancopy for this.",
                 "user": {"login": "maker"}, "created_at": "2026-12-01T00:00:00Z", "html_url": "c1"},
                {"body": "+1, also https://github.com/microsoft/vscode is where I see it",
                 "user": {"login": "someone"}, "created_at": "2026-12-02T00:00:00Z", "html_url": "c2"},
                {"body": "workaround: https://github.com/other/pastefix",
                 "user": {"login": "helper"}, "created_at": "2026-12-03T00:00:00Z", "html_url": "c3"},
                {"body": "> Disclosure: I built https://github.com/maker/cleancopy\nthanks!",
                 "user": {"login": "thanker"}, "created_at": "2026-12-04T00:00:00Z", "html_url": "c4"},
                {"body": "see https://github.com/acme/agent/issues/2", "user": {"login": "bot[bot]"},
                 "created_at": "2026-12-05T00:00:00Z", "html_url": "c5"},
            ],
        }
        self.repos = {
            "maker/cleancopy": {"name": "cleancopy", "full_name": "maker/cleancopy", "stargazers_count": 40,
                                "description": "Clean copies", "pushed_at": "2026-12-10T00:00:00Z",
                                "created_at": "2026-12-01T00:00:00Z", "archived": False, "fork": False,
                                "license": {"spdx_id": "MIT"}, "html_url": "https://github.com/maker/cleancopy"},
            "other/pastefix": {"name": "pastefix", "full_name": "other/pastefix", "stargazers_count": 3,
                               "description": "", "pushed_at": "2026-12-11T00:00:00Z",
                               "created_at": "2026-12-01T00:00:00Z", "archived": False, "fork": False,
                               "license": None, "html_url": "https://github.com/other/pastefix"},
            "microsoft/vscode": {"name": "vscode", "full_name": "microsoft/vscode", "stargazers_count": 180000,
                                 "description": "", "pushed_at": "2026-12-11T00:00:00Z",
                                 "created_at": "2015-01-01T00:00:00Z", "archived": False, "fork": False,
                                 "license": None, "html_url": "https://github.com/microsoft/vscode"},
        }

    def search_issues(self, q, sort="reactions-+1", per_page=30):
        self.calls += 1
        if "is:open" in q:
            return [issue(1, 312), issue(3, 10, title="too small")]
        if "reason:completed" in q:
            return [issue(4, 90, title="Shipped thing", state="closed", closed_at="2026-12-20T00:00:00Z",
                          state_reason="completed")]
        return []

    def paginate(self, path, max_pages=20, **params):
        self.calls += 1
        n = int(path.split("/issues/")[1].split("/")[0])
        return self.comments.get(n, [])

    def get(self, path, **params):
        self.calls += 1
        key = path.split("/repos/", 1)[1] if "/repos/" in path else None
        return self.repos.get(key)


SOURCES = {"top_n": 30, "min_upvotes": 25,
           "agents": [{"id": "claude-code", "name": "Claude Code", "repo": "acme/agent"}]}


class Collect(unittest.TestCase):
    def setUp(self):
        self.gh = FakeGitHub()
        self.cache = {}
        self.index = collect(self.gh, SOURCES, {"hide": [], "issues": {}}, self.cache, NOW)
        self.agent = self.index["agents"][0]

    def test_threshold_and_order(self):
        self.assertEqual([i["number"] for i in self.agent["issues"]], [1])

    def test_fixes_found_ranked_and_filtered(self):
        fixes = self.agent["issues"][0]["fixes"]
        self.assertEqual([f["key"] for f in fixes], ["maker/cleancopy", "other/pastefix"])
        self.assertTrue(fixes[0]["by_author"])
        self.assertFalse(fixes[1]["by_author"])
        # the quoted repeat did not add the thanker as a recommender
        self.assertEqual(fixes[0]["recommenders"], ["maker"])

    def test_big_generic_repo_dropped(self):
        keys = [f["key"] for f in self.agent["issues"][0]["fixes"]]
        self.assertNotIn("microsoft/vscode", keys)

    def test_shipped(self):
        self.assertEqual([i["number"] for i in self.agent["shipped"]], [4])

    def test_cache_skips_unchanged_threads(self):
        before = self.gh.calls
        collect(self.gh, SOURCES, {"hide": [], "issues": {}}, self.cache, NOW)
        # 3 searches, no comment pages, no repo lookups (same day)
        self.assertEqual(self.gh.calls - before, 3)

    def test_curation_hides_and_pins(self):
        cur = {"hide": ["other/pastefix"],
               "issues": {"acme/agent#1": {"pin": ["microsoft/vscode"], "note": "context"}}}
        idx = collect(FakeGitHub(), SOURCES, cur, {}, NOW)
        i = idx["agents"][0]["issues"][0]
        self.assertEqual([f["key"] for f in i["fixes"]], ["microsoft/vscode", "maker/cleancopy"])
        self.assertTrue(i["fixes"][0]["curated"])
        self.assertEqual(i["note"], "context")


class Render(unittest.TestCase):
    def setUp(self):
        self.index = collect(FakeGitHub(), SOURCES, {"hide": [], "issues": {}}, {}, NOW)

    def test_markdown_has_rows_and_sections(self):
        md = render_markdown(self.index)
        self.assertIn("| 312 | [Copy from terminal adds indentation]", md)
        self.assertIn("[cleancopy](https://github.com/maker/cleancopy) ★40", md)
        self.assertIn("Shipped recently", md)
        self.assertIn("Tracking **1** open issues", md)

    def test_markdown_escapes_pipes_and_brackets(self):
        self.index["agents"][0]["issues"][0]["title"] = "a | b [c] <script>"
        md = render_markdown(self.index)
        self.assertIn("a \\| b \\[c\\] script", md)

    def test_vendor_only_issue_is_not_a_build_target(self):
        cur = {"hide": ["maker/cleancopy", "other/pastefix"], "issues": {"acme/agent#1": {"vendor_only": True}}}
        idx = collect(FakeGitHub(), SOURCES, cur, {}, NOW)
        md = render_markdown(idx)
        self.assertIn("_only the vendor can fix this_", md)
        self.assertNotIn("Wanted, with no fix yet", md)

    def test_chinese(self):
        self.assertIn("呼声最高的未解决问题", render_markdown(self.index, "zh"))

    def test_splice_is_idempotent(self):
        readme = f"head\n{BEGIN}\nold\n{END}\ntail\n"
        once = splice(readme, "new\n")
        self.assertEqual(splice(once, "new\n"), once)
        self.assertIn("head", once)
        self.assertIn("tail", once)
        self.assertNotIn("old", once)

    def test_svg_is_wellformed(self):
        import xml.etree.ElementTree as ET
        ET.fromstring(render_svg(self.index))

    def test_feed_is_wellformed_atom(self):
        import xml.etree.ElementTree as ET
        from uis.render import render_feed
        root = ET.fromstring(render_feed(self.index))
        entries = root.findall("{http://www.w3.org/2005/Atom}entry")
        self.assertEqual(len(entries), 1)
        self.assertIn("Shipped thing", entries[0].find("{http://www.w3.org/2005/Atom}title").text)

    def test_site_embeds_json_safely(self):
        self.index["agents"][0]["issues"][0]["title"] = "</script><b>x"
        out = render_site('<script id="data" type="application/json">/*__DATA__*/null</script>', self.index)
        self.assertNotIn("</script><b>", out)
        payload = out.split(">", 1)[1].rsplit("</script>", 1)[0]
        self.assertEqual(json.loads(payload)["agents"][0]["issues"][0]["title"], "</script><b>x")


class Lookup(unittest.TestCase):
    def test_skill_script_finds_issue(self):
        from uis.render import compact_index
        index = collect(FakeGitHub(), SOURCES, {"hide": [], "issues": {}}, {}, NOW)
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
            json.dump(compact_index(index), f)
        script = ROOT / "skills" / "until-it-ships" / "lookup.py"
        out = subprocess.run([sys.executable, str(script), "--file", f.name, "copy indentation"],
                             capture_output=True, text=True)
        self.assertEqual(out.returncode, 0, out.stderr)
        self.assertIn("OPEN · 312 votes", out.stdout)
        self.assertIn("maker/cleancopy", out.stdout)
        miss = subprocess.run([sys.executable, str(script), "--file", f.name, "quantum teleport"],
                              capture_output=True, text=True)
        self.assertEqual(miss.returncode, 1)


if __name__ == "__main__":
    unittest.main()
