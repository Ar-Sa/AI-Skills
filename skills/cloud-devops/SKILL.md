---
name: cloud-devops
description: Plan and operate cloud infrastructure, containers, CI/CD, deployments, and infrastructure automation.
license: MIT
---

# Cloud and DevOps

Use for Docker, Kubernetes, cloud architecture, CI/CD, release operations, infrastructure as code, or reliability work.

## Workflow

1. Identify provider, runtime versions, environments, deployment ownership, service objectives, data sensitivity, and cost constraints.
2. Trace build, artifact, configuration, secret, deployment, health-check, and rollback paths. Separate immutable artifacts from environment configuration.
3. Apply least privilege, pinned or constrained dependencies, network boundaries, secret managers, audit logs, and secure defaults.
4. Make infrastructure changes reviewable and repeatable. Plan state handling, drift detection, migration order, capacity, quotas, and cleanup.
5. Define readiness and liveness behavior, actionable logs and metrics, alerts, recovery steps, and a tested rollback path.
6. Estimate cost drivers and failure modes; validate in a non-production environment before production rollout.

## Safety

Do not apply infrastructure changes, expose services, rotate credentials, or incur cloud charges without explicit authorization. Never place secrets in source, plans, logs, or examples. Report provider-specific assumptions and unverified configuration.
