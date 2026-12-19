#!/usr/bin/env python3
"""Tests for validate_skills.py.

Run from the repository root:
    python3 -m unittest discover -s tools
"""
import pathlib
import tempfile
import unittest
from unittest import mock

import validate_skills


class CheckReadmeLinksTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = pathlib.Path(self._tmp.name)

    def tearDown(self):
        self._tmp.cleanup()

    def write(self, name: str, text: str) -> pathlib.Path:
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def check(self, text: str) -> list:
        readme = self.write("README.md", text)
        with mock.patch.object(validate_skills, "ROOT", self.root):
            return validate_skills.check_readme_links(readme)

    def test_existing_relative_link_passes(self):
        self.write("docs/guide.md", "")
        self.assertEqual([], self.check("See [guide](docs/guide.md).\n"))

    def test_anchor_and_query_are_ignored(self):
        self.write("docs/guide.md", "")
        self.assertEqual([], self.check("[guide](docs/guide.md?page=2#setup)\n"))

    def test_external_and_anchor_links_are_skipped(self):
        text = "[site](https://example.com) [top](#top) [mail](mailto:a@b.c)\n"
        self.assertEqual([], self.check(text))

    def test_broken_relative_link_is_reported(self):
        self.assertEqual(
            ["README.md: broken link docs/missing.md"],
            self.check("See [guide](docs/missing.md).\n"),
        )

    def test_link_inside_code_block_is_ignored(self):
        self.assertEqual([], self.check("```md\n[guide](docs/missing.md)\n```\n"))


if __name__ == "__main__":
    unittest.main()
