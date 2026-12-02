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
        self.assertIn("Valid: 37 skills", result.stdout)

    def test_catalog_is_json_with_category_coverage(self):
        result = run_cli("catalog")
        self.assertEqual(result.returncode, 0, result.stderr)
        catalog = json.loads(result.stdout)
        categories = {entry["category"] for entry in catalog["skills"]}
        self.assertEqual(len(catalog["skills"]), 37)
        self.assertTrue({
            "software-engineering", "website-mobile-design", "code-review-quality-assurance",
            "seo-online-visibility", "executive-leadership", "running-growing-business",
            "business-ideas-entrepreneurship", "stock-market-investment-research",
            "business-marketing-growth", "security-cybersecurity",
            "legal-regulatory-compliance", "ai-video-multimedia",
            "social-media-content-publishing-growth",
        }.issubset(categories))
        self.assertTrue(all(isinstance(entry["dependencies"], list) for entry in catalog["skills"]))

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

    def test_install_all_copies_complete_library(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "skills"
            result = run_cli("install", "--all", "--target", str(target))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(len(list(target.glob("*/SKILL.md"))), 37)

    def test_category_install_and_update_rollback(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "skills"
            category = run_cli("install", "--category", "database-engineering", "--target", str(target))
            self.assertEqual(category.returncode, 0, category.stderr)
            installed = target / "supabase-postgres-best-practices"
            self.assertTrue(installed.is_dir())

            # Model a managed older version by changing both its installed file
            # and recorded hash, then verify update and rollback restore it.
            skill_file = installed / "SKILL.md"
            old_text = skill_file.read_text(encoding="utf-8") + "\nold local version\n"
            skill_file.write_text(old_text, encoding="utf-8")
            import hashlib
            manifest_path = target / ".skills-hub-manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["skills"][installed.name]["files"]["SKILL.md"] = hashlib.sha256(old_text.encode()).hexdigest()
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

            updated = run_cli("update", "--skill", installed.name, "--target", str(target))
            self.assertEqual(updated.returncode, 0, updated.stderr)
            self.assertNotIn("old local version", skill_file.read_text(encoding="utf-8"))
            self.assertTrue((target / ".skills-hub-backups" / installed.name / "SKILL.md").is_file())
            blocked_uninstall = run_cli("uninstall", "--skill", installed.name, "--target", str(target))
            self.assertNotEqual(blocked_uninstall.returncode, 0)
            self.assertIn("rollback", blocked_uninstall.stderr)

            restored = run_cli("rollback", "--skill", installed.name, "--target", str(target))
            self.assertEqual(restored.returncode, 0, restored.stderr)
            self.assertEqual(skill_file.read_text(encoding="utf-8"), old_text)
            self.assertFalse((target / ".skills-hub-backups" / installed.name).exists())

    def test_uninstall_removes_only_unchanged_managed_skills(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "skills"
            first = run_cli("install", "--skill", "seo", "--target", str(target))
            self.assertEqual(first.returncode, 0, first.stderr)
            second = run_cli("install", "--skill", "code-review", "--target", str(target))
            self.assertEqual(second.returncode, 0, second.stderr)
            result = run_cli("uninstall", "--skill", "seo", "--target", str(target))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertFalse((target / "seo").exists())
            self.assertTrue((target / "code-review" / "SKILL.md").is_file())

    def test_uninstall_refuses_modified_skill(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "skills"
            installed = run_cli("install", "--skill", "seo", "--target", str(target))
            self.assertEqual(installed.returncode, 0, installed.stderr)
            skill_file = target / "seo" / "SKILL.md"
            skill_file.write_text(skill_file.read_text(encoding="utf-8") + "\nlocal change\n")
            result = run_cli("uninstall", "--skill", "seo", "--target", str(target))
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("refusing to remove modified skill", result.stderr)
            self.assertTrue(skill_file.is_file())

    def test_upstream_skills_record_provenance_and_license(self):
        result = run_cli("catalog")
        catalog = json.loads(result.stdout)
        upstream = [entry for entry in catalog["skills"] if entry["source"]["type"] == "upstream"]
        self.assertEqual({entry["name"] for entry in upstream}, {
            "mcp-builder", "frontend-design", "webapp-testing", "skill-creator", "supabase-postgres-best-practices", "azure-kubernetes",
            "azure-kubernetes-app-deploy", "azure-kubernetes-automatic-readiness",
            "systematic-debugging", "test-driven-development", "verification-before-completion",
            "seo-content-brief", "seo-hreflang", "seo-competitor-pages",
            "aws-cdk", "aws-database", "aws-containers", "aws-sdk-python-usage"
        })
        for entry in upstream:
            self.assertRegex(entry["source"].get("commit", ""), r"^[0-9a-f]{40}$")
            self.assertTrue((ROOT / "skills" / entry["name"] / "LICENSE.txt").is_file())


if __name__ == "__main__":
    unittest.main()
