---
name: software-engineering
description: Design, implement, debug, or improve application code and software architecture.
license: MIT
---

# Software engineering

Use when a task involves application code, APIs, architecture, data, infrastructure, or technical debt.

## Workflow

1. Establish the user-visible outcome, repository conventions, supported runtime, and relevant tests before changing code.
2. Trace the existing behavior and interfaces. Prefer the smallest complete change; preserve compatibility unless a breaking change is requested.
3. Design around explicit data contracts, failure modes, access boundaries, and operational constraints. Avoid adding dependencies when standard tools suffice.
4. Implement incrementally. Keep secrets out of source, validate untrusted input at boundaries, and avoid logging sensitive data.
5. Run focused tests and existing format, lint, or build checks. Inspect the final diff for unrelated changes.

## Output

Summarize the change, affected interfaces, checks run and their results, and remaining assumptions or risks. Do not claim tests passed unless they were run.
