import hashlib
import json
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree


ROOT = Path(__file__).resolve().parents[1]
READMES = ("README.md", "README.en.md", "README.zh-CN.md")
MARKDOWN_TARGETS = re.compile(r"\]\(([^\s)]+)\)")
HTML_TARGETS = re.compile(r'\b(?:src|href)="([^"]+)"')


class RepositoryTests(unittest.TestCase):
    def test_original_images_match_sha256_manifest(self):
        manifest = ROOT / "tests" / "original-images.sha256"
        entries = [line.split("  ", 1) for line in manifest.read_text().splitlines()]
        self.assertEqual(len(entries), 33)
        for checksum, filename in entries:
            with self.subTest(image=filename):
                path = ROOT / filename
                self.assertTrue(path.is_file())
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), checksum)

    def test_readme_images_and_links_resolve_inside_repository(self):
        for name in READMES:
            readme = (ROOT / name).read_text(encoding="utf-8")
            targets = MARKDOWN_TARGETS.findall(readme) + HTML_TARGETS.findall(readme)
            local_targets = set()
            for target in targets:
                link = urlsplit(target)
                if link.scheme or link.netloc or not link.path:
                    continue
                path = (ROOT / unquote(link.path)).resolve()
                with self.subTest(readme=name, link=target):
                    self.assertTrue(path.is_relative_to(ROOT))
                    self.assertFalse(link.path.startswith("/"))
                    self.assertTrue(path.exists())
                    if path.suffix == ".svg":
                        svg = ElementTree.parse(path).getroot()
                        self.assertEqual(svg.tag, "{http://www.w3.org/2000/svg}svg")
                    local_targets.add(path.relative_to(ROOT).as_posix())
            self.assertTrue(set(READMES) - {name} <= local_targets)
            self.assertTrue(any(path.startswith("hasil/") for path in local_targets))

    def test_portfolio_languages_and_thumbnail(self):
        portfolio = json.loads((ROOT / "docs" / "portfolio.json").read_text(encoding="utf-8"))
        self.assertEqual(set(portfolio["locales"]), {"id", "en", "zh-CN"})
        self.assertTrue((ROOT / portfolio["thumbnail"]).is_file())
        for content in portfolio["locales"].values():
            self.assertTrue(all(content[key] for key in ("title", "summary", "description", "features")))
