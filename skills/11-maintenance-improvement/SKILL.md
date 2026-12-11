# Skill: Maintenance & Continuous Improvement

- **Skill ID:** `maintenance-improvement`
- **Version:** `0.1.0`
- **Owner:** SDLC Master Orchestrator
- **Primary phases:** Post-release operations, lifecycle maintenance, feedback, and continuous improvement
- **Status:** Initial specification

## 1. Purpose

Keep software useful, secure, supportable, understandable, and economically maintainable after its initial delivery. Establish a deliberate lifecycle for maintenance work, dependency and platform health, technical debt, compatibility, incident learning, improvement proposals, and eventual deprecation or retirement.

Maintenance is not merely fixing bugs when they appear. It is the recurring work that prevents a product's technical condition and operating risk from silently deteriorating.

## 2. When to use this skill

Use it:
- After a product or service enters use, even if the initial maintenance plan is lightweight.
- During routine maintenance or technical health reviews.
- When dependencies, runtimes, frameworks, databases, hosting platforms, certificates, or vendor services approach end of support.
- When security advisories or compatibility changes require coordinated updates.
- After incidents, recurring defects, customer support patterns, or operational degradation.
- When technical debt, fragile modules, obsolete interfaces, or delivery friction accumulate.
- When considering a major upgrade, refactor, migration, deprecation, or product retirement.
- During scheduled retrospectives and continuous improvement reviews.

A prototype may have a short maintenance disposition or be intentionally disposable. Record the expected support/lifecycle horizon and deletion/retirement considerations where relevant.

## 3. Responsibilities and boundaries

### This skill owns
- Maintenance strategy and recurring technical health reviews.
- Dependency/runtime/platform lifecycle tracking and upgrade planning.
- Technical debt and maintainability issue records.
- Incident and escaped-defect learning coordination.
- Improvement proposals and measurable follow-up.
- Compatibility, deprecation, supportability, and retirement planning.
- Maintenance status, risks, ownership, and review cadence.

### This skill collaborates with
- **Product Management:** business value, outcome impact, roadmap priority, and customer communication.
- **Business Analysis:** user impact, workflow changes, and revised requirements.
- **Project Intelligence:** current support status, upgrade paths, alternatives, and vendor lifecycle research.
- **System Architecture:** compatibility, migration, refactoring, and system evolution decisions.
- **Testing & QA:** regression strategy, verification, and defect trends.
- **Security Engineering:** vulnerability prioritization, patch expectations, and risk verification.
- **DevOps & Release:** safe rollout, migration sequencing, backup/recovery, and release records.
- **Observability & Performance:** service health trends, incident signals, performance regressions, and reliability evidence.
- **Engineering:** implementation, refactoring, patching, documentation, and operational fixes.

### This skill does not own
- Product strategy or final product roadmap priority.
- Acceptance of security, legal, contractual, or operational risk.
- Unilateral production change, deployment, vendor purchase, or decommissioning.
- Incident command or public/customer communications without delegated authority.
- QA sign-off for its own unverified changes.
- Automatic adoption of every new framework, version, or tool release.

Maintenance identifies and structures work; the authorized owner decides priority and approves material risk, scope, cost, and lifecycle decisions.

## 4. Required inputs

Use existing product artifacts:
- Project manifest, tier, owners, support expectations, and pinned baseline.
- Product roadmap and approved outcomes.
- Architecture, ADRs, dependencies, runtime, infrastructure, and data stores.
- Release/deployment history and migration records.
- Defect, support, incident, and security finding history.
- Telemetry, SLO/performance trends, and capacity risks.
- Dependency manifests, lockfiles, software bills of materials where available, and vendor support policies.
- Technical debt register and prior improvement commitments.
- Backup/restore, continuity, and decommissioning constraints.
- Contractual, privacy, regulatory, data-retention, and licensing requirements identified by appropriate owners.

If ownership, support horizon, or risk is unclear, record the gap and request a decision rather than assuming that the system can be safely abandoned or upgraded.

## 5. Procedure

### Step 1 — Establish lifecycle and ownership

Record:
- Product/service owner and technical maintainer.
- Support level and expected response path.
- Deployment and operating environments.
- Maintenance windows or change constraints.
- Dependency and vendor responsibilities.
- Data retention, backup, and restore obligations.
- Expected lifecycle horizon and end-of-life triggers.

A system without a named maintainer is an operational risk. Escalate ownership gaps before assuming routine updates will happen.

### Step 2 — Create a maintenance baseline

Review:
- Runtime/language/framework versions and support status.
- Direct and transitive dependencies.
- Database, cache, queue, and storage versions.
- Hosting, container base images, OS, certificates, and external services.
- Build pipelines, developer tooling, and deployment workflows.
- Known vulnerabilities, outages, deprecated APIs, and compatibility constraints.
- Test coverage and ability to reproduce builds.
- Documentation, runbooks, access, and operational knowledge.

Use current official vendor/project lifecycle sources for support and end-of-life claims. Record source and check date. Do not infer that a version is supported simply because it still installs.

### Step 3 — Build and maintain a work register

Record maintenance items with:
- Stable identifier and type (dependency, platform, technical debt, defect trend, resilience, performance, documentation, compatibility, or lifecycle).
- Affected component and product version.
- Evidence/source and date observed.
- User/business/operational/security impact.
- Likelihood, urgency, and time sensitivity.
- Options and estimated effort/impact where known.
- Owner, status, target/review date, and dependencies.
- Required approvals and verification method.

Keep technical debt visible without automatically labeling it as a defect. Record the consequence of leaving it unresolved and the reason it exists.

### Step 4 — Prioritize through product and risk governance

Provide decision-ready recommendations using:
- Security or support end dates.
- Exploitability and exposure, coordinated with Security Engineering.
- User impact and service health.
- Failure probability and blast radius.
- Cost of delay and future change friction.
- Compatibility, migration, and rollback risk.
- Opportunity cost and available capacity.
- Contractual, regulatory, and vendor constraints.

Separate urgency from value and effort. Product Management/owner determines roadmap priority; security and legal obligations may impose mandatory timelines that must be escalated rather than traded away informally.

### Step 5 — Plan routine maintenance and upgrades

For an upgrade, patch, refactor, or migration:
- Confirm supported target versions using authoritative sources.
- Review release notes, migration guides, breaking changes, and known advisories.
- Check runtime, library, database, platform, and plugin compatibility.
- Identify data/schema and API compatibility.
- Define staged changes, feature flags, and rollback/forward-fix strategy.
- Plan tests and environments.
- Define backup and restore requirements where state is affected.
- Estimate effort, cost, downtime, and operational impact.
- Obtain approval for material scope, cost, data, or production changes.

Do not make broad dependency upgrades as an unreviewed batch when the risk and diagnosis would be difficult to isolate.

### Step 6 — Execute controlled maintenance

Coordinate with the appropriate engineering Skills:
- Use focused changes and reviewable branches/PRs.
- Keep lockfiles and dependency provenance current.
- Apply security patches according to approved severity/response policy.
- Preserve compatibility and API contracts.
- Update documentation and runbooks.
- Add tests for regressions and previously escaped defects.
- Run applicable security, QA, and deployment gates.
- Deploy only through approved DevOps procedures.

Never replace a version merely because it is newer. Validate compatibility, support, security, and project constraints.

### Step 7 — Learn from incidents and recurring defects

Coordinate a blameless, evidence-based review for significant incidents or recurring failures:
- What was expected and what happened?
- What user/system impact is supported by evidence?
- What was the timeline and detection path?
- Which contributing conditions enabled the incident?
- Which controls worked, failed, or were missing?
- How effective were alerts, runbooks, recovery, and communication?
- Which changes could reduce recurrence or improve recovery?

Distinguish confirmed facts, hypotheses, and unknowns. Focus on system conditions and corrective actions rather than assigning blame.

Create follow-up actions with an owner, due/review date, success measure, and verification path. Do not close actions solely because a ticket exists.

### Step 8 — Manage technical debt and continuous improvement

For each candidate improvement:
- Describe the current condition and evidence.
- Explain the ongoing cost/risk or delivery friction.
- Identify users, components, and changes affected.
- Compare remediation options, including leaving it as-is.
- Estimate effort and migration/regression risk.
- Define an observable outcome and verification method.
- Record product/engineering owner and priority decision.

Possible signals include rising change failure, repeated incidents, long lead time, high defect recurrence, fragile modules, manual release steps, dependency age, and support burden. Metrics are diagnostic aids, not targets to game.

### Step 9 — Review deprecation and retirement

When software, dependencies, APIs, or products become obsolete:
- Identify consumers, data, integrations, contractual obligations, and owners.
- Research supported replacements and migration paths.
- Define notices, timelines, compatibility windows, and transition support.
- Plan export, archival, retention, deletion, credential revocation, and infrastructure shutdown.
- Assess security and privacy implications.
- Obtain product, legal/compliance, security, and operational approvals as relevant.
- Verify that traffic, jobs, credentials, backups, and dependencies are safely retired.

Do not delete production data or terminate paid/contracted services without explicit authorization.

### Step 10 — Report lifecycle health and improve the system

Report:
- Current maintenance/support status.
- Upcoming end-of-support and lifecycle dates.
- Open critical maintenance/security/compatibility items.
- Incident and defect trends.
- Technical debt and agreed improvement actions.
- Completed upgrades and verification evidence.
- Deferred work, risk owner, and revisit date.
- Changes proposed for reusable Skills or standards.

Submit central Skill/standard changes through the governed proposal and review process. Use `templates/maintenance-improvement/SKILL-CHANGE-PROPOSAL.md` and validate against `schemas/skill-change-proposal.schema.yaml`. Preserve source evidence, distinguish facts from hypotheses, assess generalizability and pinned-baseline impact, and add a regression case. Submit implementation through a feature branch and pull request with CI evidence. Require explicit approval from an owner other than the proposer/implementer before merge. A merged change does not automatically publish a new baseline. Product-specific fixes do not automatically change the central baseline.

## 6. Required outputs

Scale to product tier:
- Maintenance ownership and lifecycle plan.
- Dependency/platform support inventory.
- Technical debt and maintenance work register.
- Upgrade/patch plan and compatibility assessment.
- Incident review and corrective action records.
- Improvement proposal and outcome measurements.
- Deprecation/retirement plan where applicable.
- Maintenance health report and next review actions.

Use templates under `templates/maintenance-improvement/`.

## 7. Quality checks

Before handoff:
- Maintainer, support owner, and expected lifecycle are identified.
- Support/EOL claims have current authoritative sources and check dates.
- Dependencies and platforms have an update/support review.
- Maintenance items include evidence, impact, owner, and status.
- Priority decisions are made by authorized product/security/legal owners as applicable.
- Upgrades include compatibility, data, test, and recovery considerations.
- Changes pass applicable QA/security/release gates.
- Incident actions address contributing system conditions and have measurable completion criteria.
- Technical debt recommendations explain their cost and trade-offs.
- Deprecation includes consumers, data, retention, and shutdown controls.
- Residual risks and deferred work are visible with owners and revisit dates.

## 8. Safety and integrity

- Never run unreviewed production upgrades, migrations, deletions, or shutdown actions.
- Do not accept risk on behalf of Product, Security, Legal, or service owners.
- Do not remove data, logs, backups, accounts, or credentials without authorization and retention review.
- Do not assume an unsupported dependency is safe because it is currently functioning.
- Do not upgrade production dependencies without compatibility tests and a recovery plan.
- Preserve incident evidence and protect sensitive information in postmortems.
- Treat third-party support statements, vulnerability claims, and agent recommendations as evidence to validate.
- Do not silently change pinned central Skill baselines for existing projects.


## 12. Retirement and decommissioning safeguards

When a product/service is to be retired, use the retirement record and plan. Treat the request as authority to assess and prepare, not as authorization to delete data, revoke credentials, close accounts, cancel vendors, or deprovision infrastructure. Require explicit owner approval, data-owner approval and legal-hold clearance for deletion, explicit infrastructure approval, dependency/consumer checks, backup/restore evidence where persistent data matters, controlled execution logs, and independent shutdown verification. Stop when ownership, scope, approval, retention, or dependency status is unresolved.