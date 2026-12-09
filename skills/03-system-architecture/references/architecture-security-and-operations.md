# Architecture Security and Operations

## Security and trust boundaries

Map where trust changes:
- Browser/mobile client to public API.
- Public API to internal services.
- Application to data store.
- Service-to-service calls.
- CI/CD and deployment identities.
- Third-party integrations and AI providers.
- Tenant or organization boundaries.

For each boundary, identify identity, authorization, validation, encryption, logging, rate/abuse protection, and failure responsibilities as relevant.

Authentication answers who is calling. Authorization answers what that identity can do to which resource. Design both explicitly.

## Data protection

Document:
- Data categories and sensitivity.
- Minimum data necessary.
- Data owner and access model.
- Encryption and key/secret management responsibilities.
- Retention, deletion, export, and backup implications.
- Audit requirements and sensitive-log exclusions.
- External processing and data residency concerns.

Do not include actual credentials or real customer records in diagrams or documents.

## Resilience and failure design

For critical dependencies, record:
- Expected failure modes.
- Timeout and retry rules.
- Idempotency and duplicate handling.
- Circuit breaking or load shedding where appropriate.
- Fallback/degraded behavior.
- Recovery and reconciliation.
- Ownership and alert path.

Retries must be bounded and safe. Avoid retry storms and duplicate side effects.

## Operational architecture

For production systems, address as appropriate:
- Environments, deployment units, configuration, and secrets.
- Health/readiness checks.
- Logs, metrics, traces, dashboards, and alert ownership.
- Backup schedules and restore verification.
- Capacity, scaling, and cost visibility.
- Rollback, disaster recovery, and incident response.
- Runbooks and support ownership.

The chosen tools are project-specific; these concerns must not be omitted merely because a product is small.

## Security review boundary

Architecture-level threat identification does not replace a specialist security review, penetration test, compliance assessment, or legal review when those are required. Record who owns each follow-up and which gate will verify it.
