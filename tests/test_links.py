import unittest

from uis.links import extract_mentions, reads_like_recommendation, strip_quotes


class ExtractMentions(unittest.TestCase):
    def keys(self, text, exclude=None):
        return [m.key for m in extract_mentions(text, exclude)]

    def test_plain_and_markdown_links(self):
        text = ("I built [unwreck](https://github.com/ayushdoesdev/unwreck) and "
                "also see https://github.com/khalilmahcene/turnback.")
        self.assertEqual(self.keys(text), ["ayushdoesdev/unwreck", "khalilmahcene/turnback"])

    def test_dedupes_case_insensitively(self):
        text = "https://github.com/A/tool and https://github.com/a/TOOL/tree/main"
        self.assertEqual(len(self.keys(text)), 1)

    def test_ignores_issue_pr_commit_links(self):
        text = ("see https://github.com/foo/bar/issues/3 and https://github.com/foo/bar/pull/9 "
                "and https://github.com/foo/bar/commit/abc123")
        self.assertEqual(self.keys(text), [])

    def test_keeps_blob_and_tree_links(self):
        text = "script: https://github.com/foo/bar/blob/main/fix.sh"
        self.assertEqual(self.keys(text), ["foo/bar"])

    def test_ignores_site_pages_and_attachments(self):
        text = ("https://github.com/user-attachments/files/123/log.txt "
                "https://github.com/orgs/foo/discussions https://github.com/settings/tokens")
        self.assertEqual(self.keys(text), [])

    def test_excludes_vendor_owner(self):
        text = "https://github.com/anthropics/claude-code-action and https://github.com/me/tool"
        self.assertEqual(self.keys(text, {"anthropics"}), ["me/tool"])

    def test_strips_dot_git_and_trailing_punctuation(self):
        self.assertEqual(self.keys("clone https://github.com/me/tool.git."), ["me/tool"])

    def test_gists(self):
        ms = extract_mentions("workaround: https://gist.github.com/me/0123456789abcdef0123")
        self.assertEqual([(m.kind, m.key) for m in ms], [("gist", "gist:0123456789abcdef0123")])


class Intent(unittest.TestCase):
    def test_positive(self):
        for t in ["I built a small tool for this", "Disclosure: I wrote this one.",
                  "Here's a workaround until this ships", "my plugin fixes it",
                  "I've made a hook that does it", "In the meantime use this"]:
            self.assertTrue(reads_like_recommendation(t), t)

    def test_negative(self):
        for t in ["+1 same here", "This is still broken on 2.1.300", "Any update?"]:
            self.assertFalse(reads_like_recommendation(t), t)

    def test_strip_quotes(self):
        text = "> I built https://github.com/a/b\nthanks, works for me"
        self.assertEqual(extract_mentions(strip_quotes(text)), [])


if __name__ == "__main__":
    unittest.main()
