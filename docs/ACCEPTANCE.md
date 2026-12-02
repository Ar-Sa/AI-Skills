# Acceptance status

Snapshot: 2026-12-02. A passing catalog or install check proves file-level behavior only; it does not prove that a model discovered or correctly used a skill.

| Criterion | Status | Evidence and remaining scope |
| --- | --- | --- |
| All requested broad categories have a starting skill | **PASS** | The 13 broad categories in the brief each have at least one relevant skill; the catalog groups them into 18 narrower categories. Detailed subcategory gaps remain and are tracked in [COVERAGE.md](COVERAGE.md). |
| Upstream provenance, immutable pins, licenses, metadata, and local Markdown links | **PASS** | `python3 tools/skills_hub.py validate` passes all 87 skills and validates the MCP candidate catalog. Upstream skill packages retain their per-skill `LICENSE.txt` and `UPSTREAM.md`; local links are checked. Static acquisition review does not certify upstream factual correctness. |
| Installer, update, rollback, removal, symlink defense, metadata migration | **PASS** | 26 local unit tests pass, including symlinked ancestors with `..`, unmanaged-folder preservation, content and metadata-only rollback, malformed rollback metadata, rejecting credential fields from MCP entries, and dry-run provider path mapping. Upstream updates are still from the current checkout; there is no remote update checker. |
| Central installation on this Mac | **PASS** | 87 managed skill folders are in `~/.agents/skills/`; all installed file hashes match this checkout. `sync --provider codex --provider freebuff` reports 0 missing, conflicts, modified skills, or available updates. Four recently adapted skills have retained rollback snapshots. |
| Codex and Freebuff skill discovery and execution | **BLOCKED** | Both products are detected and document the shared `~/.agents/skills/` path. No representative skill was invoked in either runtime. Freebuff desktop UI verification was unavailable because Computer Use permission was not granted; Freebuff runtime loading can also depend on `includeHomeSkills` configuration. |
| Other provider path mappings | **PARTIAL** | The hub can dry-run and sync to directories documented by the [Skills CLI provider matrix](https://github.com/vercel-labs/skills/blob/main/docs/agents.md) for Claude Code, Cursor, Gemini CLI, OpenCode, Copilot, and Windsurf. These mappings are not provider-authoritative compatibility claims; no corresponding runtime was detected or tested. Ollama is a model runtime and needs a separate agent layer. Muse's documented personal app does not support custom file-based skills. |
| Representative real tasks, skill selection/composition, conflict behavior, and provider failure recovery | **BLOCKED** | No live agent execution or behavior evaluation has been completed. Imported scripts were statically reviewed where applicable; they were not run as part of acquisition. |
| GitHub CI/CD and public installation from the remote repository | **BLOCKED** | Local validation and unit tests pass. No CI run was triggered for this unpushed checkout, and installation from the public GitHub URL remains to be verified in CI or a clean environment. |
| Comprehensive bulk PR | **BLOCKED** | Work is still in progress on the existing `codex/skills-hub-foundation` branch. No publication or merge has occurred. |
| MCP capability catalog | **PASS** | `capabilities.json` contains three reviewed official candidates with release identifiers where available, transport, auth method, credential variable names, permissions, and security notes. The hosted GitHub candidate is explicitly identified as an unpinned hosted service. Validation rejects credential fields. No server was installed, configured, or runtime-tested. |
| Provider-specific MCP configuration adapters | **FAIL** | No provider configuration adapter is implemented. No credentials or private provider configuration were added. |

## Current local evidence

- Catalog validator: `Valid: 87 skills`.
- Unit suite: 26 tests pass on Python 3.9.6.
- Local installation: 87 managed folders; source/content hash comparison passes.
- Shared-path synchronization: dry run reports no drift.
- Provider health report explicitly states that discovery and skill execution are unverified.
- MCP capability metadata validation passes; candidates remain uninstalled and unconfigured.
