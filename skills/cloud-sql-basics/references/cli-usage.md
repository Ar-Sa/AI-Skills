# Cloud SQL CLI Usage

The `gcloud sql` command group is used to manage Cloud SQL instances and
related resources.

## Basic Syntax

```bash
gcloud sql [GROUP] [COMMAND] [FLAGS]
```

## Essential Commands

### Instance Management

- **Create a primary instance:**

  ```bash
  gcloud sql instances create my-instance \
      --database-version=POSTGRES_18 \
      --edition=ENTERPRISE \
      --cpu=2 \
      --memory=7680MiB \
      --region=us-central1 \
      --ssl-mode=ENCRYPTED_ONLY \
      --enable-point-in-time-recovery \
      --database-flags=cloudsql.iam_authentication=on
  ```

- **Create a read pool (Enterprise Plus):**

  Creates a multi-node load-balanced read pool connected to a primary instance.

  ```bash
  gcloud sql instances create my-read-pool \
      --master-instance-name=my-instance \
      --instance-type=READ_POOL_INSTANCE \
      --edition=ENTERPRISE_PLUS \
      --tier=db-perf-optimized-N-2 \
      --node-count=2 \
      --no-assign-ip
  ```

- **Create a read replica:**

  Creates an individual single-node read replica.

  ```bash
  gcloud sql instances create my-replica \
      --master-instance-name=my-instance
  ```

- **List instances:**

  ```bash
  gcloud sql instances list
  ```

- **Describe an instance or read pool:**

  ```bash
  gcloud sql instances describe my-instance
  ```

- **Restart an instance:**

  ```bash
  gcloud sql instances restart my-instance
  ```

### Database and User Management

- **Create a database:**

  ```bash
  gcloud sql databases create my-db --instance=my-instance
  ```

- **Create an IAM database user (Recommended):**

  ```bash
  gcloud sql users create user-email@example.com \
      --instance=my-instance \
      --type=CLOUD_IAM_USER
  ```

- **Create a built-in user with a password:** Use the Cloud Console or an approved secret-management workflow so the password is not placed in shell history or exposed as a process argument. Do not paste secrets into commands, connection strings, or skill examples.

### Operations and Backups

- **List operations:**

  ```bash
  gcloud sql operations list --instance=my-instance
  ```

- **Create a backup:**

  ```bash
  gcloud sql backups create --instance=my-instance
  ```

- **Restore from a backup:**

  - *To the same instance that took the backup:*
    ```bash
    gcloud sql backups restore backup_id --restore-instance=my-instance
    ```

  - *To a different target instance:*
    *(Requires `--backup-instance` to specify the source instance of the backup ID)*
    ```bash
    gcloud sql backups restore backup_id \
        --restore-instance=target-instance \
        --backup-instance=source-instance
    ```

## Common Flags

- `--project`: Specifies the Google Cloud project ID.

- `--region`: The region where the instance is located.

- `--edition`: Database edition (`ENTERPRISE` or `ENTERPRISE_PLUS`).

- `--tier`: Machine tier (e.g., `db-f1-micro`, `db-perf-optimized-N-2`).

- `--ssl-mode`: SSL enforcement mode (`ALLOW_UNENCRYPTED_AND_ENCRYPTED`, `ENCRYPTED_ONLY`, `TRUSTED_CLIENT_CERTIFICATE_REQUIRED`).

- `--database-flags`: Specifies database parameters (e.g., `cloudsql.iam_authentication=on`).

- `--tags`: Attaches Resource Manager tags (e.g., `tagKeys/123456789012=tagValues/987654321098`).

- `--format`: Changes output format (e.g., `json`, `yaml`).
