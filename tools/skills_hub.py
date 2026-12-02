#!/usr/bin/env python3
"""Discover, validate, and safely install this repository's Agent Skills."""

import argparse
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog.json"
SKILLS_DIR = ROOT / "skills"
SKILL_ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")


class HubError(Exception):
    """A user-facing catalog or installation error."""


def load_catalog():
    try:
        catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise HubError(f"cannot read {CATALOG}: {exc}") from exc
    if not isinstance(catalog, dict) or not isinstance(catalog.get("skills"), list):
        raise HubError("catalog.json must contain a 'skills' array")
    return catalog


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
        if ":" not in line:
            raise HubError(f"{path}: invalid frontmatter field")
        key, value = line.split(":", 1)
        key, value = key.strip(), value.strip()
        if key in fields or key not in {"name", "description"} or not value:
            raise HubError(f"{path}: invalid or duplicate frontmatter field {key!r}")
        fields[key] = value
    if set(fields) != {"name", "description"}:
        raise HubError(f"{path}: frontmatter requires name and description")
    return fields


def validate():
    catalog = load_catalog()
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
        if not isinstance(entry["compatibility"], list) or not entry["compatibility"]:
            raise HubError(f"{name}: compatibility must be a non-empty array")
        if not isinstance(entry["permissions"], list):
            raise HubError(f"{name}: permissions must be an array")
        if not isinstance(entry["source"], dict) or not entry["source"].get("type"):
            raise HubError(f"{name}: source must include a type")
        skill_dir = SKILLS_DIR / name
        if skill_dir.is_symlink() or not skill_dir.is_dir():
            raise HubError(f"{name}: expected a real skill directory at {skill_dir}")
        metadata = read_frontmatter(skill_dir / "SKILL.md")
        if metadata["name"] != name:
            raise HubError(f"{name}: frontmatter name does not match catalog")
        if metadata["description"] != entry.get("description"):
            raise HubError(f"{name}: frontmatter description does not match catalog")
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


def install(names, target):
    catalog = load_catalog()
    by_name = {entry.get("name"): entry for entry in catalog["skills"]}
    if not names:
        raise HubError("select skills with --skill or --all")
    if len(set(names)) != len(names):
        raise HubError("duplicate skill selection")
    for name in names:
        if not isinstance(name, str) or not SKILL_ID.fullmatch(name) or name not in by_name:
            raise HubError(f"unknown skill: {name!r}")

    target = Path(target).expanduser()
    if target.exists() and target.is_symlink():
        raise HubError(f"refusing to install through symlink target: {target}")
    try:
        target.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise HubError(f"cannot create target {target}: {exc}") from exc
    if not target.is_dir() or target.is_symlink():
        raise HubError(f"target must be a real directory: {target}")

    destinations = [target / name for name in names]
    for destination in destinations:
        if destination.exists() or destination.is_symlink():
            raise HubError(f"refusing to overwrite existing path: {destination}")

    installed = []
    for name, destination in zip(names, destinations):
        source = SKILLS_DIR / name
        if source.is_symlink() or not source.is_dir():
            raise HubError(f"invalid skill source: {source}")
        for path in source.rglob("*"):
            if path.is_symlink():
                raise HubError(f"refusing skill containing symlinks: {path}")
        try:
            with tempfile.TemporaryDirectory(prefix=".skills-hub-", dir=target) as tmp:
                staging = Path(tmp) / name
                shutil.copytree(source, staging)
                staging.rename(destination)
            installed.append(str(destination))
        except OSError as exc:
            raise HubError(f"could not install {name}: {exc}") from exc
    return installed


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
    subparsers.add_parser("validate", help="validate catalog and skill metadata")
    install_parser = subparsers.add_parser("install", help="copy skills into a local directory")
    selection = install_parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--skill", action="append", metavar="NAME")
    selection.add_argument("--all", action="store_true")
    install_parser.add_argument("--target", default="~/.agents/skills")
    args = parser.parse_args(argv)
    try:
        catalog = load_catalog()
        if args.command == "catalog":
            print(json.dumps(catalog, indent=2))
        elif args.command == "validate":
            print(f"Valid: {validate()} skills")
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
            names = args.skill if args.skill is not None else [
                entry["name"] for entry in catalog["skills"]
            ]
            for path in install(names, args.target):
                print(f"Installed {path}")
    except (HubError, OSError, KeyError, TypeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
