import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CLI = ROOT / "tools" / "skills_hub.py"


def run_cli(*args):
    return subprocess.run(
        [sys.executable, str(CLI), *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )


class SkillsHubTests(unittest.TestCase):
    def test_validate_checks_all_catalogued_skills(self):
        result = run_cli("validate")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Valid: 13 skills", result.stdout)

    def test_catalog_is_json_with_category_coverage(self):
        result = run_cli("catalog")
        self.assertEqual(result.returncode, 0, result.stderr)
        catalog = json.loads(result.stdout)
        categories = {entry["category"] for entry in catalog["skills"]}
        self.assertEqual(len(catalog["skills"]), 13)
        self.assertEqual(len(categories), 13)
        self.assertTrue(all(entry["dependencies"] == [] for entry in catalog["skills"]))

    def test_search_finds_relevant_skill(self):
        result = run_cli("search", "pull request review")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("code-review", result.stdout)
        result = run_cli("search", "customer churn")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("business-operations", result.stdout)

    def test_install_copies_skill_and_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "skills"
            first = run_cli("install", "--skill", "seo", "--target", str(target))
            self.assertEqual(first.returncode, 0, first.stderr)
            installed = target / "seo" / "SKILL.md"
            self.assertTrue(installed.is_file())
            original = installed.read_text(encoding="utf-8")

            second = run_cli("install", "--skill", "seo", "--target", str(target))
            self.assertNotEqual(second.returncode, 0)
            self.assertIn("refusing to overwrite", second.stderr)
            self.assertEqual(installed.read_text(encoding="utf-8"), original)

    def test_install_rejects_unknown_or_traversal_name(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            result = run_cli(
                "install", "--skill", "../README.md", "--target", temp_dir
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("unknown skill", result.stderr)
            self.assertFalse((Path(temp_dir) / "README.md").exists())

    def test_install_refuses_symlinked_destination(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            real = root / "real"
            real.mkdir()
            link = root / "link"
            link.symlink_to(real, target_is_directory=True)
            result = run_cli("install", "--skill", "seo", "--target", str(link))
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("symlink target", result.stderr)
            self.assertFalse((real / "seo").exists())


if __name__ == "__main__":
    unittest.main()
