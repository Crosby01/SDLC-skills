# Quality Gate Policy

Version: 0.1.0  
Status: Initial specification; reconciled draft

## 1. Purpose

Quality gates are evidence-based decision points. They prevent the orchestrator from treating incomplete or unverified work as complete. Gate depth is selected by project tier and risk.

## 2. Outcomes

- **PASS:** every required check passed and evidence is current, accessible, and relevant to the evaluated commit/artifact.
- **REWORK:** one or more required checks failed and can be addressed.
- **BLOCKED:** a required decision, permission, dependency, environment, or external input is unavailable.

Optional checks may be skipped only when the gate definition permits it. Their status must remain visible. Required checks cannot be waived by the agent performing the work.

## 3. Gate definition requirements

Every gate should define:
- Stable gate ID, version, name, stage, and applicable tiers.
- Preconditions and scope.
- Required and optional checks.
- Check method: command, test, evidence file, human review, or external system.
- Explicit pass condition and expected evidence.
- Evidence freshness, commit/artifact, and environment where relevant.
- Timeout and safe execution constraints for commands.
- Failure handling and responsible role.
- Any required owner approval or waiver policy.

Commands must be safe, bounded, and appropriate to the repository. Never execute destructive or production-impacting commands without explicit authorization.

See `schemas/gate.schema.yaml` for the gate definition contract.

## 4. Evidence rules

- Capture command, exit code, timestamp, environment, and relevant output for executable checks.
- Link test reports, screenshots, review records, scan reports, API specifications, deployment checks, or other evidence.
- Evidence must identify the commit SHA or artifact version it evaluates.
- Do not infer a pass from a code review, a claim in chat, or the existence of a test file.
- Re-run checks after relevant changes.
- Mark unavailable evidence as BLOCKED, not PASS.
- Distinguish test coverage from correctness; coverage alone is not a quality verdict.
- Distinguish agent self-reported results from independently collected or verified evidence.

## 5. Typical gate families

Adapt these to the project:
1. Intake readiness: problem, users, goals, scope, constraints, and tier.
2. Requirements readiness: traceable requirements and testable acceptance criteria.
3. Research readiness: current sources, alternatives, trade-offs, and proposed decisions.
4. Product readiness: strategy, outcomes, MVP/scope, metrics, and owner decision.
5. Architecture readiness: context, key decisions, data/security concerns, operational design.
6. UX/UI readiness: user journeys, responsive states, accessibility considerations, and design review evidence.
7. Implementation readiness: agreed plan, interfaces, dependencies, and branch/repository setup.
8. Backend/frontend verification: builds, tests, lint/static analysis, API/contract checks.
9. Security readiness: threat/risk review, dependency and secret scanning, authorization checks as applicable.
10. Release readiness: deployment plan, migration/rollback, configuration, and approvals.
11. Operational readiness: health checks, logs/metrics/alerts, runbooks, recovery, and ownership as applicable.
12. Completion: documentation, known issues, handover, and retrospective.
13. Performance and reliability readiness: representative workload evidence, bottleneck/capacity findings, health signals, and approved service objectives where applicable.
14. Ongoing lifecycle health: named maintainer, dependency/platform support inventory, open maintenance/security risks, incident actions, and review date.
15. Retirement/decommissioning readiness: owner approval, consumer/dependency checks, data export/retention/deletion authority, credential revocation, and verified shutdown plan.
16. Project governance readiness: accountable owner, tier rationale, lifecycle/maintenance ownership where operational, and evidence for every mandatory minimum control.

Operational and lifecycle gates may recur after release; they are not one-time launch checks. A service objective must have an explicit SLI definition, measurement source, evaluation window, owner, target type, and approval state. A missing or unapproved target must be reported as such, not silently converted into a default SLO. Maintenance and retirement gates must identify the accountable owner and any data, contractual, security, or operational approval still required.

## 6. Human review and waivers

Human review is required when:
- A requirement or design decision is materially ambiguous.
- Product direction, material cost, vendor, licence, data handling, or risk changes.
- A subjective outcome cannot be reliably evaluated by an automated check.
- A risk waiver or gate override is requested.
- The approval policy in `ORCHESTRATOR.md` requires owner authorization.

A reviewer must record the scope reviewed, result, issues, evidence, and date. A reviewer should not approve their own unverified claim as evidence.

A waiver must not be silently treated as a PASS. Record it as an approved exception with scope, rationale, risks, compensating controls, approver, and expiry/review condition. A waiver cannot bypass a legal, contractual, or safety obligation.

## 7. Gate run record

Store each run under the product repository's `quality/evidence/` area. Record:
- `gate_id` and `gate_version`.
- `project_id` and evaluated `commit_sha` or artifact version.
- Result and timestamp.
- Environment and execution context.
- Each check's expected and actual outcome.
- Command, exit code, and relevant output for executable checks.
- Evidence paths/URLs.
- Skipped checks and approved rationale.
- Blockers, defects, and remediation owner.
- Reviewer/approver where applicable.

Use `templates/quality-gates/GATE-RUN-RECORD.md` and the schema in `schemas/gate-run.schema.yaml`.

## 8. Example executable gate

The following is illustrative, not a universal Maven requirement. Use the project's actual build tool and API documentation approach.

```yaml
gate_id: backend-verification
gate_version: 1
stage: implementation
tiers: [standard, full]
preconditions:
  - Dependencies are installed.
  - Required test services are available.
checks:
  - id: unit-and-integration-tests
    required: true
    method: command
    command: ./mvnw test
    pass_condition: exit_code == 0
    evidence: quality/evidence/backend-tests/
    timeout_seconds: 600
  - id: package-verification
    required: true
    method: command
    command: ./mvnw verify
    pass_condition: exit_code == 0
    evidence: quality/evidence/build/
    timeout_seconds: 900
  - id: api-contract
    required: true
    method: evidence_file
    evidence: docs/api/openapi.yaml
    pass_condition: file_exists
result:
  allowed_values: [PASS, REWORK, BLOCKED]
  evidence_required: true
```

## 9. Gate integrity

- Never infer a successful command from code inspection alone.
- Never mark a missing required check as passed.
- Preserve raw or machine-readable reports when practical.
- Re-run checks after relevant changes.
- Record approved exceptions without disguising them as ordinary passes.
- Do not move to the next dependent stage while a required gate is REWORK or BLOCKED unless the orchestrator records a permitted alternative path and owner approval.
