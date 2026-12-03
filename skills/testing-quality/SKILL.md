---
name: testing-quality
description: Plan and perform focused software testing across unit, integration, end-to-end, API, accessibility, and visual behavior.
license: MIT
---

# Testing and quality assurance

Use when choosing coverage, debugging a failure, validating a change, or improving test reliability.

## Workflow

1. Define the behavior and risk to verify, including relevant users, boundaries, failure modes, and regressions.
2. Choose the lowest test level that gives credible coverage; add broader integration or end-to-end checks for cross-component contracts and critical journeys.
3. Use representative fixtures and deterministic clocks, identifiers, and network behavior. Avoid production secrets and live side effects.
4. Check both expected outcomes and important invalid, empty, unauthorized, timeout, retry, and recovery cases.
5. Run focused checks, capture exact commands and results, and distinguish a test failure from an environment or setup failure.
6. Remove flaky timing assumptions and isolate shared state; do not weaken assertions merely to make a suite pass.

## Output

Provide a risk-to-test map, commands and observed results, uncovered cases, and a recommendation for broader regression coverage. Do not claim that unrun or simulated tests passed.
