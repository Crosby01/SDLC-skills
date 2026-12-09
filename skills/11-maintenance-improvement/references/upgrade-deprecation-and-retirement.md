# Upgrade, Deprecation, and Retirement Planning

## Upgrade assessment

Before changing a major dependency, runtime, database, or platform:
- Verify supported versions and maintenance policy from official sources.
- Review release notes, migration guides, advisories, and breaking changes.
- Check compatibility across application code, plugins, build tools, infrastructure, data, and integrations.
- Identify schema/data changes and API behavior changes.
- Assess operational support, cost, performance, and vendor lock-in.
- Define staged migration, test, rollback/forward-fix, and backup options.
- Agree owner, window, and approval for material changes.

## Staged migration

Prefer small, observable steps where feasible:
1. Inventory usage and dependencies.
2. Build compatibility tests and a migration rehearsal.
3. Apply compatible preparatory changes.
4. Upgrade a controlled environment.
5. Run regression, security, and operational verification.
6. Roll out under the approved release process.
7. Monitor and validate after rollout.
8. Remove temporary compatibility only after the agreed transition period.

The right sequence depends on the ecosystem and data model. This is a planning pattern, not a universal migration procedure.

## Deprecation

A deprecation plan should identify:
- Deprecated API/component/product and all known consumers.
- Replacement or migration path.
- Communication owner and notice requirements.
- Compatibility/support window.
- Usage measurement and transition tracking.
- Security, privacy, and contractual impacts.
- Final shutdown condition and approval.

## Product/service retirement

Before retirement:
- Confirm business/product owner decision.
- Identify user impact, contractual obligations, and communications.
- Export or migrate data where approved.
- Apply retention, legal hold, archival, and deletion policies.
- Revoke service credentials and integrations safely.
- Stop scheduled jobs, queues, webhooks, and traffic.
- Back up or preserve records where required.
- Deprovision infrastructure and recurring services only with approval.
- Verify that no dependent service still needs the retiring system.
- Record completion evidence and residual obligations.

Never assume data deletion, account closure, or vendor contract cancellation is authorized by a technical decommissioning task.
