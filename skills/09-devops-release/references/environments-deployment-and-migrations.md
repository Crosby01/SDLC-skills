# Environments, Deployment, and Database Migrations

## Environment separation

Define purpose and access for:
- Local development.
- Automated test/CI.
- Staging/pre-production.
- Production.

Use distinct credentials and appropriate data boundaries. Production data should not be copied to lower environments without an approved privacy-preserving process.

## Configuration

Document:
- Configuration keys and descriptions.
- Whether a value is public, non-secret, or secret.
- Required environments.
- Safe defaults and validation.
- Owner and rotation process for secrets.
- Changes requiring restart or redeployment.

Never store secret values in the repository. Frontend environment variables are generally public if bundled into client code.

## Deployment strategy selection

Consider:
- Downtime tolerance.
- Number of instances and traffic routing.
- Stateful session/data compatibility.
- Backward/forward compatibility of old and new versions.
- Health checks and readiness.
- Rollback feasibility and data migration state.
- Platform capabilities and operational capacity.

A simple rolling/recreate deployment may be safer than blue/green or canary when the platform cannot support reliable traffic control and verification.

## Database migration strategy

For compatible changes, a sequence may be:
1. Expand schema in a backward-compatible way.
2. Deploy application compatible with old and new schema.
3. Backfill or migrate data safely.
4. Switch reads/writes after verification.
5. Remove obsolete schema only after the compatibility window and approval.

Test migrations against prior versions and representative datasets. Consider locks, index creation, transaction duration, and traffic impact.

## Rollback versus forward repair

Rollback may be unsafe after irreversible data changes or new writes. Define whether each failure requires:
- Application rollback.
- Configuration rollback.
- Forward-fix.
- Data restore/reconciliation.
- Traffic disablement or degraded mode.

Document decision conditions and who may authorize recovery.
