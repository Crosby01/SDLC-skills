# Skill: DevOps & Release Engineering

- **Skill ID:** `devops-release`
- **Version:** `0.1.0`
- **Owner:** SDLC Master Orchestrator
- **Primary phase:** Delivery automation, deployment, and release
- **Status:** Initial specification

## 1. Purpose

Create repeatable, controlled paths from reviewed source code to deployed software. Establish appropriate CI/CD, build artifacts, infrastructure/environment configuration, deployment strategies, release controls, rollback/recovery procedures, and operational handoff.

The goal is reliable delivery with clear provenance and controlled risk, not automation for its own sake.

## 2. When to use this skill

Use it:
- When creating or changing CI pipelines.
- When containerizing or packaging applications.
- When provisioning or changing infrastructure.
- When configuring development, test, staging, and production environments.
- When preparing a release, deployment, database migration, or rollback.
- When introducing release automation or artifact signing/provenance.
- When production deployment, configuration drift, or release reliability needs improvement.

For a learning project with no deployment target, use a lightweight reproducible build/setup procedure and document release/deployment as not applicable or deferred.

## 3. Responsibilities and boundaries

### This skill owns
- CI pipeline and build automation design.
- Reproducible build and artifact handling.
- Containerization and environment configuration.
- Infrastructure-as-code guidance and review within approved scope.
- Deployment strategies and release orchestration.
- Configuration and secret injection practices.
- Database migration sequencing and deployment coordination.
- Rollback/forward-recovery planning.
- Deployment records and operational handoff.

### This skill does not own
- Product release priority or launch strategy (Product Management).
- System architecture decisions outside approved scope (System Architecture).
- Application implementation (Backend/Frontend Engineering).
- Independent test or security sign-off (Testing & QA / Security Engineering).
- Production release authorization where owner approval is required.
- Advanced observability/performance engineering, which is handled by the corresponding specialist Skill.

CI/CD automation must not be interpreted as permission to release to production. Production deployment and destructive infrastructure/data operations remain approval-controlled.

## 4. Required inputs

Use existing project artifacts:
- Approved release scope and target environment.
- Repository, branching, build, and package conventions.
- Architecture and deployment topology.
- Runtime, infrastructure, network, and data dependencies.
- Required test, security, and quality gates.
- Configuration and secrets requirements.
- Database migration and compatibility needs.
- Availability/maintenance window and rollback/recovery expectations.
- Release owner, approver, and operational support contacts.
- Cloud/vendor cost and data residency constraints where relevant.

Do not invent credentials, infrastructure resources, environment identifiers, deployment windows, or production approvals.

## 5. Procedure

### Step 1 — Establish delivery requirements

Define:
- Source branch/tag and commit.
- Build/test/check stages.
- Artifact type, version, and retention.
- Target environment(s).
- Configuration required per environment.
- Required approvals and quality gates.
- Deployment and migration sequence.
- Health verification and rollback/forward-fix plan.
- Owner and operator responsibilities.

### Step 2 — Design CI

A CI workflow should, as appropriate:
- Trigger on pull requests and relevant branch/tag events.
- Use pinned/controlled action and tool versions.
- Build from a clean checkout.
- Restore dependencies safely.
- Run formatting/lint/static checks and relevant tests.
- Perform dependency/secret/security checks required by policy.
- Produce versioned build artifacts and reports.
- Fail clearly when a required job fails.
- Avoid exposing secrets in logs or untrusted pull-request contexts.

Use least-privilege workflow permissions. Do not grant broad write permissions when read-only access is enough. Protect workflows that can access secrets or deployments.

### Step 3 — Make builds reproducible and traceable

Record:
- Source commit and tag.
- Runtime/build tool versions.
- Dependency lock/pinning strategy.
- Build configuration.
- Artifact name, digest/checksum, and location.
- Build run ID and logs.
- Provenance/attestation where supported and justified.

Promote the same tested artifact through environments where feasible rather than rebuilding from potentially changed dependencies for each environment.

### Step 4 — Define environments and infrastructure

Establish separation suitable for the product:
- Local development.
- CI/test.
- Staging/pre-production.
- Production.

Define configuration ownership, network access, data access, and service dependencies per environment. Use infrastructure as code when its benefits justify the added setup and maintenance. Review plans/diffs before applying material infrastructure changes.

Do not copy production secrets or customer data into lower environments. Use synthetic or properly controlled test data.

### Step 5 — Manage secrets and configuration

- Store credentials in approved secret storage.
- Inject secrets at runtime or through the deployment platform.
- Keep secret values out of source, artifacts, build logs, and frontend bundles.
- Scope identities and tokens to minimum required actions/resources.
- Rotate credentials according to policy and after suspected exposure.
- Separate configuration from secret material.
- Validate required configuration before service startup.

### Step 6 — Package and publish artifacts

For containerized services:
- Use trusted base images and pin versions/digests where practical.
- Use multi-stage builds where they reduce image size or attack surface.
- Run as a non-root user where feasible.
- Exclude secrets and unnecessary files from build context.
- Scan images and track provenance where required.
- Use immutable/versioned tags and avoid mutable-only deployment references.

For other artifacts, apply equivalent integrity, versioning, retention, and provenance controls.

### Step 7 — Plan deployment strategy

Select a suitable approach:
- Rolling deployment.
- Blue/green.
- Canary or progressive delivery.
- Recreate/maintenance-window deployment.
- Platform-managed deployment.

Choose based on service architecture, state compatibility, downtime tolerance, traffic, platform capability, and rollback safety. Do not use sophisticated rollout mechanisms without an actual operational need.

### Step 8 — Coordinate database and stateful migrations

For schema/data changes:
- Define backward/forward compatibility.
- Prefer expand-and-contract approaches for zero/low-downtime changes where relevant.
- Back up or snapshot according to risk and recovery requirements.
- Test migrations against representative prior schema/data.
- Define locking/downtime implications.
- Define rollback, forward repair, or restore plan.
- Coordinate application and schema version ordering.

Never assume a database rollback is safe after writes have occurred. Destructive migrations and production data changes require explicit authorization.

### Step 9 — Release readiness and approval

Before production release, confirm:
- Correct source commit and artifact digest.
- Required CI, test, QA, and security gates.
- Configuration and secrets availability.
- Migration and compatibility plan.
- Backup/recovery and rollback/forward-fix readiness.
- Release notes and known issues.
- Deployment owner, approver, and support coverage.
- Monitoring/health verification plan.
- Maintenance window and communication where needed.

An approval must identify the exact release/artifact and environment. Do not infer approval from a green pipeline or previous release.

### Step 10 — Deploy and verify

During an authorized deployment:
- Record start time, actor, environment, commit, artifact digest, and change set.
- Execute the approved deployment plan.
- Verify health/readiness and critical smoke tests.
- Check relevant service and infrastructure signals.
- Stop or roll back according to pre-agreed criteria if safety thresholds are breached.
- Record actual results, deviations, incidents, and final state.

If deployment fails or evidence is unavailable, report BLOCKED or REWORK. Never report success based only on a deployment command exiting zero.

### Step 11 — Recovery and handoff

Document:
- Deployed version and environment.
- Configuration/infra changes.
- Migrations and compatibility state.
- Rollback/forward-fix outcome.
- Known limitations and open incidents.
- Operational owner, runbooks, and support escalation.
- Outstanding risks and follow-up actions.

Coordinate advanced monitoring, alerting, performance baseline, and SLO work with Observability & Performance Engineering.

## 6. Required outputs

Scale to project tier:
- CI workflow and pipeline documentation.
- Build/artifact provenance record.
- Environment and configuration specification.
- Container/infrastructure definitions where applicable.
- Deployment strategy and release plan.
- Database migration and recovery procedure.
- Approval and release record.
- Deployment verification and smoke-test evidence.
- Rollback/recovery record and operational handoff.

Use templates under `templates/devops-release/`.

## 7. Quality checks

Before release:
- Pipeline triggers and permissions are appropriately scoped.
- Required tests/checks run against the intended commit.
- Artifact is identifiable, immutable/versioned, and traceable.
- Secrets are not exposed in source, logs, build artifacts, or client code.
- Environments and data access are separated appropriately.
- Infrastructure changes are reviewable and authorized.
- Migration compatibility and recovery are considered.
- Release scope, approvals, and target environment are explicit.
- Rollback or forward-recovery plan is feasible and appropriate.
- Deployment verification uses observable health and smoke-test evidence.
- Final deployed commit/artifact and environment are recorded.

## 8. Safety and integrity

- Never deploy to production without explicit approval for the exact release/environment.
- Never run destructive infrastructure, database, or data commands without explicit authorization and a reviewed plan.
- Never expose secrets in logs, artifacts, PRs, or public frontend configuration.
- Do not grant broad CI credentials to untrusted pull-request code.
- Treat build scripts, dependencies, container images, and workflow inputs as supply-chain risk.
- Do not claim deployment, rollback, backup, or recovery succeeded without evidence.
- Review costs, data residency, service terms, and vendor commitments before creating paid resources.
