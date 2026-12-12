---
name: azure-container-apps-deploy
description: Plan and deploy an existing web app or API to Azure Container Apps with Azure Database for PostgreSQL Flexible Server, including secure identity, networking, revisions, checks, and rollback.
license: MIT
---

# Deploy an app to Azure Container Apps and PostgreSQL

Use this skill when preparing or carrying out a deployment of an existing web app/API to Azure Container Apps (ACA) with Azure Database for PostgreSQL Flexible Server. Pair with `azure-container-apps` and `azure-database-postgresql` for service-specific reference material when those skills are available.

## Workflow

1. **Inspect the application.** Identify language/runtime, existing Dockerfile or build workflow, app listen port, health endpoints, database driver/auth support, migrations, persistent state, required environment settings, and current deployment. Preserve a working deployment path if one exists.
2. **Agree on the target shape.** Record Azure subscription and tenant, region, resource group, ACA environment, registry, ingress and domain/TLS needs, database version/tier/HA, backups/RPO, connection volume, expected scale, data residency, and budget. Prefer reusing existing resources. Identify unanswered choices; label assumptions in the plan.
3. **Prepare a reviewable plan first.** Show resources to create/change, names, networking, identity and RBAC, estimated cost inputs, migration steps, validation, and rollback. Use read-only inspection commands only before authorization. Provisioning, exposing an endpoint, changing firewall/network settings, migrations, or other Azure writes require explicit user authorization.
4. **Make the container ready.** Reuse project conventions. Build a reproducible image; run as non-root where supported; bind to the configured container port on all interfaces; handle SIGTERM; externalize state; and define meaningful startup/readiness probes. Keep credentials out of source, image layers, command history, and logs.
5. **Connect the database safely.** Prefer private networking when available and appropriate; otherwise narrowly constrain public access and require TLS. Use a user-assigned managed identity with Microsoft Entra authentication when supported by the app's PostgreSQL driver and token-refresh strategy. Create a least-privilege database role separately: assigning Azure identity does not itself grant SQL permissions. If the app cannot use Entra auth, store the password in Azure Key Vault and reference it through the container app's managed identity; never put it in plain environment-variable values.
6. **Deploy in stages.** Use an existing Azure Container Apps environment and registry where possible. For a new environment, explicitly list all resources and recurring charges. Pin the deployed image by immutable tag or digest. Configure only non-secret settings as ordinary environment variables; connect secrets through Key Vault references. Use ACA revisions and a controlled traffic shift for production.
7. **Handle schema change safely.** Back up or confirm restore points first. Use backward-compatible expand/migrate/contract steps when old and new revisions may overlap. Run migrations as a deliberate, observable step with rollback limits documented; never assume a database rollback is safe after writes.
8. **Verify and recover.** Check revision health, ingress/TLS, startup and application logs, readiness endpoint, database connectivity, and a non-destructive smoke test. If unhealthy, shift traffic to the prior healthy revision and inspect logs. State whether database changes limit rollback.
9. **Close out.** Report resources and configuration changed, image identifier, revision and URL, validation performed, cost/resource ownership notes, and rollback steps. Do not delete resources or data as cleanup without separate explicit authorization.

## Deployment command notes

`az containerapp up` can build/publish an image and create supporting Azure resources. Treat it as a write operation with possible charges: inspect its current CLI reference, prepare a concrete plan, and run it only after explicit authorization. Prefer separate infrastructure and application deployment steps for production so networking, identity, database, and costs are reviewable independently. Never place real credentials in command examples or shell arguments.

## Current references

- [Deploy with `az containerapp up`](https://learn.microsoft.com/azure/container-apps/containerapp-up)
- [Azure Container Apps security](https://learn.microsoft.com/azure/container-apps/security)
- [Manage secrets in Azure Container Apps](https://learn.microsoft.com/azure/container-apps/manage-secrets)
- [Deploy a Python app with Container Apps and PostgreSQL](https://learn.microsoft.com/azure/developer/python/tutorial-deploy-python-web-app-azure-container-apps-02)
- [Microsoft Entra authentication for Azure Database for PostgreSQL](https://learn.microsoft.com/azure/postgresql/flexible-server/concepts-azure-ad-authentication)
- [Azure Database for PostgreSQL Flexible Server networking](https://learn.microsoft.com/azure/postgresql/network/concepts-networking)

Verify service behavior, CLI syntax, and regional availability against current Microsoft documentation before a deployment. This skill provides a deployment plan/workflow; it is not evidence that the target app is Azure-ready or that resources were deployed.
