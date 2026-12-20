import pathlib
import tempfile
import unittest
from unittest import mock

import validate_skills


class CheckLinksTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = pathlib.Path(tmp.name)
        paths = mock.patch.multiple(validate_skills, ROOT=self.root, SKILLS=self.root / "skills")
        paths.start()
        self.addCleanup(paths.stop)

    def write(self, name: str, text: str) -> pathlib.Path:
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def test_existing_relative_link_passes(self):
        self.write("docs/user guide.md", "")
        self.write("README.md", 'See [guide](docs/user%20guide.md "Guide").\n')
        self.assertEqual([], validate_skills.check_links())

    def test_anchor_and_query_are_ignored(self):
        self.write("docs/guide.md", "")
        self.write("README.md", "[guide](docs/guide.md?page=2#setup) [filter](?query)\n")
        self.assertEqual([], validate_skills.check_links())

    def test_external_and_anchor_links_are_skipped(self):
        self.write(
            "README.md",
            "[site](https://example.com) [cdn](//example.com/icon.png) "
            "[top](#top) [mail](mailto:a@b.c)\n",
        )
        self.assertEqual([], validate_skills.check_links())

    def test_broken_relative_links_in_every_readme_are_reported_once(self):
        names = ["README.md", "README.es.md", "README.pt-BR.md", "docs/README.md"]
        for name in names:
            self.write(name, "[guide](missing.md?page=2#setup)\n")
        self.assertCountEqual(
            [f"{pathlib.Path(name)}: broken internal link missing.md?page=2#setup" for name in names],
            validate_skills.check_links(),
        )

    def test_fenced_examples_are_ignored_but_links_after_the_fence_are_checked(self):
        self.write(
            "README.md",
            "````md\n[example](missing.md)\n```\n[example](other.md)\n````\n"
            "  ~~~\n[example](missing.md)\n  ~~~\n[real](broken.md)\n",
        )
        self.assertEqual(
            ["README.md: broken internal link broken.md"],
            validate_skills.check_links(),
        )

    def test_docs_and_skills_resolve_relative_to_their_own_directory(self):
        self.write("docs/guide.md", "[source](../README.md#overview)\n")
        skill = self.write("skills/demo/SKILL.md", "[guide](../../docs/guide.md?v=1)\n")
        self.write("README.md", "")
        self.assertEqual([], validate_skills.check_links())
        self.write("skills/demo/SKILL.md", "[guide](guide.md)\n")
        self.assertEqual(
            [f"{skill.relative_to(self.root)}: broken internal link guide.md"],
            validate_skills.check_links(),
        )


if __name__ == "__main__":
    unittest.main()
