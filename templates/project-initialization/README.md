# Project Initialization Package

Create this package in each product repository before substantial implementation.

## Required artifacts

- `project.yaml`: project identity, tier, repository, workspace reference, baseline pin, status.
- `requirements/business-analysis.md`: problem, users, goals, journeys, constraints, assumptions, scope.
- `requirements/product-requirements.md`: functional/non-functional requirements and acceptance criteria.
- `research/research-report.md`: project-specific market, product, design, and technology research; split into focused reports if needed.
- `architecture/overview.md`: system context, major components, data flows, trust boundaries, deployment assumptions.
- `architecture/decisions/`: material decisions with alternatives and consequences.
- `planning/roadmap.md` and `planning/tasks.md`: stages, dependencies, milestones, and tasks.
- `quality/gates/`: applicable gate definitions.
- `quality/evidence/`: gate run evidence.
- `project-status.yaml`: current stage, next action, blockers, latest gate.
- `approvals/approval-log.md`: decisions requiring owner approval.

## Initialization checklist

1. Confirm product brief and owner.
2. Select Light, Standard, or Full tier with rationale.
3. Run Business Analysis; identify unanswered questions.
4. Run Project Intelligence research for decisions that need evidence.
5. Record lifecycle stage dispositions: Required, Adapted, Not Applicable, or Deferred.
6. Draft architecture and delivery plan.
7. Pin the central Skills release version and commit SHA.
8. Define required gates and acceptance criteria.
9. Record approvals and blockers.
10. Confirm the first authorized next action.

Do not mark initialization complete while material scope, risk, or architecture decisions remain unresolved.
