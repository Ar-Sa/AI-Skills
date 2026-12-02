# AI Skills

A portable, curated library of task-specific instructions for AI agents. Skills use the [Agent Skills](https://agentskills.io/) directory format; the included Python CLI can search, validate, and install them into a local skills directory without third-party dependencies.

## Quick start

Requires Python 3.9 or newer. From a checkout:

```sh
python3 tools/skills_hub.py list
python3 tools/skills_hub.py search "pull request review"
python3 tools/skills_hub.py validate
python3 tools/skills_hub.py install --skill code-review
```

By default, installation copies a skill into `~/.agents/skills/`. Choose another destination with `--target`; install all catalogued skills with `--all`. Existing destination skill folders are never overwritten. Review a skill before enabling it in an agent, and only install skills from sources you trust.

The CLI manages files only. It does not configure or claim verified discovery by Codex, Claude Code, Freebuff, Muse, Ollama-based agents, or other providers. Provider discovery, Mac-specific integration, upstream skill research, and real-agent execution have not yet been verified.

## What is included

- `skills/`: original, modular skills covering each initial requested category.
- `catalog.json`: machine-readable skill metadata and compatibility/security status.
- `tools/skills_hub.py`: standard-library-only list, search, validate, catalog, and install commands.
- `tests/`: focused tests for catalog validation and safe installation behavior.

All current skills are original, instruction-only content. They do not bundle third-party scripts, MCP servers, external services, or credentials. Investment, compliance, security, and publishing skills include explicit verification and authorization boundaries.

## Commands

```sh
python3 tools/skills_hub.py catalog                 # print catalog JSON
python3 tools/skills_hub.py list --category seo     # filter by category
python3 tools/skills_hub.py search "customer churn" # search skill names, metadata, and instructions
python3 tools/skills_hub.py validate                # check catalog and skill metadata
python3 tools/skills_hub.py install --all --target ./installed-skills
```

Run the test suite with:

```sh
python3 -m unittest discover -s tests -v
```

## Add a skill

Create `skills/<kebab-case-name>/SKILL.md` with YAML frontmatter containing a `name` and concise `description`, followed by useful task instructions. Add a matching entry to `catalog.json` with its category, version, provenance, license, dependencies, compatibility, permissions, and review status. Keep instructions scoped and actionable; don't include secrets or claim a capability that has not been tested. Run `python3 tools/skills_hub.py validate` and the unit tests before submitting.

## License and roadmap

Original repository content is licensed under MIT; the license of every future third-party skill must be recorded individually and its redistribution terms checked before inclusion. No third-party skills have been imported.

This is a tested starter library, not a completed universal integration. Local agent discovery, synchronization/adapters, rollback/update management, CI security and license automation, and the remaining acceptance evidence still need implementation and platform-specific verification. Never publish credentials, private skills, or local configuration.
