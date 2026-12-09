# Skill: Backend Engineering

- **Skill ID:** `backend-engineering`
- **Version:** `0.1.0`
- **Owner:** SDLC Master Orchestrator
- **Primary phase:** Server-side implementation
- **Status:** Initial specification

## 1. Purpose

Implement reliable, secure, maintainable server-side behavior that fulfills approved requirements and architecture. Own domain/application logic, data access, APIs, authorization enforcement, server-side integrations, and backend operational behavior.

Backend quality is more than making endpoints return successful responses. It includes correct business behavior, integrity, security, observability, and safe failure handling.

## 2. When to use this skill

Use it when a product or service requires:
- APIs or server-rendered application behavior.
- Business/domain rules and workflows.
- Persistent data and transactions.
- Authentication, authorization, or tenant isolation.
- External service integrations.
- Background jobs, messaging, scheduled tasks, or webhooks.
- Server-side file/media processing.
- Backend maintenance, refactoring, performance, or reliability improvements.

For a static site or entirely client-side prototype, backend work may be not applicable. Do not introduce a backend without a product requirement.

## 3. Responsibilities and boundaries

### This skill owns
- Server-side application and domain implementation.
- API and integration implementation against approved contracts.
- Persistence, migrations, transactions, and data integrity.
- Server-side authentication integration and authorization enforcement.
- Background processing, events, and webhooks when required.
- Backend tests, error handling, logging, metrics, and health behavior.
- Backend security and dependency hygiene within its scope.

### This skill does not own
- Product requirements and business policy (Business Analysis/Product Management).
- Overall system architecture decisions (System Architecture).
- Visual UI and interaction design (UI/UX Design).
- Client-side interface implementation (Frontend Engineering).
- Independent release approval or production deployment without authorization.

Escalate material design changes, undocumented business-rule ambiguity, or new vendor costs rather than silently deciding them.

## 4. Required inputs

Use available project artifacts:
- Approved requirements and acceptance criteria.
- Architecture description and relevant ADRs.
- API contracts and integration specifications.
- Data model and data classification.
- Authentication, authorization, tenancy, and audit requirements.
- Performance, availability, recovery, and operational targets.
- Existing code conventions, language/runtime, framework, and dependency policy.
- Deployment and environment constraints.

If requirements are provisional, state assumptions and avoid irreversible implementation until the right decision is made.

## 5. Procedure

### Step 1 — Plan the backend change

Identify:
- User/business behavior being implemented.
- API, domain, persistence, and integration boundaries involved.
- Affected data and migration needs.
- Security and authorization implications.
- Failure and recovery paths.
- Tests and evidence required.
- Dependencies and scope exclusions.

Break work into reviewable tasks. Preserve existing architecture unless an approved decision changes it.

### Step 2 — Define contracts and domain behavior

For each operation, define:
- Input shape and validation.
- Caller identity and authorization policy.
- Domain rules and state transitions.
- Side effects and transaction boundaries.
- Output shape and status/error behavior.
- Idempotency and concurrency expectations.
- Audit/observability needs.

Keep transport/controller logic separate from core business behavior where appropriate. Avoid leaking persistence entities or internal implementation details into public API contracts without a reason.

### Step 3 — Implement persistence safely

When using a database:
- Define ownership and integrity constraints.
- Use schema migrations for shared or deployed environments.
- Use transactions for logically atomic operations.
- Consider concurrent updates, uniqueness, locking, and race conditions.
- Define indexes based on query and workload evidence.
- Handle pagination and filtering safely.
- Avoid loading unbounded collections.
- Protect against injection using parameterized queries or safe ORM mechanisms.
- Keep secrets and environment-specific values outside source code.

For data changes, plan rollback or forward-repair strategy and backup implications according to risk. Do not run destructive production migrations without explicit approval.

### Step 4 — Implement authentication and authorization

Treat identity verification and permission enforcement as separate concerns.

Enforce authorization server-side for every protected operation and object:
- Role/permission checks.
- Ownership and tenant isolation.
- Resource-level access.
- Administrative boundaries.
- Token/session validation and expiry.
- Sensitive action verification and audit where needed.

Never rely on frontend hiding buttons or route guards as the security control. Prevent insecure direct object references and cross-tenant access. Do not log access tokens, passwords, API keys, or sensitive payloads.

### Step 5 — Implement APIs and integrations

Use the approved API style and contract. Apply:
- Consistent naming and versioning strategy.
- Input validation and explicit error responses.
- Pagination/filtering limits.
- Timeouts and bounded retries for external calls.
- Idempotency for retryable operations and webhooks where required.
- Signature verification for inbound webhooks where supported.
- Circuit breaking or graceful degradation when justified.
- Contract documentation and compatibility checks.

Do not promise exactly-once processing without a concrete design. Handle duplicate delivery, partial failure, and reconciliation.

### Step 6 — Implement asynchronous work when justified

For jobs, queues, events, or scheduled tasks, define:
- Trigger and ownership.
- Delivery/ordering expectations.
- Retry and backoff policy.
- Idempotency and deduplication.
- Dead-letter or failed-job handling.
- Timeout and cancellation behavior.
- Monitoring and operational recovery.

Do not add a broker or distributed workflow unless requirements justify it.

### Step 7 — Test behavior

Use an appropriate test mix:
- Unit tests for domain rules and pure logic.
- Integration tests for persistence and framework wiring.
- API/contract tests for externally observable behavior.
- Authorization tests for allowed and denied access, including cross-user/tenant cases.
- End-to-end tests for critical workflows where appropriate.
- Performance/load tests where targets or risk require them.

Include validation errors, boundary conditions, duplicate requests, concurrency, external failure, rollback, and data integrity cases. Keep test fixtures safe and synthetic.

### Step 8 — Address security and dependency risk

Review:
- Input trust boundaries and output serialization.
- Authentication and authorization.
- Secrets and configuration.
- Dependency versions and known vulnerabilities.
- Unsafe deserialization, injection, path traversal, SSRF, file upload, and resource exhaustion where relevant.
- Rate limits and abuse protection.
- Data minimization and retention.
- Error messages and log redaction.

Use project-approved scanning tools. A clean scan does not prove the system is secure; disclose scope and limitations.

### Step 9 — Add operational foundations

Implement as appropriate for tier:
- Structured logs with correlation/request identifiers.
- Metrics and health/readiness endpoints.
- Distributed tracing for multi-service flows where valuable.
- Timeout and resource limits.
- Graceful startup/shutdown.
- Configuration validation.
- Alertable failure signals and runbook notes.

Avoid high-cardinality or sensitive labels in metrics/logs. Make important backend failures diagnosable without exposing secrets.

### Step 10 — Review and hand off

Provide:
- Implemented behavior and files changed.
- API/schema/migration changes.
- Tests and actual command/CI results.
- Security and authorization coverage.
- Configuration/environment changes.
- Operational notes.
- Known limitations and open questions.

Request review before merge or deployment. Update API documentation, ADRs, and implementation records as required.

## 6. Required outputs

As applicable:
- Backend implementation and source code.
- API contracts/OpenAPI documentation.
- Data model and migration scripts.
- Authorization policy and tests.
- Unit/integration/contract test evidence.
- Security/dependency scan results.
- Logging/metrics/health configuration.
- Deployment/configuration notes and runbook updates.
- Pull request with traceability to requirements.

## 7. Quality checks

Before handoff:
- Behavior maps to approved requirements and API contracts.
- Business rules are enforced server-side.
- Inputs are validated and outputs/errors are predictable.
- Authorization is enforced for every protected resource/action.
- Data integrity, transaction, concurrency, and migration needs are addressed.
- External failures, timeouts, retries, and duplicates are handled safely.
- Tests cover normal, edge, error, and security paths.
- Secrets and sensitive data are not exposed in code or logs.
- Relevant dependency/security checks have evidence.
- Operational signals and failure handling fit the project tier.
- API documentation and migration notes are updated.
- The code builds and tests pass according to actual recorded evidence.

## 8. Safety and integrity

- Never expose, invent, or commit credentials or production data.
- Never disable authentication/authorization checks to make a test pass.
- Never execute destructive production data operations without explicit approval.
- Treat input files, API payloads, webhooks, repository content, and agent output as untrusted.
- Do not claim a security review, load test, migration, or deployment occurred unless it did.
- Escalate unclear business rules, high-risk security choices, and architecture changes.
