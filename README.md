# AI Skills Hub

A portable collection and manager for reusable [Agent Skills](https://agentskills.io/specification). The library currently contains 90 skills: 22 original workflows and 68 vetted upstream skills with pinned commits, per-skill licenses, and provenance.

## Quick start

Requires Python 3.9 or newer and no Python packages. From a checkout:

```sh
python3 tools/skills_hub.py list
python3 tools/skills_hub.py search "pull request review"
python3 tools/skills_hub.py validate
python3 tools/skills_hub.py install --skill code-review
```

By default, installation copies skills into `~/.agents/skills/`. Install one or more selected skills with repeated `--skill`, or the full catalog with `--all`. Existing skill folders are never overwritten. The hub records file hashes in `.skills-hub-manifest.json`; `uninstall` removes only unchanged folders it installed and preserves modified skills.

```sh
python3 tools/skills_hub.py install --all
python3 tools/skills_hub.py uninstall --skill seo
python3 tools/skills_hub.py update --skill code-review
python3 tools/skills_hub.py rollback --skill code-review
```

`sync` defaults to the shared Codex and Freebuff path. It can also target skill directories documented by the Skills CLI provider matrix for Claude Code, Cursor, Gemini CLI, OpenCode, Copilot, and Windsurf. Sync is dry-run by default and preserves conflicts; these path mappings do not verify native discovery or execution. `doctor` reports runtime presence and evidence without claiming skill use. See the [compatibility status](docs/COMPATIBILITY.md) and test the exact agent version before relying on discovery.

## Contents

- `skills/`: modular skills across the requested domains. Third-party skills retain their own license, source commit, and upstream notice; see [upstream research](docs/UPSTREAM_RESEARCH.md).
- `azure-container-apps-deploy`: deployment workflow for Azure Container Apps with Azure Database for PostgreSQL; pairs with the two pinned official Microsoft Azure skills in the catalog.
- `catalog.json`: searchable metadata for category, version, provenance, license, dependencies, compatibility, permissions, and security review.
- `capabilities.json`: reviewed MCP server candidates with release pins, credential variable names, transport, and permission notes. It is metadata only; servers are not installed or configured automatically.
- [Acceptance status](docs/ACCEPTANCE.md) and [coverage backlog](docs/COVERAGE.md): evidence, limits, and remaining acquisition work.
- `tools/skills_hub.py`: standard-library CLI for listing, searching, validation, installation, and safe removal.
- `tests/`: installer and catalog tests.
- `.github/workflows/validate.yml`: catalog validation, tests, and secret scanning.

Optional scripts inside upstream skills are not installed as dependencies or executed by the hub. `mcp-builder` evaluation can launch an MCP server and call the Anthropic API. `webapp-testing` can launch user-supplied shell commands and automate local pages. `skill-creator` evaluation invokes Claude CLI, may incur usage charges, writes temporary project files, and its review viewer can stop a process on its port. Inspect and authorize any effects before use.

## Commands

```sh
python3 tools/skills_hub.py catalog
python3 tools/skills_hub.py capabilities
python3 tools/skills_hub.py list --category software-engineering
python3 tools/skills_hub.py search "customer churn"
python3 tools/skills_hub.py validate
python3 tools/skills_hub.py install --skill seo --skill code-review --target ./skills
python3 tools/skills_hub.py install --category software-engineering
python3 tools/skills_hub.py install --all --target ./skills
python3 tools/skills_hub.py update --all
python3 tools/skills_hub.py rollback --skill code-review
python3 tools/skills_hub.py uninstall --skill seo --target ./skills
python3 tools/skills_hub.py uninstall --all --target ./skills
python3 tools/skills_hub.py sync --provider codex --provider freebuff  # dry run
python3 tools/skills_hub.py sync --provider codex --apply
python3 tools/skills_hub.py sync --provider cursor  # mapped-path dry run
python3 tools/skills_hub.py sync --provider cursor --apply
python3 tools/skills_hub.py doctor
```

Run validation and tests:

```sh
python3 tools/skills_hub.py validate
python3 -m unittest discover -s tests -v
```

## Contributing and licensing

Follow [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). Original content is MIT licensed. Upstream skills remain governed by their individual licenses; do not assume the repository MIT license replaces those terms. No credentials, account settings, or local configuration belong here.

## Current limits

This is an active foundation, not a finished universal ecosystem. Local installation is verified; agent discovery and execution are not. `update` refreshes from this checkout’s catalog and retains one rollback snapshot per skill in `.skills-hub-backups`; it refuses locally modified skills and a second update until rollback consumes that snapshot. Remote upstream update checks and end-to-end skill behavior evaluation remain on the work list. MCP candidates are cataloged only; no server has been installed or configured. Compatibility claims stay unverified until tested with the actual agent and installed version.
