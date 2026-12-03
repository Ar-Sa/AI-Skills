#!/usr/bin/env python3
"""Discover, validate, and safely install this repository's Agent Skills."""

import argparse
import hashlib
import json
import os
import plistlib
import re
import shutil
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog.json"
CAPABILITIES = ROOT / "capabilities.json"
SKILLS_DIR = ROOT / "skills"
SKILL_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")
MARKDOWN_LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
PROVIDER_PATH = "~/.agents/skills"
PROVIDERS = {
    "codex": {
        "label": "Codex",
        "executables": ["codex"],
        "apps": ["ChatGPT.app", "Codex.app"],
        "path": PROVIDER_PATH,
        "status": "native shared path",
        "evidence": "https://developers.openai.com/api/reference/cli",
    },
    "freebuff": {
        "label": "Freebuff",
        "executables": ["freebuff"],
        "apps": ["Freebuff.app"],
        "path": PROVIDER_PATH,
        "status": "native shared path",
        "evidence": "https://github.com/CodebuffAI/freebuff/blob/main/common/src/templates/initial-agents-dir/skills/README.md",
    },
    "claude-code": {
        "label": "Claude Code",
        "executables": ["claude"],
        "apps": ["Claude.app"],
        "path": "~/.claude/skills",
        "status": "Skills CLI documented directory; native discovery and execution unverified",
        "evidence": "https://github.com/vercel-labs/skills/blob/main/docs/agents.md",
    },
    "cursor": {
        "label": "Cursor",
        "executables": ["cursor"],
        "apps": ["Cursor.app"],
        "path": "~/.cursor/skills",
        "status": "Skills CLI documented directory; native discovery and execution unverified",
        "evidence": "https://github.com/vercel-labs/skills/blob/main/docs/agents.md",
    },
    "gemini-cli": {
        "label": "Gemini CLI",
        "executables": ["gemini"],
        "apps": [],
        "path": "~/.gemini/skills",
        "status": "Skills CLI documented directory; native discovery and execution unverified",
        "evidence": "https://github.com/vercel-labs/skills/blob/main/docs/agents.md",
    },
    "opencode": {
        "label": "OpenCode",
        "executables": ["opencode"],
        "apps": ["OpenCode.app"],
        "path": "~/.config/opencode/skills",
        "status": "Skills CLI documented directory; native discovery and execution unverified",
        "evidence": "https://github.com/vercel-labs/skills/blob/main/docs/agents.md",
    },
    "github-copilot": {
        "label": "GitHub Copilot CLI",
        "executables": ["copilot"],
        "apps": [],
        "path": "~/.copilot/skills",
        "status": "Skills CLI documented directory; native discovery and execution unverified",
        "evidence": "https://github.com/vercel-labs/skills/blob/main/docs/agents.md",
    },
    "windsurf": {
        "label": "Windsurf",
        "executables": ["windsurf"],
        "apps": ["Windsurf.app"],
        "path": "~/.codeium/windsurf/skills",
        "status": "Skills CLI documented directory; native discovery and execution unverified",
        "evidence": "https://github.com/vercel-labs/skills/blob/main/docs/agents.md",
    },
    "ollama": {
        "label": "Ollama model runtime",
        "executables": ["ollama"],
        "apps": ["Ollama.app"],
        "path": None,
        "status": "model runtime only; agent layer required",
        "evidence": None,
    },
    "muse": {
        "label": "Meta Muse",
        "executables": [],
        "apps": ["Muse.app"],
        "path": None,
        "status": "unsupported for custom file-based skills",
        "evidence": "https://www.meta.com/help/superintelligence/2797651547267109/",
    },
}


class HubError(Exception):
    """A user-facing catalog or installation error."""


def reject_symlink_components(path):
    """Return an absolute path only when no existing component is a symlink."""
    supplied = Path(path).expanduser()
    if not supplied.is_absolute():
        supplied = Path.cwd() / supplied
    current = Path(supplied.anchor)
    for part in supplied.parts[1:]:
        if part == "..":
            current = current.parent
            continue
        if part in ("", "."):
            continue
        current = current / part
        # macOS exposes standard temporary roots through these system aliases.
        if current.is_symlink() and str(current) not in ("/tmp", "/var"):
            raise HubError(f"refusing path with symlink component: {current}")
    return current.resolve()


def provider_inventory():
    """Read installed app/CLI presence without opening provider configuration."""
    applications = [Path("/Applications"), Path.home() / "Applications"]
    inventory = []
    for key, profile in PROVIDERS.items():
        executable = next((shutil.which(item) for item in profile["executables"] if shutil.which(item)), None)
        app_path = next(
            (base / name for base in applications for name in profile["apps"] if (base / name).is_dir()),
            None,
        )
        version = None
        if app_path:
            info = app_path / "Contents" / "Info.plist"
            try:
                with info.open("rb") as stream:
                    plist = plistlib.load(stream)
                version = plist.get("CFBundleShortVersionString") or plist.get("CFBundleVersion")
            except (OSError, plistlib.InvalidFileException):
                pass
        inventory.append({
            "id": key,
            "label": profile["label"],
            "detected": bool(executable or app_path),
            "executable": executable,
            "app": str(app_path) if app_path else None,
            "version": version,
            "path": profile["path"],
            "status": profile["status"],
            "evidence": profile["evidence"],
        })
    return inventory


def tree_hashes(directory):
    hashes = {}
    for path in directory.rglob("*"):
        if path.is_symlink():
            raise HubError(f"refusing skill containing symlinks: {path}")
        if path.is_file():
            relative = path.relative_to(directory).as_posix()
            hashes[relative] = hashlib.sha256(path.read_bytes()).hexdigest()
        elif not path.is_dir():
            raise HubError(f"refusing unsupported file type: {path}")
    return hashes


def validate_markdown_links(skill_dir, skills_root=SKILLS_DIR):
    """Reject broken relative links and links that escape the skill library."""
    library_root = skills_root.resolve()
    for markdown in skill_dir.rglob("*.md"):
        if markdown.is_symlink():
            raise HubError(f"refusing skill containing symlink: {markdown}")
        try:
            content = markdown.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            raise HubError(f"cannot read {markdown}: {exc}") from exc
        for raw_target in MARKDOWN_LINK.findall(content):
            target = raw_target.strip().split()[0].strip("<>")
            if not target or target.startswith(("http://", "https://", "mailto:", "data:", "#")):
                continue
            relative = target.split("#", 1)[0]
            if not relative:
                continue
            resolved = (markdown.parent / relative).resolve()
            if not resolved.is_relative_to(library_root):
                raise HubError(f"{markdown}: local link escapes the skills library: {target}")
            if not resolved.exists():
                raise HubError(f"{markdown}: broken local Markdown link: {target}")


def read_manifest(target):
    path = target / ".skills-hub-manifest.json"
    if not path.exists() and not path.is_symlink():
        return {"schema_version": 1, "skills": {}}
    if path.is_symlink() or not path.is_file():
        raise HubError(f"refusing invalid manifest path: {path}")
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise HubError(f"cannot read installation manifest: {exc}") from exc
    if (not isinstance(manifest, dict) or manifest.get("schema_version") != 1
            or not isinstance(manifest.get("skills"), dict)):
        raise HubError("invalid skills hub installation manifest")
    for name, record in manifest["skills"].items():
        if (not isinstance(name, str) or not SKILL_ID.fullmatch(name)
                or not isinstance(record, dict) or not isinstance(record.get("files"), dict)):
            raise HubError("invalid entry in skills hub installation manifest")
        for key in ("files", "previous_files"):
            if key not in record:
                continue
            if not isinstance(record[key], dict):
                raise HubError(f"invalid {key} record for installed skill {name}")
            for relative, digest in record[key].items():
                relative_path = Path(relative) if isinstance(relative, str) else Path("/")
                if (not isinstance(relative, str) or relative_path.is_absolute()
                        or ".." in relative_path.parts or not isinstance(digest, str)
                        or not re.fullmatch(r"[0-9a-f]{64}", digest)):
                    raise HubError(f"invalid file record for installed skill {name}")
        for key in ("version", "license", "previous_version", "previous_license"):
            if key in record and not isinstance(record[key], str):
                raise HubError(f"invalid {key} metadata for installed skill {name}")
        for key in ("source", "previous_source"):
            if key in record and not isinstance(record[key], dict):
                raise HubError(f"invalid {key} metadata for installed skill {name}")
        if "previous_metadata" in record:
            previous_metadata = record["previous_metadata"]
            if (not isinstance(previous_metadata, dict)
                    or set(previous_metadata) - {"version", "license", "source"}):
                raise HubError(f"invalid previous_metadata for installed skill {name}")
            if any(not isinstance(previous_metadata[key], str)
                   for key in ("version", "license") if key in previous_metadata):
                raise HubError(f"invalid previous_metadata for installed skill {name}")
            if ("source" in previous_metadata
                    and (not isinstance(previous_metadata["source"], dict)
                         or not all(isinstance(key, str) and isinstance(value, str)
                                    for key, value in previous_metadata["source"].items()))):
                raise HubError(f"invalid previous_metadata for installed skill {name}")
        if "metadata_only_update" in record and not isinstance(record["metadata_only_update"], bool):
            raise HubError(f"invalid metadata_only_update flag for installed skill {name}")
    return manifest


def write_manifest(target, manifest):
    destination = target / ".skills-hub-manifest.json"
    if destination.is_symlink():
        raise HubError(f"refusing symlinked manifest: {destination}")
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=target,
            prefix=".skills-hub-manifest-", suffix=".tmp", delete=False,
        ) as stream:
            temporary = Path(stream.name)
            json.dump(manifest, stream, indent=2, sort_keys=True)
            stream.write("\n")
        os.replace(temporary, destination)
    except OSError as exc:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
        raise HubError(f"could not write installation manifest: {exc}") from exc


def load_catalog():
    try:
        catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise HubError(f"cannot read {CATALOG}: {exc}") from exc
    if not isinstance(catalog, dict) or not isinstance(catalog.get("skills"), list):
        raise HubError("catalog.json must contain a 'skills' array")
    return catalog


def load_capabilities():
    try:
        catalog = json.loads(CAPABILITIES.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise HubError(f"cannot read {CAPABILITIES}: {exc}") from exc
    return catalog


def validate_capabilities(catalog=None):
    catalog = catalog if catalog is not None else load_capabilities()
    if not isinstance(catalog, dict) or catalog.get("schema_version") != 1:
        raise HubError("capabilities.json schema_version must be 1")
    servers = catalog.get("servers")
    if not isinstance(servers, list):
        raise HubError("capabilities.json must contain a 'servers' array")
    seen = set()
    required = {"name", "category", "status", "source", "license", "version",
                "transport", "auth", "permissions", "credential_names", "reviewed_on"}

    def contains_credential_payload(value):
        if isinstance(value, dict):
            for key, nested in value.items():
                normalized = str(key).casefold().replace("-", "_")
                if normalized != "credential_names" and any(
                    marker in normalized
                    for marker in ("credential", "password", "secret", "token_value", "api_key", "access_key")
                ):
                    return True
                if contains_credential_payload(nested):
                    return True
        elif isinstance(value, list):
            return any(contains_credential_payload(item) for item in value)
        return False

    for server in servers:
        if not isinstance(server, dict):
            raise HubError("each MCP capability must be an object")
        if contains_credential_payload(server):
            raise HubError("MCP capability entries must not contain credentials")
        name = server.get("name")
        if not isinstance(name, str) or not SKILL_ID.fullmatch(name):
            raise HubError(f"invalid MCP capability name: {name!r}")
        if name in seen:
            raise HubError(f"duplicate MCP capability: {name}")
        seen.add(name)
        missing = required - server.keys()
        if missing:
            raise HubError(f"{name}: missing MCP fields: {', '.join(sorted(missing))}")
        if server["status"] != "candidate-not-installed":
            raise HubError(f"{name}: catalog entries must not imply installation or runtime verification")
        source = server["source"]
        if not isinstance(source, dict) or not all(
            isinstance(source.get(key), str) and source[key].strip()
            for key in ("repository", "url", "release")
        ):
            raise HubError(f"{name}: source requires repository, url, and release")
        if set(source) != {"repository", "url", "release"}:
            raise HubError(f"{name}: source contains unsupported fields")
        if not source["url"].startswith("https://") or not source["repository"].startswith("https://"):
            raise HubError(f"{name}: source links must use HTTPS")
        for key in ("auth", "permissions", "credential_names"):
            if not isinstance(server[key], list) or not all(
                isinstance(item, str) and item.strip() for item in server[key]
            ):
                raise HubError(f"{name}: {key} must be an array of non-empty strings")
        if not server["auth"] or not server["permissions"]:
            raise HubError(f"{name}: auth and permissions must describe the capability")
        if not isinstance(server["transport"], list) or not server["transport"]:
            raise HubError(f"{name}: transport must be a non-empty array")
        if not isinstance(server["license"], str) or not server["license"].strip():
            raise HubError(f"{name}: license must be a non-empty string")
        if not isinstance(server["version"], str) or not server["version"].strip():
            raise HubError(f"{name}: version must be a non-empty string")
        if not isinstance(server["reviewed_on"], str) or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", server["reviewed_on"]):
            raise HubError(f"{name}: reviewed_on must be an ISO date")
    return len(seen)


def read_frontmatter(path):
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise HubError(f"cannot read {path}: {exc}") from exc
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        raise HubError(f"{path}: missing YAML frontmatter")
    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise HubError(f"{path}: unterminated YAML frontmatter") from exc
    fields = {}
    for line in lines[1:end]:
        if line[:1].isspace():
            continue
        if ":" not in line:
            raise HubError(f"{path}: invalid frontmatter field")
        key, value = line.split(":", 1)
        key, value = key.strip(), value.strip()
        if key in fields or not re.fullmatch(r"[a-z][a-z0-9_-]*", key):
            raise HubError(f"{path}: invalid or duplicate frontmatter field {key!r}")
        if value.startswith('"') and value.endswith('"'):
            try:
                value = json.loads(value)
            except json.JSONDecodeError as exc:
                raise HubError(f"{path}: invalid quoted frontmatter value for {key}") from exc
        elif value.startswith("'") and value.endswith("'"):
            value = value[1:-1].replace("''", "'")
        fields[key] = value
    if not fields.get("name") or not fields.get("description"):
        raise HubError(f"{path}: frontmatter requires non-empty name and description")
    if not SKILL_ID.fullmatch(fields["name"]) or len(fields["name"]) > 64:
        raise HubError(f"{path}: name must be lowercase kebab-case, at most 64 characters")
    if len(fields["description"]) > 1024 or any(c in fields["description"] for c in "<>"):
        raise HubError(f"{path}: description violates Agent Skills metadata limits")
    return fields


def is_semver(value):
    return isinstance(value, str) and re.fullmatch(
        r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)", value
    ) is not None


def validate():
    catalog = load_catalog()
    validate_capabilities()
    if catalog.get("schema_version") != 1:
        raise HubError("catalog.json schema_version must be 1")
    seen = set()
    expected = set()
    required = {
        "category",
        "version",
        "source",
        "license",
        "dependencies",
        "compatibility",
        "permissions",
        "security_review",
    }
    for entry in catalog["skills"]:
        if not isinstance(entry, dict):
            raise HubError("each catalog entry must be an object")
        name = entry.get("name")
        if not isinstance(name, str) or not SKILL_ID.fullmatch(name):
            raise HubError(f"invalid skill name: {name!r}")
        if name in seen:
            raise HubError(f"duplicate skill in catalog: {name}")
        seen.add(name)
        expected.add(name)
        missing = required - entry.keys()
        if missing:
            raise HubError(f"{name}: missing catalog fields: {', '.join(sorted(missing))}")
        if not isinstance(entry["dependencies"], list):
            raise HubError(f"{name}: dependencies must be an array")
        if not isinstance(entry.get("description"), str) or not entry["description"].strip():
            raise HubError(f"{name}: description must be a non-empty string")
        if len(entry["description"]) > 1024 or any(c in entry["description"] for c in "<>"):
            raise HubError(f"{name}: description violates Agent Skills metadata limits")
        if not is_semver(str(entry["version"])):
            raise HubError(f"{name}: version must be semantic MAJOR.MINOR.PATCH")
        if not isinstance(entry["category"], str) or not entry["category"].strip():
            raise HubError(f"{name}: category must be a non-empty string")
        if not isinstance(entry["compatibility"], list) or not entry["compatibility"]:
            raise HubError(f"{name}: compatibility must be a non-empty array")
        if not isinstance(entry["permissions"], list):
            raise HubError(f"{name}: permissions must be an array")
        if not all(isinstance(item, str) and item.strip() for item in entry["dependencies"] + entry["permissions"] + entry["compatibility"]):
            raise HubError(f"{name}: dependencies, compatibility, and permissions must contain strings")
        if not isinstance(entry["license"], str) or not entry["license"].strip():
            raise HubError(f"{name}: license must be a non-empty string")
        if not isinstance(entry["source"], dict) or not entry["source"].get("type"):
            raise HubError(f"{name}: source must include a type")
        if entry["source"]["type"] not in {"original", "upstream"}:
            raise HubError(f"{name}: source type must be original or upstream")
        if not isinstance(entry["security_review"], str) or not entry["security_review"].strip():
            raise HubError(f"{name}: security_review must be a non-empty string")
        skill_dir = SKILLS_DIR / name
        if skill_dir.is_symlink() or not skill_dir.is_dir():
            raise HubError(f"{name}: expected a real skill directory at {skill_dir}")
        tree_hashes(skill_dir)
        validate_markdown_links(skill_dir)
        if entry["source"]["type"] == "upstream":
            source = entry["source"]
            if not all(isinstance(source.get(key), str) and source[key].strip()
                       for key in ("repository", "path", "commit", "url")):
                raise HubError(f"{name}: upstream source requires repository, path, commit, and url")
            if not re.fullmatch(r"[0-9a-f]{40}", source["commit"]):
                raise HubError(f"{name}: upstream source commit must be a full 40-character SHA")
            notice = skill_dir / "LICENSE.txt"
            if not notice.is_file() or not notice.read_text(encoding="utf-8").strip():
                raise HubError(f"{name}: upstream skill must retain a non-empty LICENSE.txt")
            provenance = skill_dir / "UPSTREAM.md"
            if not provenance.is_file():
                raise HubError(f"{name}: upstream skill must include UPSTREAM.md")
        elif entry["source"]["type"] == "original" and entry["license"] != "MIT":
            raise HubError(f"{name}: original skills in this repository must declare MIT")
        metadata = read_frontmatter(skill_dir / "SKILL.md")
        if metadata["name"] != name:
            raise HubError(f"{name}: frontmatter name does not match catalog")
        if metadata["description"] != entry.get("description"):
            raise HubError(f"{name}: frontmatter description does not match catalog")
        body = (skill_dir / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[-1].strip()
        if not body:
            raise HubError(f"{name}: SKILL.md body must not be empty")
    actual = {
        path.name for path in SKILLS_DIR.iterdir()
        if path.is_dir() and not path.is_symlink()
    }
    if actual != expected:
        raise HubError(
            f"skill directory/catalog mismatch; unlisted: {sorted(actual - expected)}, "
            f"missing: {sorted(expected - actual)}"
        )
    return len(seen)


def select_entries(catalog, category=None):
    entries = catalog["skills"]
    if category:
        entries = [entry for entry in entries if entry["category"] == category]
    return entries


def catalog_metadata(entry):
    return {
        "version": str(entry["version"]),
        "license": entry["license"],
        "source": entry["source"],
    }


def metadata_from_record(record):
    return {key: record[key] for key in ("version", "license", "source") if key in record}


def install(names, target):
    validate()
    catalog = load_catalog()
    by_name = {entry.get("name"): entry for entry in catalog["skills"]}
    if not names:
        raise HubError("select skills with --skill or --all")
    if len(set(names)) != len(names):
        raise HubError("duplicate skill selection")
    for name in names:
        if not isinstance(name, str) or not SKILL_ID.fullmatch(name) or name not in by_name:
            raise HubError(f"unknown skill: {name!r}")

    target = reject_symlink_components(target)
    try:
        target.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise HubError(f"cannot create target {target}: {exc}") from exc
    if not target.is_dir() or target.is_symlink():
        raise HubError(f"target must be a real directory: {target}")

    manifest = read_manifest(target)
    destinations = [target / name for name in names]
    for destination in destinations:
        if destination.exists() or destination.is_symlink():
            raise HubError(f"refusing to overwrite existing path: {destination}")

    staged = []
    committed = []
    try:
        with tempfile.TemporaryDirectory(prefix=".skills-hub-", dir=target) as tmp:
            staging_root = Path(tmp)
            for name in names:
                source = SKILLS_DIR / name
                if source.is_symlink() or not source.is_dir():
                    raise HubError(f"invalid skill source: {source}")
                tree_hashes(source)
                staging = staging_root / name
                shutil.copytree(source, staging)
                staged.append((name, staging))
            for name, staging in staged:
                destination = target / name
                if destination.exists() or destination.is_symlink():
                    raise HubError(f"refusing to overwrite existing path: {destination}")
                staging.rename(destination)
                committed.append(destination)
            updated = {"schema_version": 1, "skills": dict(manifest["skills"])}
            for name, destination in zip(names, committed):
                entry = by_name[name]
                record = {"files": tree_hashes(destination)}
                record.update(catalog_metadata(entry))
                updated["skills"][name] = record
            write_manifest(target, updated)
    except (OSError, HubError) as exc:
        for destination in reversed(committed):
            shutil.rmtree(destination, ignore_errors=True)
        if isinstance(exc, HubError):
            raise
        raise HubError(f"installation failed and was rolled back: {exc}") from exc
    return [str(target / name) for name in names]


def update(names, target):
    """Replace unchanged managed skills, keeping one local rollback snapshot."""
    validate()
    catalog = load_catalog()
    by_name = {entry["name"]: entry for entry in catalog["skills"]}
    known = set(by_name)
    if not names or len(set(names)) != len(names):
        raise HubError("select unique skills with --skill or --all")
    if any(name not in known for name in names):
        raise HubError("update selection contains an unknown skill")
    target = reject_symlink_components(target)
    if not target.is_dir():
        raise HubError(f"target must be an existing real directory: {target}")
    manifest = read_manifest(target)
    backup_root = target / ".skills-hub-backups"
    if backup_root.is_symlink():
        raise HubError(f"refusing symlinked backup directory: {backup_root}")
    prepared = []
    for name in names:
        record = manifest["skills"].get(name)
        destination = target / name
        backup = backup_root / name
        if record is None or destination.is_symlink() or not destination.is_dir():
            raise HubError(f"skill is not an installed managed skill: {name}")
        if tree_hashes(destination) != record["files"]:
            raise HubError(f"refusing to update modified skill; back it up first: {destination}")
        if backup.exists() or backup.is_symlink():
            raise HubError(f"rollback snapshot already exists; rollback {name} before updating again")
        source = SKILLS_DIR / name
        if source.is_symlink() or not source.is_dir():
            raise HubError(f"invalid skill source: {source}")
        new_hashes = tree_hashes(source)
        new_metadata = catalog_metadata(by_name[name])
        if new_hashes != record["files"] or new_metadata != metadata_from_record(record):
            prepared.append((name, record, new_hashes, new_metadata, new_hashes != record["files"]))
    if not prepared:
        return []

    content_updates = [item for item in prepared if item[4]]
    if content_updates:
        backup_root.mkdir(exist_ok=True)
    updated = {"schema_version": 1, "skills": dict(manifest["skills"])}
    committed = []
    try:
        with tempfile.TemporaryDirectory(prefix=".skills-hub-update-", dir=target) as tmp:
            stage_root = Path(tmp)
            for name, _, _, _, has_content_changes in content_updates:
                shutil.copytree(SKILLS_DIR / name, stage_root / name)
            for name, old_record, new_hashes, new_metadata, has_content_changes in prepared:
                destination = target / name
                next_record = {"files": new_hashes}
                if has_content_changes:
                    backup = backup_root / name
                    destination.rename(backup)
                    try:
                        (stage_root / name).rename(destination)
                    except OSError:
                        backup.rename(destination)
                        raise
                    committed.append((name, old_record))
                    next_record["previous_files"] = old_record["files"]
                else:
                    next_record["metadata_only_update"] = True
                next_record["previous_metadata"] = metadata_from_record(old_record)
                next_record.update(new_metadata)
                updated["skills"][name] = next_record
            write_manifest(target, updated)
    except (OSError, HubError) as exc:
        for name, old_record in reversed(committed):
            destination = target / name
            if destination.exists():
                shutil.rmtree(destination)
            (backup_root / name).rename(destination)
            updated["skills"][name] = old_record
        try:
            write_manifest(target, manifest)
        except HubError:
            pass
        if isinstance(exc, HubError):
            raise
        raise HubError(f"update failed and was rolled back: {exc}") from exc
    return [str(target / name) for name, _, _, _, _ in prepared]


def rollback(names, target):
    """Restore unchanged updated skills from the latest local snapshot."""
    if (not names or len(set(names)) != len(names)
            or any(not isinstance(name, str) or not SKILL_ID.fullmatch(name) for name in names)):
        raise HubError("select unique skills with --skill or --all")
    target = reject_symlink_components(target)
    if not target.is_dir():
        raise HubError(f"target must be an existing real directory: {target}")
    manifest = read_manifest(target)
    backup_root = target / ".skills-hub-backups"
    if backup_root.is_symlink():
        raise HubError("refusing symlinked backup directory")
    prepared = []
    for name in names:
        record = manifest["skills"].get(name)
        destination = target / name
        backup = backup_root / name
        previous = record.get("previous_files") if isinstance(record, dict) else None
        previous_metadata = record.get("previous_metadata", {}) if isinstance(record, dict) else {}
        metadata_only = isinstance(record, dict) and record.get("metadata_only_update") is True
        if (destination.is_symlink() or not destination.is_dir()
                or (metadata_only and (previous is not None or backup.exists() or backup.is_symlink()))
                or (not metadata_only and (not isinstance(previous, dict)
                    or backup.is_symlink() or not backup.is_dir()))):
            raise HubError(f"no valid rollback snapshot for skill: {name}")
        if (tree_hashes(destination) != record["files"]
                or (not metadata_only and tree_hashes(backup) != previous)):
            raise HubError(f"refusing rollback after local changes to skill or snapshot: {name}")
        prepared.append((name, record, previous, previous_metadata, metadata_only))

    original_manifest = json.loads(json.dumps(manifest))
    updated = json.loads(json.dumps(manifest))
    moved = []
    try:
        with tempfile.TemporaryDirectory(prefix=".skills-hub-rollback-", dir=target) as tmp:
            stage_root = Path(tmp)
            for name, record, previous, previous_metadata, metadata_only in prepared:
                if metadata_only:
                    restored_record = {"files": record["files"]}
                    restored_record.update(previous_metadata)
                    updated["skills"][name] = restored_record
                    continue
                current = target / name
                backup = backup_root / name
                parked = stage_root / name
                current.rename(parked)
                try:
                    backup.rename(current)
                except OSError:
                    parked.rename(current)
                    raise
                moved.append((name, parked, record))
                restored_record = {"files": previous}
                restored_record.update(previous_metadata)
                updated["skills"][name] = restored_record
            write_manifest(target, updated)
    except (OSError, HubError) as exc:
        for name, parked, record in reversed(moved):
            current = target / name
            backup = backup_root / name
            if current.exists():
                current.rename(backup)
            parked.rename(current)
        try:
            write_manifest(target, original_manifest)
        except HubError:
            pass
        if isinstance(exc, HubError):
            raise
        raise HubError(f"rollback failed and was reverted: {exc}") from exc
    return [str(target / name) for name, _, _, _, _ in prepared]


def uninstall(names, target):
    if not names:
        raise HubError("select skills with --skill or --all")
    if len(set(names)) != len(names):
        raise HubError("duplicate skill selection")
    target = reject_symlink_components(target)
    if not target.is_dir():
        raise HubError(f"target must be an existing real directory: {target}")
    manifest = read_manifest(target)
    for name in names:
        if not isinstance(name, str) or not SKILL_ID.fullmatch(name):
            raise HubError(f"invalid skill name: {name!r}")
        record = manifest["skills"].get(name)
        if record is None:
            raise HubError(f"skill is not managed by this hub: {name}")
        destination = target / name
        backup = target / ".skills-hub-backups" / name
        if backup.exists() or backup.is_symlink():
            raise HubError(f"rollback snapshot exists; rollback {name} before uninstalling")
        if destination.is_symlink() or not destination.is_dir():
            raise HubError(f"refusing to remove missing or symlinked skill: {destination}")
        if tree_hashes(destination) != record["files"]:
            raise HubError(f"refusing to remove modified skill; review and back it up first: {destination}")

    backup = Path(tempfile.mkdtemp(prefix=".skills-hub-uninstall-", dir=target))
    moved = []
    updated = {"schema_version": 1, "skills": dict(manifest["skills"])}
    for name in names:
        del updated["skills"][name]
    try:
        for name in names:
            destination = target / name
            destination.rename(backup / name)
            moved.append(name)
        if updated["skills"]:
            write_manifest(target, updated)
        else:
            (target / ".skills-hub-manifest.json").unlink(missing_ok=True)
    except (OSError, HubError) as exc:
        for name in reversed(moved):
            (backup / name).rename(target / name)
        shutil.rmtree(backup, ignore_errors=True)
        if isinstance(exc, HubError):
            raise
        raise HubError(f"uninstall failed and was rolled back: {exc}") from exc
    shutil.rmtree(backup, ignore_errors=True)
    return [str(target / name) for name in names]


def sync_providers(providers, target, apply=False):
    """Reconcile missing skills into documented provider directories."""
    if not providers:
        providers = ["codex", "freebuff"]
    if len(set(providers)) != len(providers):
        raise HubError("duplicate provider selection")
    targets = {}
    for name in providers:
        profile = PROVIDERS.get(name)
        if profile is None or not profile["path"]:
            raise HubError(f"sync has no documented skills path for provider: {name}")
        path = target if target is not None else profile["path"]
        resolved = reject_symlink_components(path)
        targets.setdefault(str(resolved), (resolved, []))[1].append(name)
    catalog = load_catalog()
    entries = {entry["name"]: entry for entry in catalog["skills"]}
    results = {}
    for target_path, provider_names in targets.values():
        manifest = read_manifest(target_path)
        missing = []
        conflicts = []
        modified = []
        updates = []
        for name, entry in entries.items():
            destination = target_path / name
            record = manifest["skills"].get(name)
            if destination.is_symlink():
                conflicts.append(name)
            elif destination.exists():
                if record is None or not destination.is_dir():
                    conflicts.append(name)
                elif tree_hashes(destination) != record["files"]:
                    modified.append(name)
                elif (tree_hashes(SKILLS_DIR / name) != record["files"]
                        or catalog_metadata(entry) != metadata_from_record(record)):
                    updates.append(name)
            else:
                missing.append(name)

        mode = "apply" if apply else "dry run"
        label = ", ".join(PROVIDERS[name]["label"] for name in provider_names)
        print(f"{label} ({target_path}): {len(missing)} missing, {len(conflicts)} conflict, "
              f"{len(modified)} modified, {len(updates)} update available ({mode}).")
        if apply and missing:
            for path in install(missing, target_path):
                print(f"Installed {path}")
        elif missing:
            print("Use --apply to install missing skills; existing folders are preserved.")
        if updates:
            print("Use update --skill NAME after reviewing the checkout to update managed skills.")
        if conflicts or modified:
            print("Resolve conflicts or review local edits manually; sync did not change those folders.")
        if apply:
            print(f"Synced to {target_path}")
        results[str(target_path)] = {"missing": missing, "conflicts": conflicts,
                                     "modified": modified, "updates": updates}
    return results


def doctor(target):
    """Report installed runtimes and evidence-backed skill path support."""
    target = reject_symlink_components(target)
    inventory = provider_inventory()
    manifest = read_manifest(target)
    managed = len(manifest["skills"])
    print(f"Managed skill folders: {managed} at {target}")
    for provider in inventory:
        installed = "detected" if provider["detected"] else "not detected"
        version = f" ({provider['version']})" if provider["version"] else ""
        print(f"{provider['label']}: {installed}{version}; {provider['status']}")
        if provider["path"]:
            print(f"  skill path: {Path(provider['path']).expanduser()}")
        if provider["evidence"]:
            print(f"  evidence: {provider['evidence']}")
    print("Agent discovery and skill execution have not been verified by this report.")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    list_parser = subparsers.add_parser("list", help="list catalogued skills")
    list_parser.add_argument("--category")
    search_parser = subparsers.add_parser(
        "search", help="search skill names, metadata, and instructions"
    )
    search_parser.add_argument("query")
    subparsers.add_parser("catalog", help="print the complete catalog as JSON")
    subparsers.add_parser("capabilities", help="print reviewed MCP capability metadata")
    subparsers.add_parser("validate", help="validate catalog and skill metadata")
    install_parser = subparsers.add_parser("install", help="copy skills into a local directory")
    selection = install_parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--skill", action="append", metavar="NAME")
    selection.add_argument("--category", metavar="CATEGORY")
    selection.add_argument("--all", action="store_true")
    install_parser.add_argument("--target", default="~/.agents/skills")
    update_parser = subparsers.add_parser("update", help="update unchanged managed skills with rollback snapshots")
    update_selection = update_parser.add_mutually_exclusive_group(required=True)
    update_selection.add_argument("--skill", action="append", metavar="NAME")
    update_selection.add_argument("--all", action="store_true")
    update_parser.add_argument("--target", default="~/.agents/skills")
    rollback_parser = subparsers.add_parser("rollback", help="restore the previous version of updated skills")
    rollback_selection = rollback_parser.add_mutually_exclusive_group(required=True)
    rollback_selection.add_argument("--skill", action="append", metavar="NAME")
    rollback_selection.add_argument("--all", action="store_true")
    rollback_parser.add_argument("--target", default="~/.agents/skills")
    uninstall_parser = subparsers.add_parser("uninstall", help="remove unchanged skills installed by this hub")
    uninstall_selection = uninstall_parser.add_mutually_exclusive_group(required=True)
    uninstall_selection.add_argument("--skill", action="append", metavar="NAME")
    uninstall_selection.add_argument("--all", action="store_true")
    uninstall_parser.add_argument("--target", default="~/.agents/skills")
    sync_parser = subparsers.add_parser("sync", help="safely reconcile skills in shared provider directories")
    syncable = tuple(name for name, profile in PROVIDERS.items() if profile["path"])
    sync_parser.add_argument("--provider", action="append", choices=syncable, metavar="PROVIDER")
    sync_parser.add_argument("--target", default=None, help="optional shared target override")
    sync_parser.add_argument("--apply", action="store_true", help="install missing skills; never overwrite existing folders")
    doctor_parser = subparsers.add_parser("doctor", help="report installed agents and verified skill path support")
    doctor_parser.add_argument("--target", default=PROVIDER_PATH)
    args = parser.parse_args(argv)
    try:
        catalog = load_catalog()
        if args.command == "catalog":
            print(json.dumps(catalog, indent=2))
        elif args.command == "validate":
            print(f"Valid: {validate()} skills")
        elif args.command == "capabilities":
            validate_capabilities()
            print(json.dumps(load_capabilities(), indent=2))
        elif args.command == "list":
            for entry in select_entries(catalog, args.category):
                print(f"{entry['name']}\t{entry['category']}\t{entry['description']}")
        elif args.command == "search":
            query = args.query.casefold().split()
            results = [
                entry for entry in catalog["skills"]
                if all(
                    term in " ".join(
                        (
                            entry["name"],
                            entry["description"],
                            entry["category"],
                            (SKILLS_DIR / entry["name"] / "SKILL.md").read_text(
                                encoding="utf-8"
                            ),
                        )
                    ).casefold()
                    for term in query
                )
            ]
            for entry in results:
                print(f"{entry['name']}\t{entry['category']}\t{entry['description']}")
            if not results:
                print("No matching skills.")
        elif args.command == "install":
            if args.skill is not None:
                names = args.skill
            elif args.category:
                names = [entry["name"] for entry in catalog["skills"] if entry["category"] == args.category]
                if not names:
                    raise HubError(f"unknown or empty category: {args.category}")
            else:
                names = [entry["name"] for entry in catalog["skills"]]
            for path in install(names, args.target):
                print(f"Installed {path}")
        elif args.command == "update":
            names = args.skill if args.skill is not None else list(read_manifest(Path(args.target).expanduser())["skills"])
            if not names:
                print("No managed skills to update.")
            else:
                for path in update(names, args.target):
                    print(f"Updated {path}")
        elif args.command == "rollback":
            names = args.skill if args.skill is not None else list(read_manifest(Path(args.target).expanduser())["skills"])
            if not names:
                print("No managed skills to roll back.")
            else:
                for path in rollback(names, args.target):
                    print(f"Rolled back {path}")
        elif args.command == "uninstall":
            target = Path(args.target).expanduser()
            names = args.skill if args.skill is not None else list(read_manifest(target)["skills"])
            for path in uninstall(names, target):
                print(f"Uninstalled {path}")
        elif args.command == "sync":
            sync_providers(args.provider, args.target, apply=args.apply)
        elif args.command == "doctor":
            doctor(args.target)
    except (HubError, OSError, KeyError, TypeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
