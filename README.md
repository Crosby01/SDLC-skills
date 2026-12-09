# SDLC Skills

A reusable, evidence-driven engineering playbook and orchestration specification.

## How the system is organized

- `ORCHESTRATOR.md` — Master operating model, lifecycle, delegation, governance, and state management.
- `ENGINEERING-STANDARDS.md` — reusable engineering defaults and exception policy.
- `QUALITY-GATES.md` — evidence-based quality gate policy.
- `schemas/` — machine-readable contracts for projects, gates, skills, agent tasks, architecture decisions, and gate runs.
- `skills/` — specialist procedures and supporting references.
- `templates/` — repeatable project, design, research, decision, testing, security, and release artifacts.
- `project-registry/` — central index of product workspaces and repositories.
- `evaluations/` — skill tests, regression cases, pilot results, and failure records.
- `integrations/` — integration guidance for connected tools and development environments.

## Specialist skills

| Skill | Responsibility |
|---|---|
| `00-project-intelligence` | Research product categories, market patterns, UX conventions, tools, technologies, infrastructure, and trade-offs. |
| `01-requirements-discovery` | Business Analysis: understand the problem, users, workflows, business rules, requirements, and acceptance criteria. |
| `02-product-management` | Define product direction, outcomes, strategic priorities, roadmap, discovery, and lifecycle decisions. |
| `03-system-architecture` | Turn approved requirements and constraints into a coherent, secure, evolvable system design and architecture decisions. |
| `04-ui-ux-design` | Translate user needs and product requirements into validated user flows, information architecture, interaction and visual design, design systems, and developer handoff. |
| `05-backend-engineering` | Implement server-side domain behavior, APIs, persistence, authorization, integrations, and operational foundations. |
| `06-frontend-engineering` | Implement accessible, responsive, secure, maintainable client interfaces against approved design and API contracts. |
| `07-testing-quality-assurance` | Establish risk-based test strategy, design and execute tests, manage defects, verify quality gates, and report release confidence. |
| `08-security-engineering` | Identify and reduce application/security risks through threat modeling, secure design, verification, vulnerability handling, and security release review. |
| `09-devops-release` | Build reproducible CI/CD, environment and infrastructure workflows, deployment controls, release plans, and recovery procedures. |

## Responsibility boundaries

- Business Analysis discovers and structures the problem and requirements.
- Product Management decides which user/business outcomes to pursue, in what order, and how success will be measured.
- Project Intelligence researches relevant evidence and options.
- System Architecture owns the technical system design and significant technical decisions.
- UI/UX Design defines and validates experience intent.
- Backend and Frontend Engineering implement server-side and client-side behavior respectively.
- Testing & QA provides independent, risk-based verification and quality evidence.
- Security Engineering identifies and validates security risks and required controls; it does not claim that a scan alone makes a system secure.
- DevOps & Release provides repeatable delivery and deployment controls; it does not unilaterally authorize production releases.

These functions collaborate iteratively. A quality finding can send work back to requirements, design, architecture, implementation, or security.

## How to use a skill

1. Read its `SKILL.md`.
2. Read only the supporting references needed for the current task.
3. Confirm inputs, dependencies, and project tier.
4. Follow its procedure and create the listed artifacts in the product repository.
5. Evaluate its quality checks and record evidence.
6. Keep recommendations, decisions, findings, and approvals distinguishable.

A skill is a versioned playbook. It does not automatically execute as an autonomous agent. The orchestrator must invoke it, and any external agent or tool must be explicitly connected and authorized.

## Governance

The central repository is the source of truth for reusable standards and skills. Product repositories pin the exact central baseline version and commit they use. Permanent changes to this repository are reviewed through pull requests. Findings and recommendations do not silently become approved requirements, architecture decisions, risk acceptances, or permanent standards.

## Versioning

Use semantic versioning for the central skills baseline and individual skills. Record material changes in `CHANGELOG.md`. Projects should pin a release/tag and commit SHA rather than silently following the latest version.
