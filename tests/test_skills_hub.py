import json
import contextlib
import io
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import skills_hub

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
    def test_semver_accepts_upstream_zero_major_versions(self):
        self.assertTrue(skills_hub.is_semver("0.1.12"))
        self.assertTrue(skills_hub.is_semver("1.0.0"))
        self.assertFalse(skills_hub.is_semver("01.2.3"))
        self.assertFalse(skills_hub.is_semver("1.2"))

    def test_validate_checks_all_catalogued_skills(self):
        result = run_cli("validate")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Valid: 90 skills", result.stdout)

    def test_mcp_capability_catalog_is_reviewed_metadata_and_never_installs(self):
        result = run_cli("capabilities")
        self.assertEqual(result.returncode, 0, result.stderr)
        catalog = json.loads(result.stdout)
        self.assertGreaterEqual(len(catalog["servers"]), 1)
        for server in catalog["servers"]:
            self.assertEqual(server["status"], "candidate-not-installed")
            self.assertIn("source", server)
            self.assertIn("permissions", server)
            self.assertIn("credential_names", server)
            self.assertNotIn("credentials", server)

    def test_validate_rejects_mcp_catalog_credentials(self):
        catalog = skills_hub.load_capabilities()
        catalog["servers"][0]["source"]["credentials"] = {"token": "example-secret"}
        with self.assertRaisesRegex(skills_hub.HubError, "must not contain credentials"):
            skills_hub.validate_capabilities(catalog)

    def test_markdown_link_validator_rejects_broken_and_escaping_paths(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            library = Path(temp_dir) / "skills"
            skill = library / "example"
            skill.mkdir(parents=True)
            doc = skill / "SKILL.md"
            doc.write_text("[missing](references/nope.md)\n", encoding="utf-8")
            with self.assertRaisesRegex(skills_hub.HubError, "broken local Markdown link"):
                skills_hub.validate_markdown_links(skill, library)
            doc.write_text("[outside](../../README.md)\n", encoding="utf-8")
            with self.assertRaisesRegex(skills_hub.HubError, "escapes the skills library"):
                skills_hub.validate_markdown_links(skill, library)

    def test_catalog_is_json_with_category_coverage(self):
        result = run_cli("catalog")
        self.assertEqual(result.returncode, 0, result.stderr)
        catalog = json.loads(result.stdout)
        categories = {entry["category"] for entry in catalog["skills"]}
        self.assertEqual(len(catalog["skills"]), 90)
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
        result = run_cli("search", "local business profile")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("local-seo", result.stdout)
        result = run_cli("search", "pricing packaging willingness")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("pricing", result.stdout)
        result = run_cli("search", "azure container apps postgres deploy")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("azure-container-apps-deploy", result.stdout)
        result = run_cli("search", "interviews surveys customer")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("customer-research", result.stdout)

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
            self.assertIn("symlink component", result.stderr)
            self.assertFalse((real / "seo").exists())

    def test_install_refuses_symlinked_parent_component(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            real = root / "real"
            real.mkdir()
            alias = root / "alias"
            alias.symlink_to(real, target_is_directory=True)
            result = run_cli("install", "--skill", "seo", "--target", str(alias / "skills"))
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("symlink component", result.stderr)
            self.assertFalse((real / "skills").exists())

    def test_install_refuses_symlink_before_parent_traversal(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            nested = root / "real" / "nested"
            nested.mkdir(parents=True)
            alias = root / "alias"
            alias.symlink_to(nested, target_is_directory=True)
            result = run_cli(
                "install", "--skill", "seo", "--target", str(alias / ".." / "skills")
            )
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("symlink component", result.stderr)
            self.assertFalse((root / "real" / "skills").exists())

    def test_install_all_copies_complete_library(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "skills"
            result = run_cli("install", "--all", "--target", str(target))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(len(list(target.glob("*/SKILL.md"))), 90)

    def test_sync_is_dry_run_by_default_and_deduplicates_shared_provider_path(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "skills"
            dry_run = run_cli(
                "sync", "--provider", "codex", "--provider", "freebuff",
                "--target", str(target),
            )
            self.assertEqual(dry_run.returncode, 0, dry_run.stderr)
            self.assertIn("90 missing", dry_run.stdout)
            self.assertFalse(target.exists())

            applied = run_cli(
                "sync", "--provider", "codex", "--provider", "freebuff",
                "--target", str(target), "--apply",
            )
            self.assertEqual(applied.returncode, 0, applied.stderr)
            self.assertEqual(len(list(target.glob("*/SKILL.md"))), 90)
            self.assertEqual(applied.stdout.count("Synced to"), 1)

    def test_sync_supports_documented_provider_with_safe_target_override(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "cursor-skills"
            result = run_cli(
                "sync", "--provider", "cursor", "--target", str(target), "--apply"
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(len(list(target.glob("*/SKILL.md"))), 90)
            self.assertIn("Synced to", result.stdout)

    def test_provider_paths_are_labeled_as_unverified_documented_mappings(self):
        for provider in ("claude-code", "cursor", "gemini-cli", "opencode", "github-copilot", "windsurf"):
            profile = skills_hub.PROVIDERS[provider]
            self.assertIsNotNone(profile["path"])
            self.assertIn("unverified", profile["status"])
            self.assertIn("vercel-labs/skills", profile["evidence"])

    def test_sync_uses_documented_provider_default_path_in_dry_run(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "cursor" / "skills"
            old_path = skills_hub.PROVIDERS["cursor"]["path"]
            skills_hub.PROVIDERS["cursor"]["path"] = str(target)
            try:
                output = io.StringIO()
                with contextlib.redirect_stdout(output):
                    result = skills_hub.sync_providers(["cursor"], None)
                resolved_target = str(target.resolve())
                self.assertEqual(len(result[resolved_target]["missing"]), 90)
                self.assertFalse(target.exists())
                self.assertIn("dry run", output.getvalue())
            finally:
                skills_hub.PROVIDERS["cursor"]["path"] = old_path

    def test_sync_preserves_unmanaged_and_modified_skill_folders(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "skills"
            target.mkdir()
            (target / "code-review").mkdir()
            (target / "code-review" / "SKILL.md").write_text("unmanaged\n", encoding="utf-8")
            result = run_cli("sync", "--provider", "codex", "--target", str(target), "--apply")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("conflict", result.stdout)
            self.assertEqual((target / "code-review" / "SKILL.md").read_text(encoding="utf-8"), "unmanaged\n")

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

    def test_update_detects_metadata_only_changes_and_rolls_back_metadata(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "skills"
            installed = run_cli("install", "--skill", "seo", "--target", str(target))
            self.assertEqual(installed.returncode, 0, installed.stderr)
            manifest_path = target / ".skills-hub-manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            record = manifest["skills"]["seo"]
            for key in ("version", "license", "source"):
                record.pop(key, None)
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

            updated = run_cli("update", "--skill", "seo", "--target", str(target))
            self.assertEqual(updated.returncode, 0, updated.stderr)
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            record = manifest["skills"]["seo"]
            self.assertEqual(record["version"], "1.0.0")
            self.assertEqual(record["source"]["type"], "original")
            self.assertEqual(record["previous_metadata"], {})
            self.assertTrue(record["metadata_only_update"])
            self.assertNotIn("previous_files", record)
            self.assertFalse((target / ".skills-hub-backups" / "seo").exists())

            restored = run_cli("rollback", "--skill", "seo", "--target", str(target))
            self.assertEqual(restored.returncode, 0, restored.stderr)
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            self.assertNotIn("version", manifest["skills"]["seo"])

    def test_mixed_content_and_metadata_only_updates_roll_back_together(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "skills"
            installed = run_cli(
                "install", "--skill", "seo", "--skill", "code-review", "--target", str(target)
            )
            self.assertEqual(installed.returncode, 0, installed.stderr)
            import hashlib
            manifest_path = target / ".skills-hub-manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            changed = target / "seo" / "SKILL.md"
            old_text = changed.read_text(encoding="utf-8") + "\nprior version\n"
            changed.write_text(old_text, encoding="utf-8")
            manifest["skills"]["seo"]["files"]["SKILL.md"] = hashlib.sha256(old_text.encode()).hexdigest()
            for key in ("version", "license", "source"):
                manifest["skills"]["code-review"].pop(key, None)
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

            updated = run_cli(
                "update", "--skill", "seo", "--skill", "code-review", "--target", str(target)
            )
            self.assertEqual(updated.returncode, 0, updated.stderr)
            after_update = json.loads(manifest_path.read_text(encoding="utf-8"))
            self.assertTrue(after_update["skills"]["code-review"]["metadata_only_update"])
            self.assertNotIn("previous_files", after_update["skills"]["code-review"])
            self.assertTrue((target / ".skills-hub-backups" / "seo").is_dir())
            self.assertFalse((target / ".skills-hub-backups" / "code-review").exists())

            restored = run_cli(
                "rollback", "--skill", "seo", "--skill", "code-review", "--target", str(target)
            )
            self.assertEqual(restored.returncode, 0, restored.stderr)
            self.assertEqual(changed.read_text(encoding="utf-8"), old_text)
            after_rollback = json.loads(manifest_path.read_text(encoding="utf-8"))
            self.assertNotIn("version", after_rollback["skills"]["code-review"])

    def test_doctor_reports_unverified_runtime_discovery(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            result = run_cli("doctor", "--target", str(Path(temp_dir) / "skills"))
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("Codex:", result.stdout)
            self.assertIn("Freebuff:", result.stdout)
            self.assertIn("not been verified", result.stdout)

    def test_rollback_rejects_unrecognized_previous_metadata_keys(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            target = Path(temp_dir) / "skills"
            installed = run_cli("install", "--skill", "seo", "--target", str(target))
            self.assertEqual(installed.returncode, 0, installed.stderr)
            manifest_path = target / ".skills-hub-manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["skills"]["seo"]["metadata_only_update"] = True
            manifest["skills"]["seo"]["previous_metadata"] = {
                "version": "0.9.0", "files": {"fake": "0" * 64}
            }
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            before = (target / "seo" / "SKILL.md").read_bytes()

            rolled_back = run_cli("rollback", "--skill", "seo", "--target", str(target))
            self.assertNotEqual(rolled_back.returncode, 0)
            self.assertIn("previous_metadata", rolled_back.stderr)
            self.assertEqual((target / "seo" / "SKILL.md").read_bytes(), before)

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
            "mcp-builder", "frontend-design", "webapp-testing", "skill-creator", "supabase-postgres-best-practices", "azure-kubernetes", "fastapi", "customer-research", "pricing",
            "azure-kubernetes-app-deploy", "azure-kubernetes-automatic-readiness",
            "systematic-debugging", "test-driven-development", "verification-before-completion",
            "seo-content-brief", "seo-hreflang", "seo-competitor-pages",
            "aws-cdk", "aws-database", "aws-containers", "aws-sdk-python-usage", "10k-digest", "gdpr-data-mapper", "produce-ai-video", "web-accessibility", "nextjs", "api-and-interface-design", "graphql-schema", "react", "typescript", "docker-build-strategies", "expo-overview", "expo-project-structure", "expo-router", "expo-native-ui", "expo-animation", "expo-ui", "expo-data-fetching", "authoring-github-workflows", "redis-core", "redis-connections", "redis-clustering", "redis-security", "redis-observability", "redis-search", "dart-add-unit-test", "flutter-add-widget-test", "flutter-add-integration-test", "flutter-build-responsive-layout", "flutter-setup-declarative-routing", "node", "fastify-best-practices", "cloud-run-basics", "cloud-build-basics", "google-cicd-pipeline-design", "google-cicd-release-orchestration", "modern-web-guidance", "playwright-best-practices", "terraform-style-guide", "mongodb-schema-design", "flutter-apply-architecture-best-practices", "flutter-use-http-package", "flutter-implement-json-serialization", "modern-javascript", "browser-testing-with-devtools", "cloud-sql-basics", "azure-container-apps", "azure-database-postgresql"
        })
        for entry in upstream:
            self.assertRegex(entry["source"].get("commit", ""), r"^[0-9a-f]{40}$")
            self.assertTrue((ROOT / "skills" / entry["name"] / "LICENSE.txt").is_file())


if __name__ == "__main__":
    unittest.main()
