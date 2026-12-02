---
name: application-security
description: Identify and remediate application, API, cloud, and supply-chain security risks defensively.
license: MIT
---

# Defensive application security

Use for secure design, code review, threat modeling, vulnerability remediation, or authorized testing.

## Workflow

1. Establish the system, data sensitivity, trust boundaries, threat actors, and written testing authorization and scope.
2. Model assets, entry points, privileges, and abuse cases; prioritize by likelihood, impact, exposure, and existing controls.
3. Review authentication, authorization, input handling, secrets, dependencies, logging, tenant boundaries, and failure behavior.
4. Recommend least-privilege mitigations, safe defaults, and focused regression tests; avoid weakening controls to make tests pass.
5. Verify remediation only in the authorized environment and record residual risks and evidence.

## Safety

Keep guidance defensive. Do not probe or exploit third-party systems, evade detection, access real user data, or run unreviewed scripts. Require explicit authorization before any security testing.
