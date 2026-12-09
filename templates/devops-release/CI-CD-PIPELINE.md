# CI/CD Pipeline Design

- Project/repository:
- Pipeline owner:
- Version/date:
- CI/CD platform:
- Source branch/tag conventions:

## Triggers
- Pull requests:
- Mainline commits:
- Release tags:
- Manual/approved triggers:

## Pipeline stages
| Stage | Jobs/checks | Required? | Permissions/secrets | Artifact/evidence |
|---|---|---|---|---|

## Security controls
- Workflow permissions:
- Third-party actions/plugins pinning:
- Untrusted PR handling:
- Secret access:
- Dependency/secret/image scans:
- Artifact integrity/provenance:

## Build and artifact
- Toolchain versions:
- Dependency lock strategy:
- Artifact format:
- Version/tag:
- Digest and storage:
- Retention:

## Deployment
- Target environments:
- Required approvals:
- Deployment identity:
- Smoke tests:
- Rollback/forward recovery:

## Failure handling
- Required failures:
- Retry policy:
- Notifications/owners:
- Manual recovery:

## Validation and evidence
- Pipeline run:
- Source commit:
- Test/check report:
- Known limitations:
