---
name: database-engineering
description: Design, query, migrate, and tune relational databases with safe data and availability practices.
license: MIT
---

# Database engineering

Use for schema design, SQL review, query tuning, migrations, indexing, PostgreSQL, Redis, or vector data.

## Workflow

1. Establish the database engine and version, workload shape, data volume, consistency needs, retention rules, and availability constraints.
2. Model entities, keys, constraints, ownership, and lifecycle. Make nullability, uniqueness, units, time zones, and deletion semantics explicit.
3. Inspect query plans and representative parameters before recommending indexes or rewrites. Consider write cost, selectivity, lock behavior, and storage growth.
4. Design migrations to be observable and recoverable. Prefer expand, backfill, validate, and contract phases for live systems; estimate lock and replication impact.
5. Protect data with least-privilege roles, parameterized queries, encryption where appropriate, audited access, tested backups, and restore exercises.
6. Verify with representative correctness and performance checks. State the dataset, environment, and measurement limits.

## Output

Return schema or query changes, assumptions, migration and rollback steps, expected tradeoffs, and focused verification. Never run destructive data changes without explicit authorization or claim performance gains without measurements.
