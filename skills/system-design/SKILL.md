---
name: system-design
description: Design and review software architecture, service boundaries, APIs, and scalable system behavior.
license: MIT
---

# System design

Use for greenfield architecture, major changes, scalability planning, or architecture review.

## Workflow

1. Clarify user journeys, functional requirements, quality targets, workload, data sensitivity, deployment constraints, budget, and failure tolerance. Label estimates and unknowns.
2. Draw the request and data flows. Mark trust boundaries, state ownership, external dependencies, synchronous calls, and failure domains.
3. Compare the simplest viable architecture with alternatives. Explain tradeoffs in latency, consistency, availability, operability, cost, and team ownership.
4. Define service responsibilities, API contracts, persistence choices, data lifecycle, idempotency, retry limits, timeouts, and backpressure.
5. Plan observability, deployment, rollback, migrations, disaster recovery, and security controls as part of the design.
6. Identify assumptions that could invalidate the design and propose a small experiment or load test before irreversible commitments.

## Output

Provide a context diagram or text flow, component responsibilities, key contracts and data decisions, failure handling, operational plan, alternatives rejected, and open questions. Do not invent throughput requirements or claim a design is production-ready without evidence.
