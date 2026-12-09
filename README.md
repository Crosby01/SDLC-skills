# SDLC Skills

A reusable, evidence-driven engineering playbook and orchestration specification.

## How the system is organized

- `ORCHESTRATOR.md` — Master operating model, lifecycle, delegation, governance, and state management.
- `ENGINEERING-STANDARDS.md` — reusable engineering defaults and exception policy.
- `QUALITY-GATES.md` — evidence-based quality gate policy.
- `schemas/` — machine-readable starting schemas for projects, gates, skills, and agent tasks.
- `skills/` — specialist procedures and supporting references.
- `templates/` — repeatable project, research, handoff, and decision artifacts.
- `project-registry/` — central index of product workspaces and repositories.
- `evaluations/` — skill tests, regression cases, pilot results, and failure records.
- `integrations/` — integration guidance for connected tools and development environments.

## First specialist skills

| Skill | Responsibility |
|---|---|
| `00-project-intelligence` | Research the product category, market patterns, UX conventions, tools, technologies, infrastructure, and trade-offs. |
| `01-requirements-discovery` | Perform Business Analysis: understand the problem, users, workflows, business rules, requirements, and acceptance criteria. |

These skills are separate by design. Business Analysis establishes what problem should be solved and what outcomes are required. Project Intelligence researches the context and options that can inform decisions about how to solve it.

## How to use a skill

1. Read its `SKILL.md`.
2. Read only the supporting references needed for the current task.
3. Confirm the inputs and project tier.
4. Follow its procedure and create the listed artifacts in the product repository.
5. Evaluate its quality checks and record evidence.
6. Keep recommendations distinct from approved decisions.

A skill is a versioned playbook. It does not automatically execute as an autonomous agent. The orchestrator must invoke it, and any external agent or tool must be explicitly connected and authorized.

## Governance

The central repository is the source of truth for reusable standards and skills. Product repositories pin the exact central baseline version and commit they use. Permanent changes to this repository are reviewed through pull requests. A researched recommendation does not become a permanent standard without approval.

## Versioning

Use semantic versioning for the central skills baseline and individual skills. Record material changes in `CHANGELOG.md`. Projects should pin a release/tag and commit SHA rather than silently following the latest version.
