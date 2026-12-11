# Reusable Engineering Standards

Version: 0.1.0 (proposed)  
Status: Pre-release draft; not yet an approved published baseline  
Applies to: Projects unless an approved, documented exception exists

These are reusable defaults, not substitutes for product requirements. Apply them proportionately to the project's tier and risk. Project-specific requirements may add constraints. A deviation must record its reason, impact, risk, compensating controls, approver, and review/expiry date.

## 1. Engineering principles

- Prefer clear, maintainable technology over novelty.
- Choose the simplest architecture that satisfies verified requirements and foreseeable risk.
- Keep business logic appropriately separated from transport, persistence, and vendor-specific adapters.
- Make dependencies explicit and keep the dependency set minimal.
- Use supported, maintained versions. Check official documentation, release status, licence, security advisories, and compatibility before adoption.
- Record material architecture and technology decisions as ADRs.
- Never commit secrets, credentials, private keys, tokens, or production data.
- Provide reproducible local setup and environment configuration examples without real secrets.
- Avoid unnecessary abstractions, services, agents, and infrastructure.

## 2. Requirements and design

- Give requirements stable identifiers and trace them to source/rationale.
- Write acceptance criteria that can be verified.
- Identify security, privacy, accessibility, performance, reliability, and operational requirements where relevant.
- Link architecture decisions and implementation tasks to requirements.
- Record assumptions, constraints, dependencies, exclusions, and unresolved decisions.
- Research category-specific conventions rather than assuming one template fits every product.

## 3. Source control and collaboration

- Use Git with meaningful, focused commits.
- Prefer Conventional Commits unless a project defines another convention.
- Use feature branches and pull requests for reviewable changes.
- Keep default branches releasable; do not bypass required review or checks.
- PRs should describe intent, key changes, test evidence, risks, and migration/deployment considerations.
- Do not merge or release without the required approval.
- Protect mainline history and avoid force-pushing shared branches unless explicitly authorized and safely coordinated.

## 4. Code quality

- Follow the ecosystem's established formatting, linting, naming, and static-analysis conventions.
- Prefer small, cohesive modules and explicit interfaces.
- Handle errors intentionally; do not silently swallow exceptions.
- Validate untrusted input at system boundaries.
- Use safe output encoding and parameterized database access or equivalent safe mechanisms.
- Avoid logging secrets or sensitive personal data.
- Document public APIs, non-obvious decisions, and operational procedures.
- Refactor when it reduces meaningful complexity without obscuring delivery risk.

## 5. Testing and verification

Select test depth based on risk and tier:
- Unit tests for core logic and important edge cases.
- Integration tests for persistence, messaging, external adapters, and framework wiring.
- API/contract tests for externally consumed interfaces.
- End-to-end tests for critical user journeys where practical.
- Regression tests for fixed defects.
- Performance, resilience, accessibility, and security tests when required by risk.

Tests should be deterministic where reasonably possible. Isolate external services or use controlled test environments. A passing test suite is evidence only for the behavior it actually covers. Test normal paths, boundary values, failures, authorization, and relevant concurrency/duplicate scenarios.

## 6. Security and privacy

- Use least privilege for people, services, CI jobs, and tokens.
- Store secrets in an approved secret manager or environment-specific secret store; define rotation for production credentials.
- Use authentication and authorization appropriate to the threat model.
- Enforce server-side authorization; never rely only on client-side checks.
- Use parameterized database access and context-appropriate output encoding.
- Apply transport encryption and secure cookie/token practices where applicable.
- Classify data, minimize collection, define retention, and protect backups.
- Review dependencies, container images, permissions, and data flows for known risks.
- Define security incident and credential rotation procedures for production systems.
- Review external AI-provider data handling before sharing sensitive project information.

## 7. Data and APIs

- Define data ownership, integrity constraints, lifecycle, and retention.
- Use versioned, documented API contracts where appropriate.
- Validate inputs and return consistent, non-sensitive error responses.
- Use database migrations for schema evolution in persistent applications.
- Plan for backup and restore where data loss matters.
- Consider idempotency, pagination, rate limiting, concurrency, and compatibility for public or high-volume APIs.
- Specify timeout, retry, duplicate, and partial-failure behavior for external integrations.
- Do not claim exactly-once processing without a design that explains how it is achieved.

## 8. Delivery and operations

Apply as appropriate:
- CI for build, tests, lint, and security checks.
- Reproducible builds and dependency locking where supported.
- Docker or another reproducible runtime packaging method where useful.
- Environment separation and deployment configuration.
- Structured logs, metrics, traces, health checks, and actionable alerts for operated services.
- Rollback or forward-recovery plans for releases.
- Load/performance testing for meaningful traffic or latency requirements.
- Runbooks and ownership for production services.
- Backup and restore verification where persistent data and recovery obligations warrant it.

## 9. Technology selection

Do not choose a tool merely because it is popular or already familiar. Evaluate:
- Fit to requirements and team capability.
- Maturity, maintenance, ecosystem, documentation, and community.
- Security posture, update cadence, and known vulnerabilities.
- Licence and commercial terms.
- Total cost, operational burden, and vendor lock-in.
- Integration, migration, and exit cost.
- Performance and scalability evidence relevant to expected workload.

Record the chosen option, alternatives, trade-offs, evidence, assumptions, and approval where material. Include a no-new-dependency or existing-platform option where sensible.

## 10. Exceptions

An exception record must include:
- Standard being varied and affected project.
- Reason and requirement driving the exception.
- Risk introduced and affected users/data/systems.
- Compensating controls.
- Alternatives considered.
- Owner and explicit approval.
- Expiry, review date, or condition that ends the exception.

An exception is project-specific and does not silently change the central standard.
