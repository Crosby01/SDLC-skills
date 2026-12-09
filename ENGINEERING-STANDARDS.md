# Reusable Engineering Standards

Version: 0.1.0-draft  
Status: Proposed baseline; owner approval required before adoption as a permanent release.

These are reusable defaults, not substitutes for product requirements. Apply them proportionately to the project's tier and risk. A project may propose an exception with rationale, impact, compensating controls, and owner approval.

## 1. General

- Prefer clear, maintainable, boring technology over novelty.
- Keep business logic separate from transport, persistence, and vendor-specific adapters.
- Make dependencies explicit and keep the dependency set minimal.
- Use supported, maintained versions. Check official documentation, release status, licence, security advisories, and compatibility before adoption.
- Record material architecture and technology decisions.
- Never commit secrets, credentials, private keys, tokens, or production data.
- Provide reproducible local setup and environment configuration examples without real secrets.

## 2. Requirements and design

- Give each requirement a stable identifier.
- Write acceptance criteria that can be verified.
- Identify security, privacy, accessibility, performance, reliability, and operational requirements where relevant.
- Link architecture decisions and implementation tasks to requirements.
- Record assumptions, exclusions, and unresolved decisions.

## 3. Source control and collaboration

- Use Git with meaningful, focused commits.
- Prefer Conventional Commits unless a project defines another convention.
- Use feature branches and pull requests for reviewable changes.
- Keep default branches releasable; do not bypass required review or checks.
- PRs should describe intent, key changes, test evidence, risks, and migration/deployment considerations.
- Do not merge or release without the required approval.

## 4. Code quality

- Follow the ecosystem's established formatting, linting, naming, and static-analysis conventions.
- Prefer small, cohesive modules and explicit interfaces.
- Handle errors intentionally; do not silently swallow exceptions.
- Validate untrusted input at system boundaries.
- Avoid logging secrets or sensitive personal data.
- Document public APIs, non-obvious decisions, and operational procedures.
- Refactor when it reduces meaningful complexity without obscuring delivery risk.

## 5. Testing

Select test depth based on risk and tier:
- Unit tests for core logic and important edge cases.
- Integration tests for persistence, messaging, external adapters, and framework wiring.
- API/contract tests for externally consumed interfaces.
- End-to-end tests for critical user journeys where practical.
- Regression tests for fixed defects.
- Performance, resilience, accessibility, and security tests when required by risk.

Tests must be deterministic where reasonably possible. Isolate external services or use controlled test environments. A passing test suite is evidence only for the behaviour it actually covers.

## 6. Security and privacy

- Use least privilege for people, services, and tokens.
- Store secrets in an approved secret manager or environment-specific secret store.
- Use secure authentication and authorization appropriate to the threat model.
- Enforce server-side authorization; never rely only on client-side checks.
- Use parameterized database access and safe output encoding.
- Apply transport encryption and secure cookie/token practices where applicable.
- Classify data, minimize collection, define retention, and protect backups.
- Review dependencies and container images for known vulnerabilities.
- Define security incident and credential rotation procedures for production systems.

## 7. Data and APIs

- Define data ownership, integrity constraints, and retention.
- Use versioned, documented API contracts where appropriate.
- Validate inputs and return consistent, non-sensitive error responses.
- Use database migrations for schema evolution in persistent applications.
- Plan for backup and restore where data loss matters.
- Consider idempotency, pagination, rate limiting, and concurrency for public or high-volume APIs.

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

## 9. Technology selection

Do not choose a tool merely because it is popular or already familiar. Evaluate:
- Fit to requirements and team capability.
- Maturity, maintenance, ecosystem, documentation, and community.
- Security posture and update cadence.
- Licence and commercial terms.
- Total cost, operational burden, and vendor lock-in.
- Integration and migration cost.
- Performance and scalability evidence relevant to the expected workload.

Record the chosen option, alternatives, trade-offs, evidence, and approval where material.

## 10. Exceptions

An exception record must include the standard, project, reason, risk introduced, compensating controls, owner, approval, and expiry/review date. An exception is project-specific and does not silently change the central standard.
