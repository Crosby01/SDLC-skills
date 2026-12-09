# Specialist Skill Routing Matrix

This matrix is the default routing reference for the Master Orchestrator. It maps lifecycle work to the 12 maintained Skills and defines their normal ownership boundaries. It is a decision aid, not a mandatory checklist: select Skills from actual triggers, tier, risk, and project scope.

For each lifecycle stage, record a disposition of REQUIRED, ADAPTED, NOT_APPLICABLE, or DEFERRED. A non-Required disposition needs rationale and a revisit condition where relevant. Do not invoke every Skill merely because it exists.

## 1. Skill catalogue and routing

| Stable Skill ID | Directory | Primary responsibility | Typical lifecycle stages | Invoke when |
|---|---|---|---|---|
| project-intelligence | skills/00-project-intelligence/ | Evidence-based product/category, UX, tool, technology, vendor, and infrastructure research | Discovery, product definition, architecture, major change | A decision needs current external evidence, alternatives, market/category patterns, technology/vendor evaluation, or lifecycle/support research. |
| business-analysis | skills/01-requirements-discovery/ | Problem discovery, stakeholders, workflows, business rules, requirements, acceptance criteria, traceability | Intake, discovery, requirements, scope change | User/business needs or expected behavior are unclear, changing, conflicting, or need formalization. |
| product-management | skills/02-product-management/ | Product direction, outcomes, product-level priority, MVP, roadmap, product lifecycle decisions | Discovery, strategy, planning, launch, product lifecycle | A product outcome, target segment, scope, priority, roadmap, or success measure must be decided. |
| system-architecture | skills/03-system-architecture/ | System structure, technical trade-offs, boundaries, quality attributes, ADRs | Solution design, technical planning, material change | A new system, significant integration/data/security/scale decision, or architecture change is involved. |
| ui-ux-design | skills/04-ui-ux-design/ | User journeys, information architecture, interaction/visual design, design systems, usability validation, handoff | Discovery, design, implementation review | Users interact with a visual/interface experience or a workflow needs usability/accessibility design. |
| backend-engineering | skills/05-backend-engineering/ | Server-side domain behavior, APIs, persistence, authorization, integrations, async work | Implementation, technical remediation | Server-side logic, API contracts, data persistence, identity enforcement, or service integration changes. |
| frontend-engineering | skills/06-frontend-engineering/ | Client interface, routes, state, API integration, browser security, accessibility, performance | Implementation, UX/design QA, remediation | Browser/mobile/web client behavior, visual interface, or client-side integration changes. |
| testing-quality-assurance | skills/07-testing-quality-assurance/ | Risk-based test strategy, test design/execution, defect management, independent verification, quality evidence | Planning, implementation, verification, release, regression | Requirements need verification, a change needs test planning, a defect must be reproduced, or a quality gate needs evidence. |
| security-engineering | skills/08-security-engineering/ | Threat modeling, security requirements/review, vulnerability triage, verification, residual-risk assessment | Intake, architecture, implementation, verification, release, operation | Sensitive data, identity, authorization, uploads, integrations, dependencies, infrastructure, vulnerabilities, or material threats are involved. |
| devops-release | skills/09-devops-release/ | CI/CD, builds/artifacts, environments, infrastructure, deployment, migrations, release/recovery controls | Implementation, release, deployment, recovery | Build automation, packaging, infrastructure/environment changes, release, migration, deployment, or recovery is required. |
| observability-performance | skills/10-observability-performance/ | Telemetry, service indicators/objectives, alerting, diagnostics, performance/capacity and reliability insight | Architecture, operational readiness, operation, performance improvement | A service is operated, user-visible service health must be measured, or latency/throughput/capacity/reliability needs investigation. |
| maintenance-improvement | skills/11-maintenance-improvement/ | Lifecycle health, dependency/platform support, upgrades, technical debt, incident learning, deprecation/retirement | Planning, post-release operation, maintenance, retirement, retrospective | A product is maintained, a dependency/platform lifecycle changes, incidents recur, technical debt is reviewed, or deprecation/retirement is considered. |

The stable skill_id in each skill.yaml is authoritative. The numbered directory is its repository location; the two names do not need to be identical.

## 2. Lifecycle routing

| Lifecycle stage | Lead Skill(s) | Supporting Skills commonly considered | Expected evidence / handoff |
|---|---|---|---|
| Intake and classification | Business Analysis; Product Management | Project Intelligence; System Architecture; Security Engineering | Problem and user context, project tier/risk, initial stage dispositions, open decisions. |
| Product discovery and strategy | Product Management | Business Analysis; Project Intelligence; UI/UX Design | Product direction, desired outcomes, hypotheses, measures, scope/MVP and roadmap decisions. |
| Requirements and acceptance | Business Analysis | Product Management; UI/UX Design; Security Engineering; Testing & QA | Traceable requirements, workflows/business rules, testable acceptance criteria, unresolved assumptions. |
| Research and option evaluation | Project Intelligence | Product Management; System Architecture; UI/UX Design; Security; DevOps; Observability | Sourced evidence, alternatives, trade-offs, recommendations, approval status. |
| System and experience design | System Architecture or UI/UX Design, according to the work item | Business Analysis; Project Intelligence; Security; Observability; Backend/Frontend | Approved architecture/design artifacts, relevant ADRs, threat considerations, user validation and handoff criteria. |
| Planning and decomposition | Product Management (product priority); System Architecture (technical decomposition) | Business Analysis; Engineering; QA; Security; DevOps; Observability; Maintenance | Sequenced work, dependencies, acceptance criteria, ownership, gate plan and approval boundaries. |
| Implementation | Backend Engineering and/or Frontend Engineering | System Architecture; UI/UX; QA; Security; DevOps; Observability | Reviewable changes, updated contracts/docs, developer tests, security/operational notes. |
| Verification | Testing & QA | Security Engineering; Backend/Frontend; Observability & Performance | Test strategy and execution records, defect status, security/performance evidence, gate outcome. |
| Release and deployment | DevOps & Release | Testing & QA; Security Engineering; Observability & Performance; Engineering | Approved exact artifact/environment, gate evidence, release plan, deployment verification, recovery details. |
| Operational readiness and operation | Observability & Performance (signals); DevOps & Release (platform/deployment) | Maintenance & Improvement; Security; QA; Engineering | Health indicators, approved objectives if applicable, dashboards/alerts/runbooks, operational owner, known blind spots. |
| Maintenance and continuous improvement | Maintenance & Improvement | Observability; Security; QA; Project Intelligence; Product Management; Engineering; DevOps | Maintenance register, supported-version evidence, incident actions, debt proposals, owners and review dates. |
| Retrospective and controlled learning | Maintenance & Improvement for operational/product learning; Orchestrator for baseline governance | All Skills implicated by evidence | Findings, root/contributing conditions, corrective actions, regression cases, reviewed central update proposals. |
| Deprecation and retirement | Maintenance & Improvement | Product Management; Business Analysis; Project Intelligence; Security; DevOps; Legal/compliance owners where applicable | Approved retirement decision, consumer/dependency inventory, data/retention plan, communication and shutdown evidence. |

## 3. Routing and collaboration rules

1. Use triggers, not labels alone. Read the relevant skill.yaml and confirm the trigger applies. A technology name or lifecycle label by itself is not enough.
2. Assign one accountable lead per bounded work item. Supporting Skills contribute clearly defined reviews or outputs; they do not create competing owners.
3. Keep product and technical authority distinct. Product Management owns product priority and roadmap trade-offs. System Architecture owns technical design decisions. Business Analysis owns requirements analysis, not product strategy.
4. Keep independent verification independent. Engineers may write and run developer tests, but QA records independent risk-based verification and gate evidence. A person/agent should not approve its own unverified claim as evidence.
5. Treat Security as continuous. Bring Security Engineering in early for relevant risks and again at material implementation/release changes; do not postpone all security work to the end.
6. Separate test, security, performance, and release ownership. QA owns test strategy/execution; Security owns security risk analysis and security findings; Observability owns production signals and measured performance insight; DevOps owns delivery/deployment controls.
7. Start maintenance planning early, execute it throughout operation. Assign lifecycle ownership and support expectations during project setup; recurring maintenance and incident learning become active as the product is operated.
8. Do not invent service objectives. Observability may establish baselines and propose SLI/SLO candidates; approved targets and contractual promises belong to the authorized product/service owner.
9. Do not silently accept risk. Material security, operational, legal, data, cost, and production risks require the relevant authorized owner.
10. Record handoffs and evidence. Each selected Skill should return artifacts, changed paths/commit where applicable, checks and actual results, limitations, unresolved decisions, and the next accountable owner.

## 4. Minimum selection record

For each project stage or work item, record:

- Stage/work item and requirement/risk references.
- Lead Skill ID and version.
- Supporting Skill IDs and their bounded contribution.
- Trigger/rationale for selection.
- Inputs and pinned artifact/commit versions.
- Expected outputs and acceptance criteria.
- Applicable quality gates and evidence location.
- Approvals, permissions, and safety constraints.
- Result, blockers, handoff owner, and next action.

A stage's Skill disposition is not complete until its rationale and handoff are recorded. The existence of a Skill directory or a completed chat exchange is not evidence that the capability was applied.
