"""Check the catalog and evaluation inputs without running an agent."""

import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACK = ROOT / ".agents/skills"
ROUTER = PACK / "cribl" / "SKILL.md"


def local_links(page):
    for target in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
        path = target.split("#", 1)[0]
        if path and "://" not in path:
            yield (page.parent / path).resolve()


class SkillCatalogTest(unittest.TestCase):
    def test_readme_links_to_every_skill(self):
        links = set(local_links(ROOT / "README.md"))
        for path in links:
            with self.subTest(path=path):
                self.assertTrue(path.is_file())
        self.assertEqual({path for path in links if path.name == "SKILL.md"},
                         set(PACK.glob("*/SKILL.md")))

    def test_plugin_and_router_expose_the_pack(self):
        manifest = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["version"], (ROOT / "VERSION").read_text(encoding="utf-8").strip())
        self.assertEqual((ROOT / manifest["skills"]).resolve(), PACK)
        expected = set(PACK.glob("*/SKILL.md")) - {ROUTER}
        linked = {path for path in local_links(ROUTER) if path.name == "SKILL.md"}
        self.assertEqual(linked, expected)

    def test_installed_links_work_without_evaluation_files(self):
        for page in PACK.rglob("*.md"):
            for target in local_links(page):
                with self.subTest(page=page, target=target):
                    self.assertTrue(target.is_file())
                    self.assertNotIn("evals", target.relative_to(PACK).parts)

    def test_each_skill_has_positive_and_neighboring_cases(self):
        skills = {path.parent for path in PACK.glob("*/SKILL.md")}
        self.assertEqual(skills, {p.parents[1] for p in PACK.glob("*/evals/evals.json")})
        for skill in skills:
            with self.subTest(skill=skill.name):
                data = json.loads((skill / "evals/evals.json").read_text(encoding="utf-8"))
                self.assertEqual(data["skill_name"], skill.name)
                cases = data["evals"]
                self.assertEqual({c["should_trigger"] for c in cases}, {True, False})
                self.assertEqual(len({c["id"] for c in cases}), len(cases))
                for case in cases:
                    with self.subTest(case=case["id"]):
                        self.assertIsInstance(case["should_trigger"], bool)
                        self.assertTrue(case["prompt"].strip())
                        self.assertIsInstance(case["expected_checks"], list)
                        self.assertTrue(case["expected_checks"])
                        for check in case["expected_checks"]:
                            self.assertTrue(check.strip())


if __name__ == "__main__":
    unittest.main()
