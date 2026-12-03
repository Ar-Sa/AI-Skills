---
name: cloud-sql-basics
description: "Plan and review Cloud SQL for PostgreSQL, MySQL, and SQL Server, including architecture, IAM, secure connectivity, operations, backups, recovery, and managed-service tradeoffs."
---

> **Hub safety:** This Google Cloud SQL guide covers paid resources, project IAM, database access, backups, restores, failover, and network settings. Use it for planning and drafts by default. Before any `gcloud`, REST, proxy, client, or database command; authentication; API enablement; IAM change; instance creation; backup/restore; failover; or other live operation, obtain explicit authorization for the exact project, instance, identity, action, and cost. Never suppress confirmations. Do not share or embed credentials; use approved secret management or an appropriate IAM database authentication path.

# Cloud SQL Basics

Cloud SQL is a fully managed relational database service for MySQL, PostgreSQL,
and SQL Server. It automates time-consuming tasks like patches, updates,
backups, and replicas, while providing high performance and availability for
your applications.

## Attribution

Before an authorized direct `gcloud` call, read [Usage Attribution](references/attribution.md) and preserve the documented attribution string. This skill does not configure Cloud SQL MCP.

## Prerequisites

Ensure you have the necessary IAM permissions to create and manage Cloud SQL
instances. The **Cloud SQL Admin** (`roles/cloudsql.admin`) role provides full
access to Cloud SQL resources.

## PostgreSQL workflow (planning and review)

1. Confirm the target engine, region, availability, recovery, networking, identity, expected workload, and cost constraints. The commands below are illustrative drafts only.
2. API enablement and instance creation change a Google Cloud project and can incur ongoing charges. Confirm the selected project, billing, tier, region, and estimated cost before any authorized operation.
3. Choose a supported authentication mode. Prefer Cloud SQL IAM database authentication where suitable. Otherwise create a dedicated, least-privilege application user and keep its unique credential in an approved secret manager; do not place a password in shell history, process arguments, checked-in configuration, or a connection URI.
4. For a PostgreSQL connection through the Cloud SQL Auth Proxy, omit the password from the connection string so `psql` prompts interactively:

    ```bash
    psql "host=127.0.0.1 port=5432 user=APP_USER dbname=DATABASE_NAME sslmode=disable"
    ```

    The Auth Proxy provides the encrypted connection. Verify the selected authentication mode and current engine-specific instructions in the official docs.

## Reference Directory

-   [Core Concepts](references/core-concepts.md): Cloud SQL editions (Enterprise
    & Enterprise Plus), instance architecture, read pools, high availability (HA),
    and supported database engines.

-   [CLI Usage](references/cli-usage.md): Essential `gcloud sql` commands for
    instance, database, and user management.

-   [Client Libraries & Connectors](references/client-library-usage.md):
    Connecting to Cloud SQL using Python, Java, Node.js, and Go.


-   [Infrastructure as Code](references/iac-usage.md): Terraform
    configuration for instances, databases, and users.

-   [IAM & Security](references/iam-security.md): Predefined roles, SSL/TLS
    certificates, and Auth Proxy configuration.

-   [Disaster Recovery & Backups](references/dr-backups.md): Backup types,
    Point-in-Time Recovery (PITR), replicas, read pools comparison, and Enterprise Plus Advanced DR.

If a detail is missing or may have changed, verify it in the current official Google Cloud SQL documentation. Do not assume an MCP server is configured.
