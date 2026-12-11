# SDLC Skills

A reusable, evidence-driven engineering playbook and orchestration specification.

## How the system is organized

- `ORCHESTRATOR.md` — Master operating model, lifecycle, delegation, governance, and state management.
- `ENGINEERING-STANDARDS.md` — reusable engineering defaults and exception policy.
- `QUALITY-GATES.md` — evidence-based quality gate policy.
- `schemas/` — machine-readable contracts for projects, gates, skills, agent tasks, architecture decisions, gate runs, security findings, and service objectives.
- `orchestrator/skill-routing/SKILL-ROUTING-MATRIX.md` — lifecycle-to-Skill routing, collaboration boundaries, and evidence handoffs.
- `skills/` — 12 specialist procedures and supporting references.
- `templates/` — repeatable project, design, research, decision, testing, security, release, observability, and maintenance artifacts.
- `project-registry/` — central index of product workspaces and repositories.
- `evaluations/` — skill tests, regression cases, pilot results, and failure records.
- `integrations/` — integration guidance for connected tools and development environments.
- `scripts/validate_repository.py` — validates schema definitions, Skill manifests, stable IDs, instruction files, declared references, and routing coverage.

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
| `10-observability-performance` | Make system behavior measurable and operable through telemetry, service objectives, alerting, performance analysis, capacity planning, and reliability improvements. |
| `11-maintenance-improvement` | Sustain software after release through lifecycle maintenance, technical health management, incident learning, upgrades, debt reduction, and controlled improvement. |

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
- Observability & Performance provides telemetry, service health, performance and reliability insight; it does not substitute dashboards for user-impact validation or incident ownership.
- Maintenance & Improvement coordinates the ongoing technical health and improvement lifecycle; it does not take over product prioritization, security approval, or release authorization.

These functions collaborate iteratively. Operational signals, incidents, customer feedback, defects, and maintenance findings can send work back to product discovery, requirements, design, architecture, implementation, testing, security, or release planning.

## How to use a skill

1. Consult the Skill Routing Matrix to identify the likely lead and supporting Skills.
2. Read the selected Skill's `SKILL.md` for its procedure, boundaries, quality checks, and safety rules.
3. Read its `skill.yaml` for machine-readable triggers, inputs, outputs, tools, references, and limitations.
4. Read only the supporting references needed for the current task.
5. Confirm inputs, dependencies, project tier, and required approvals.
6. Follow the procedure and create the listed artifacts in the product repository.
7. Evaluate its quality checks and record evidence.
8. Keep recommendations, decisions, findings, and approvals distinguishable.

A skill is a versioned playbook. It does not automatically execute as an autonomous agent. The orchestrator must invoke it, and any external agent or tool must be explicitly connected and authorized.

## Validation

Install the pinned validation dependencies:

```bash
python -m pip install -r requirements-validation.txt
```

Run the validation tests and repository checks locally:

```bash
python -m unittest discover -s tests -v
python scripts/validate_repository.py
python scripts/validate_templates.py
```

The agent-task schema tests exercise positive and negative lifecycle cases, including missing approval, missing versioned inputs, and attempts to accept work without passing validation and independent review. The repository integrity validator checks schema definitions, Skill manifest conformance, unique stable IDs, required instruction files, declared references, routing coverage, and registered schema examples.

GitHub Actions runs these checks on pull requests that change Skills, schemas, routing, templates, evaluation data, validation code, and the top-level operating documents, and on pushes to `main`. The template validator is a presence-based smoke check; it does not parse completed Markdown records or prove semantic equivalence. These checks do not replace full behavioral testing or human review.

## Governance

The central repository is the source of truth for reusable standards and skills. Product repositories pin the exact central baseline version and commit they use. Permanent changes to this repository are reviewed through pull requests. Findings and recommendations do not silently become approved requirements, architecture decisions, risk acceptances, or permanent standards.

## Versioning

Use semantic versioning for the central skills baseline and individual skills. Record material changes in `CHANGELOG.md`. Projects should pin a release/tag and commit SHA rather than silently following the latest version.
