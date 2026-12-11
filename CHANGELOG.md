# Changelog

All notable changes to this repository are recorded here.

## Unreleased

### Added
- Add a machine-validated project retirement record and execution plan with owner authorization, dependency discovery, data-retention/legal-hold controls, backup/restore decisions, credential/workload shutdown, infrastructure approval, and independent completion verification.
- Add regression tests that reject unapproved deletion/deprovisioning, unresolved dependencies, self-approval, and incomplete shutdown.

### Added
- Add an evidence-backed proposal workflow for reusable central Skill and standards changes, including generalizability, pinned-baseline impact, regression evidence, and independent owner approval.
- Add a Skill change proposal schema, example, and template; require proposed changes to use a reviewed pull request and CI evidence.

### Added
- Require every project record to name an accountable owner and explain its tier selection.
- Define seven evidence-backed minimum controls for every project tier, with explicit handling for blocked and not-applicable controls.
- Require technical maintainer, support expectation, and maintenance review date for operational projects.
- Add executable project-governance validation and regression tests; prevent an overall PASS when a minimum control is BLOCKED.
- Add project governance readiness to the quality-gate policy and initialization template.

### Baseline governance
- Clarify that the historical 0.1.0 changelog heading is a draft milestone, not proof of a published, owner-approved release tag.
- Record the exact commit SHA for any future approved baseline release in `BASELINE.md`; product projects must pin both the released version and full commit SHA.

### Added
- Add a separate SLO attainment evidence schema, example, and record template; distinguish objective approval from measured attainment.

### Fixed
- Require SLI event definitions and approval identity/timestamp before an objective can be approved or active.

### Fixed
- Pin the RFC 3339 validator used by JSON Schema format checks and fail validation when a declared schema format has no registered checker.
- Add malformed date-time regression tests and include top-level operating documents in the validation workflow's pull-request path filters.
- Align the agent-task schema, template, and orchestrator requirements for project/stage/priority identity, Skill/version, versioned inputs, approval, returned results, validation, and independent review.
- Require passing orchestrator validation and independent acceptance review before an agent task can enter the accepted state.

### Integration
- Added a lifecycle-to-Skill routing matrix with primary/supporting role boundaries and evidence handoffs for all 12 Skills.
- Aligned project initialization, agent handoff, and SLI/SLO templates with their machine-readable schema enum values and required fields.
- Expanded quality gate families for performance/reliability, ongoing lifecycle health, and retirement readiness.
- Added Phase 6 manual integration regression cases.

### Added
- Added positive and negative agent-task lifecycle schema tests covering dispatch approval, versioned inputs, blocked reasons, and acceptance evidence.
- Observability & Performance skill for telemetry design, service indicators/objectives, alerting, incident diagnostics, performance analysis, capacity, and reliability improvement.
- Maintenance & Continuous Improvement skill for lifecycle ownership, technical health, dependency/platform maintenance, incident learning, technical debt, and controlled improvement.
- Observability, SLO, performance baseline, maintenance plan, incident review, and technical debt templates.
- Service objective schema and Phase 5 manual regression cases.

### Clarified
- Observability and performance engineering complement, rather than replace, Testing & QA, Security Engineering, and DevOps & Release.
- Service objectives and alert thresholds must come from approved user/business expectations and measured baselines; Skills must not invent SLOs or availability guarantees.
- Maintenance records and improvement proposals do not automatically change product priorities or authorize risk acceptance, upgrades, releases, or decommissioning.
- The ongoing improvement cycle uses evidence from telemetry, incidents, defects, user feedback, dependency lifecycle, and technical health reviews.

## 0.1.0 — 2026-12-09

### Added
- Master orchestrator operating specification, reusable engineering standards, and quality gate policy.
- Project, gate, Skill, agent-task, ADR, and gate-run schemas.
- Project initialization, research, agent handoff, quality gate, and architecture templates.
- Business Analysis, Project Intelligence, Product Management, System Architecture, UI/UX Design, Backend Engineering, and Frontend Engineering skills.
