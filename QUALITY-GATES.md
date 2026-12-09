# Quality Gates

Version: 0.1.0-draft  
Status: Proposed gate policy.

## 1. Purpose

Quality gates are evidence-based decision points. They prevent the orchestrator from treating incomplete or unverified work as complete. Gate depth is selected by project tier and risk.

## 2. Outcomes

- PASS: every required check passed and evidence is current and accessible.
- REWORK: one or more required checks failed and can be addressed.
- BLOCKED: a required decision, permission, dependency, environment, or external input is unavailable.

Optional checks may be skipped only when the gate definition permits it. Required checks cannot be waived by the agent performing the work.

## 3. Gate definition requirements

Every gate should define:
- Stable gate ID, name, stage, and applicable tiers.
- Preconditions and scope.
- Required and optional checks.
- Check method: command, test, human review, evidence file, or external system.
- Explicit pass condition and expected evidence.
- Evidence freshness and environment where relevant.
- Failure handling and responsible role.
- Any required owner approval.

Commands must be safe, bounded, and appropriate to the repository. Never execute destructive or production-impacting commands without explicit authorization.

## 4. Evidence rules

- Capture command, exit code, timestamp, environment, and relevant output for executable checks.
- Link test reports, screenshots, review records, scan reports, or deployment evidence.
- Do not infer a pass from a code review, a claim in chat, or the existence of a test file.
- Re-run checks after relevant changes.
- Mark unavailable evidence as BLOCKED, not PASS.
- Distinguish test coverage from correctness; coverage alone is not a quality verdict.

## 5. Typical gate families

Adapt these to the project:
1. Intake readiness: problem, users, goals, scope, constraints, tier.
2. Requirements readiness: traceable requirements and testable acceptance criteria.
3. Research readiness: current sources, alternatives, trade-offs, proposed decisions.
4. Architecture readiness: context, key decisions, data/security concerns, operational design.
5. UX/UI readiness: user journeys, responsive states, accessibility considerations, design review evidence.
6. Implementation readiness: agreed plan, interfaces, dependencies, branch/repository setup.
7. Backend/frontend verification: builds, tests, lint/static analysis, API/contract checks.
8. Security readiness: threat/risk review, dependency and secret scanning, authorization checks as applicable.
9. Release readiness: deployment plan, migration/rollback, configuration, approvals.
10. Operational readiness: health checks, logs/metrics/alerts, runbooks, ownership as applicable.
11. Completion: documentation, known issues, handover, retrospective.

## 6. Human review

Human review is required when:
- A requirement or design decision is materially ambiguous.
- Product direction, material cost, vendor, licence, data handling, or risk changes.
- A subjective outcome cannot be reliably evaluated by an automated check.
- The approval policy in ORCHESTRATOR.md requires owner authorization.

A reviewer must record the scope reviewed, result, issues, and date. A reviewer should not approve their own unverified claim as evidence.

## 7. Gate record

Store each run under the product repository's quality/evidence area. Record:
- gate_id and gate_version
- project_id and commit_sha
- result and timestamp
- checks with expected/actual outcomes
- evidence paths/URLs
- skipped checks and approved rationale
- blockers, defects, and remediation owner
- reviewer/approver where applicable

## 8. Example executable gate

```yaml
gate_id: backend-verification
gate_version: 1
stage: implementation
tier: standard
checks:
  - id: unit-and-integration-tests
    required: true
    command: ./mvnw test
    pass_condition: exit_code == 0
    evidence: quality/evidence/backend-tests/
  - id: package-verification
    required: true
    command: ./mvnw verify
    pass_condition: exit_code == 0
    evidence: quality/evidence/build/
  - id: openapi-contract
    required: true
    evidence: docs/api/openapi.yaml
    pass_condition: file_exists
result:
  allowed_values: [PASS, REWORK, BLOCKED]
```

This is an illustrative example, not a universal Maven requirement. Use the project's actual build tool and API documentation approach.
