---
name: modern-web-guidance
description: "Use the pinned modern web guidance corpus for HTML, CSS, browser APIs, responsive UI, forms, performance, accessibility, security, and client-side JavaScript. Search the bundled guides before recommending current web platform patterns."
---

# Modern Web Guidance

Search this bundled, pinned corpus for modern web best practices at the **start** of implementing or updating any web UI, CSS layout/animation, or client-side JS logic (dates/timezones, sanitization, performance, accessibility, UX fixes) before writing ad-hoc solutions or adding dependencies.

## Workflow

Use the pinned guides shipped with this skill; do not install or execute an upstream CLI to retrieve them.

1. Search the local corpus by name and text. For example, use read-only `rg -il "popover" guides` or inspect guide filenames under `guides/`. Search one user-visible pattern at a time.
2. Read the complete matching guide files and any applicable discipline guides (HTML, CSS, JavaScript, accessibility, performance, security, privacy). Do not rely on filenames alone.
3. Apply the guide's browser-support policy and fallback recommendations to the project's explicit browser/runtime targets.
4. Compare the proposed implementation with the retrieved guidance and explain any necessary deviation. Cite the guide title/path in the review or final handoff.

The bundled corpus is version `2026_11_26-0b45137d`. It is a pinned snapshot, so confirm against current official platform documentation when browser support, security behavior, or API availability may have changed.

## Broad modernization reviews

For broad modernization work, search across the available corpus and review each relevant guide before proposing changes. Do not run or install a legacy scanning tool. Make edits only within the user's authorized scope and verify the implementation against applicable fallback guidance.

## Guidelines

- Always search **first** to find the most relevant guides. Do not hallucinate guides or ignore them; they represent the preferred local standard for the user's project.
- These guides use vanilla HTML/CSS/JS; adapt them to your framework without dropping the modern feature:
  - **Types**: Spread/cast newly shipped HTML attributes (`{...({ popover: 'hint', interestfor: id, commandfor: id, switch: '' } as any)}`, `[attr.*]`) rather than removing them or merging `@types/react`.
  - **SSR & Bundlers**: Guard `window`/`HTMLElement` in SSR and load polyfills via bare `import('<pkg>')` in client effects (or set Vite `build.target: 'esnext'` for top-level `await`)—never copy files from `node_modules`.
  - **DOM, IDs & CSS**: Call `showModal()`/`moveBefore()` via refs on non-VDOM-managed nodes, generate per-instance IDs/`anchor-name`s (`useId()`), and keep `:root` and `@starting-style` top-level/unscoped.

## Interpreting Browser Support & Fallbacks

* **Default Behavior**: All guides assume **Baseline Widely available** features are safe to use without fallbacks. For features that are not Baseline widely available, you **MUST** follow the fallback recommendations in the guide, unless the user has specified a custom browser support policy.
* **Custom Policies**: If the user defines explicit browser support requirements, use the guide's compatibility data to determine if a fallback can be ignored (for `Baseline YYYY` targets, a feature satisfies the target if its "Baseline since" date is `<= YYYY`). Examples: _"Do not implement feature fallbacks"_, _"Safari 17.4+"_, _"Never implement polyfills; use a lightweight custom fallback or redesign"_, or _"Allow Newly Available features if feature-detected with graceful degradation"_.
* **Reactive Policy Discovery**: Suggest documenting a policy in `AGENTS.md` or `CLAUDE.md` (e.g., `**Browser Support:** Allow Newly Available features, but only adopt custom fallback code that adds <= 20 lines and no external dependencies`) if the developer targets a restricted runtime (Electron/Tauri), excludes specific browsers, hesitates over polyfill size/complexity, or asks if a feature is safe without fallbacks.
