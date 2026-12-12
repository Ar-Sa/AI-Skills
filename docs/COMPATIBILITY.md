# Compatibility status

This project uses the portable Agent Skills directory format (`SKILL.md` plus optional supporting files). Format compatibility does not prove that a particular agent discovers, loads, or follows a skill.

## This Mac (runtime inventory checked 2026-12-02; skills synced 2026-12-12)

All 90 catalogued skills are installed in `~/.agents/skills/`. The following application versions were found locally: Codex CLI `0.171.0-alpha.13.2`, Freebuff Desktop `0.0.208`, and Meta Muse `14.1`. VS Code is installed as an editor; no Claude Code, Cursor, Gemini CLI, Ollama, or OpenCode executable/application was found in the checked common paths. Installation into the shared directory is verified; end-to-end model use is not.

| Agent or runtime | Status | Evidence |
| --- | --- | --- |
| Codex CLI `0.171.0-alpha.13.2` | Shared path installed; runtime discovery not exercised | OpenAI's Codex CLI skill installation documentation lists `~/.agents/skills/`; check the [Codex install guide](https://developers.openai.com/api/reference/cli). |
| Freebuff Desktop `0.0.208` | Shared path installed; runtime discovery not exercised | The official [Freebuff skills template](https://github.com/CodebuffAI/freebuff/blob/main/common/src/templates/initial-agents-dir/skills/README.md) documents `~/.agents/skills/` and on-demand loading. |
| Meta Muse `14.1` | Custom `SKILL.md` import unsupported by documented personal Muse app | Meta describes its personal Muse skills as built in and already available; see [How Muse works with skills](https://www.meta.com/help/superintelligence/2797651547267109/). Muse Code is a separate product and is not installed here. |
| Claude Code | Not detected; path mapped, runtime unverified | Hub can sync to `~/.claude/skills/`, following the [Skills CLI path table](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). No CLI/app detected here. |
| Cursor | Not detected; path mapped, runtime unverified | Hub can sync to `~/.cursor/skills/`, following the [Skills CLI path table](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). No app detected here. |
| Gemini CLI | Not detected; path mapped, runtime unverified | Hub can sync to `~/.gemini/skills/`, following the [Skills CLI path table](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). No CLI detected here. |
| OpenCode | Not detected; path mapped, runtime unverified | Hub can sync to `~/.config/opencode/skills/`, following the [Skills CLI path table](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). No CLI/app detected here. |
| GitHub Copilot | Not detected; path mapped, runtime unverified | Hub can sync to `~/.copilot/skills/`, following the [Skills CLI path table](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). No CLI detected here. |
| Windsurf | Not detected; path mapped, runtime unverified | Hub can sync to `~/.codeium/windsurf/skills/`, following the [Skills CLI path table](https://github.com/vercel-labs/skills/blob/main/docs/agents.md). No app detected here. |
| Ollama | Not found; model runtime would not provide skill loading by itself | No executable or app detected in the checked common paths. |
| VS Code | Editor found; skill discovery not verified | An editor installation alone does not identify an enabled agent runtime. |

The table is a research starting point, not a support guarantee. Test a harmless sample skill with the exact installed version before marking runtime discovery verified. The Vercel Skills CLI maintains a broader provider path table and may be evaluated as an optional adapter; this repository does not install it automatically.
