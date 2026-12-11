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


## Controlled decommissioning execution

A retirement request is not permission to destroy resources. Create a retirement record using `schemas/retirement.schema.yaml` and `templates/maintenance-improvement/RETIREMENT-PLAN.md`. Complete consumer/dependency discovery and user/contract review before authorization. Obtain explicit project-owner approval for the scope and execution window. Data deletion additionally requires data-owner approval and confirmed legal-hold clearance; infrastructure deprovisioning requires explicit approval. Persistent data requires an approved disposition and backup/restore decision. Inventory credentials, jobs, queues, webhooks, traffic routes, shared resources, and recurring vendor services.

Do not perform destructive steps while required ownership, approval, consumer, retention, legal-hold, or recovery information is missing or blocked. Execute only approved actions, log each actor/action/time/evidence, and obtain independent shutdown verification. Mark retirement complete only when the completion checks in the schema and template are satisfied. Record residual retention, contractual, security, and operational obligations with owners and dates.
