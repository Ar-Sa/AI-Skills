# Routing

Keep the semantic and interaction contract framework-agnostic first. Then use the current official documentation for the chosen framework or component library to implement it; do not assume a universal framework or library.

| Situation | Route |
|---|---|
| Hugo template architecture, theme-wide layout, or CMS rendering | [product-design](../../product-design/SKILL.md) and relevant project documentation |
| Stakeholder evidence and validation | [product-design](../../product-design/SKILL.md) |
| Product scope, priority, or rationale | [product-design](../../product-design/SKILL.md) |
| User-facing behavior, task flows, state/recovery models, or engineering UX handoff | [product-design](../../product-design/SKILL.md); keep accessibility conformance depth here |
| Browser platform behavior | WHATWG HTML in `source-index.md` |
| ARIA roles/pattern contracts | WAI-ARIA 1.2 and APG in `source-index.md` |
| Framework-specific component API | Current official documentation after requirements are defined |

Do not route to a library merely because it advertises accessibility. Confirm its behavior against the user task and target browser/AT support.
