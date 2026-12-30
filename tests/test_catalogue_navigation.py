"""Validate the README navigation view without external services."""
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


def section(text, title):
    return text.split("## " + title + "\n", 1)[1].split("\n## ", 1)[0]


def anchors(text):
    result = set(re.findall(r'<a id="([^"]+)"></a>', text))
    for title in re.findall(r"^#{1,6} (.+)$", text, re.M):
        slug = re.sub(r"[^\w\s-]", "", title.lower()).replace(" ", "-")
        result.add(slug)
    return result


class CatalogueNavigationTests(unittest.TestCase):
    def test_local_source_targets(self):
        readme = (ROOT / "README.md").read_text()
        body = section(readme, TITLE)
        links = re.findall(r"\[[^\]]+\]\(([^)]+)\)", body)
        self.assertGreaterEqual(len(links), MIN_LINKS)
        for link in links:
            with self.subTest(link=link):
                target = urlsplit(link)
                self.assertFalse(target.scheme or target.netloc)
                file = ROOT / unquote(target.path)
                self.assertTrue(file.is_file())
                if target.fragment:
                    self.assertIn(unquote(target.fragment), anchors(file.read_text()))


TITLE = 'Find captioning rules and production checks'
MIN_LINKS = 15


class CaptionCoverageTests(unittest.TestCase):
    def test_numbered_rule_groups_match_current_source(self):
        guide = (ROOT / "Closed_Caption_Subtitle_Guidelines.md").read_text()
        body = section((ROOT / "README.md").read_text(), TITLE)
        source_groups = {}
        for part in re.split(r"(?m)^## ", guide)[1:]:
            title = part.splitlines()[0]
            ids = [int(i) for i in re.findall(r"(?m)^### CCS (\d{3}) ", part)]
            if ids:
                slug = re.sub(r"[^\w\s-]", "", title.lower()).replace(" ", "-")
                source_groups[slug] = ids
        ranges = re.findall(r"\[CCS (\d{3})–(\d{3})\]\(Closed_Caption_Subtitle_Guidelines.md#([^)]*)\)", body)
        actual = {}
        for start, end, target in ranges:
            self.assertNotIn(target, actual)
            actual[target] = list(range(int(start), int(end) + 1))
        self.assertEqual(actual, source_groups)
        self.assertEqual(sorted(i for ids in actual.values() for i in ids), list(range(1, 34)))
