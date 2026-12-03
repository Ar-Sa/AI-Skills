---
name: code-review
description: Review code changes for correctness, regressions, security, maintainability, and test gaps.
license: MIT
---

# Code review

Use when reviewing a diff, pull request, design, or implementation for actionable defects.

## Workflow

1. Read the change and enough surrounding code to understand intended behavior, interfaces, and project conventions.
2. Prioritize demonstrable correctness defects, security risks, regressions, and missing critical tests. Trace relevant callers and failure paths.
3. Report findings first, ordered by severity. Each finding should identify a precise location, triggering condition, concrete impact, and a suggested fix.
4. Separate confirmed defects from questions and improvement suggestions. Avoid speculative findings, style-only feedback, and restating the diff.
5. If no actionable issues are found, say so and mention any untested area or limitation.

## Safety

Do not run untrusted code or access systems outside the authorized review scope. For security concerns, explain defensive impact and remediation without providing an operational exploitation workflow.
