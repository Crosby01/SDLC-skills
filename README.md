# SDLC Skills

A reusable, evidence-driven engineering playbook and orchestration specification.

## How the system is organized

- `ORCHESTRATOR.md` — Master operating model, lifecycle, delegation, governance, and state management.
- `ENGINEERING-STANDARDS.md` — reusable engineering defaults and exception policy.
- `QUALITY-GATES.md` — evidence-based quality gate policy.
- `schemas/` — machine-readable starting schemas for projects, gates, skills, agent tasks, and architecture decisions.
- `skills/` — specialist procedures and supporting references.
- `templates/` — repeatable project, design, research, decision, and planning artifacts.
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
| `04-ui-ux-design` | Translate user needs and product requirements into tested user flows, information architecture, interaction and visual design, design systems, and developer handoff. |
| `05-backend-engineering` | Implement server-side domain behavior, APIs, persistence, authorization, integrations, and operational foundations. |
| `06-frontend-engineering` | Implement accessible, responsive, secure, maintainable client interfaces against approved design and API contracts. |

## Responsibility boundaries

- Business Analysis discovers and structures the problem and requirements.
- Product Management decides which user/business outcomes to pursue, in what order, and how success will be measured.
- Project Intelligence researches relevant evidence and options.
- System Architecture owns the technical system design and significant technical decisions.
- UI/UX Design defines and validates the experience and communicates implementation-ready design intent.
- Backend Engineering implements server-side behavior and data/API contracts.
- Frontend Engineering implements the user-facing client experience and integrates with approved contracts.

The three design/implementation skills collaborate continuously. Design is not a one-way waterfall handoff: engineering constraints and prototypes may expose design or architecture changes that must be reviewed and recorded.

## How to use a skill

1. Read its `SKILL.md`.
2. Read only the supporting references needed for the current task.
3. Confirm inputs, dependencies, and project tier.
4. Follow its procedure and create the listed artifacts in the product repository.
5. Evaluate its quality checks and record evidence.
6. Keep recommendations, decisions, and approvals distinguishable.

A skill is a versioned playbook. It does not automatically execute as an autonomous agent. The orchestrator must invoke it, and any external agent or tool must be explicitly connected and authorized.

## Governance

The central repository is the source of truth for reusable standards and skills. Product repositories pin the exact central baseline version and commit they use. Permanent changes to this repository are reviewed through pull requests. Research recommendations do not silently become approved requirements, product decisions, architecture decisions, or permanent standards.

## Versioning

Use semantic versioning for the central skills baseline and individual skills. Record material changes in `CHANGELOG.md`. Projects should pin a release/tag and commit SHA rather than silently following the latest version.
