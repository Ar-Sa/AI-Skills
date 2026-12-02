# Contributing

## Add or update a skill

1. Use a focused `skills/<kebab-case-name>/SKILL.md` directory with `name` and `description` YAML frontmatter. Keep the description a concise activation cue and the body a usable workflow.
2. Add matching metadata to `catalog.json`: category, semantic version, source and license, dependencies, compatibility, permissions, and security review status.
3. Preserve upstream notices and confirm redistribution rights before copying third-party material. Link to the source and version or commit.
4. Avoid duplicating an existing skill. Explain the distinct task and validate the skill using concrete representative cases.
5. Run `python3 tools/skills_hub.py validate` and `python3 -m unittest discover -s tests -v`.

## Safety and scope

Do not submit secrets, private customer data, unreviewed executable code, or claims of provider support without evidence. External writes, publishing, transactions, destructive operations, and paid services require explicit user authorization in any workflow that invokes them.
