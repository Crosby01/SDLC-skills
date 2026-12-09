# Release Approval, Verification, and Recovery

## Release plan

Record:
- Release ID, source commit, artifact digest, and target environment.
- Included changes and known issues.
- Required quality/security gates and evidence.
- Configuration and infrastructure changes.
- Database migrations and compatibility.
- Deployment sequence and estimated impact window if known.
- Verification/smoke tests.
- Rollback or forward-recovery procedure.
- Operator, approver, and communications/support owner.

## Approval integrity

Production approval must identify the exact artifact and environment. A previously approved plan does not automatically approve a changed commit or a different environment.

Do not infer approval from:
- A passing CI pipeline.
- A PR merge.
- A deployment button being available.
- A previous release.
- Silence or informal assumptions.

## Deployment verification

Use observable checks:
- Platform/deployment reports.
- Service health/readiness.
- Critical smoke tests.
- Database/migration compatibility checks.
- Relevant error and resource signals.
- Confirmation that the intended version is serving traffic.

A successful deployment command is not proof that users can use the service correctly.

## Recovery

Define:
- Rollback/forward-fix trigger conditions.
- Authorized decision-maker.
- Steps and expected duration where known.
- Data compatibility and restore requirements.
- Communications/incident escalation.
- Post-recovery verification.
- Evidence and lessons.

Never experiment with production recovery steps that were not authorized and reviewed.
