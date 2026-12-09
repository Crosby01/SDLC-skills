# Project Initialization Package

Create this package in each product repository before substantial implementation. Complete sections proportionately to the project tier, but do not omit material decisions or risks merely to shorten the document.

## 1. Project identity
- Project ID:
- Product name:
- Repository:
- Product workspace:
- Owner:
- Created:
- Initial status: proposed / active / paused / blocked / completed / archived
- Current stage: record the current lifecycle stage using the project's agreed stage name (required by `schemas/project.schema.yaml`)

## 2. Product brief
- Problem:
- Target users:
- Proposed solution (hypothesis until validated):
- Business model (if relevant):
- Desired outcomes:
- Success measures:
- Out of scope:

## 3. Business analysis
- Stakeholders and user roles:
- Main user journeys/workflows:
- Business rules:
- Functional requirements:
- Non-functional requirements:
- Assumptions:
- Risks and dependencies:
- Open questions:
- Requirements approval status:

## 4. Product strategy
- Product vision:
- Target segment and value proposition:
- Strategic outcome:
- MVP outcome and scope:
- Priorities and exclusions:
- Outcome/guardrail metrics:
- Roadmap horizon:
- Product decision owner and approval:

## 5. Project intelligence
- Product/category research:
- Competitor and UX pattern research:
- Technology/tool research:
- Alternatives considered:
- Recommendation and rationale:
- Sources and research date:
- Confidence and evidence gaps:
- Cost/operational implications:
- Decisions requiring owner approval:

## 6. Classification and lifecycle
- Tier: light / standard / full
- Risk rationale:
- Data sensitivity:
- Applicable lifecycle stages:

| Stage | Disposition (REQUIRED / ADAPTED / NOT_APPLICABLE / DEFERRED) | Rationale | Revisit condition |
|---|---|---|---|
| Intake and classification | | | |
| Business Analysis | | | |
| Product Management | | | |
| Requirements | | | |
| Project Intelligence | | | |
| System Architecture | | | |
| UI/UX Design | | | |
| Planning | | | |
| Backend Engineering | | | |
| Frontend Engineering | | | |
| Testing and QA | | | |
| Security Engineering | | | |
| DevOps and Release | | | |
| Observability and Performance | | | |
| Maintenance and Improvement | | | |
| Retrospective and controlled learning | | | |

## 7. Engineering baseline
- Skills release/version:
- Skills commit SHA:
- Standards version:
- Gate policy version:
- Approved project-specific exceptions:

## 8. Architecture and plan
- Initial architecture:
- System boundaries and external dependencies:
- Key ADRs:
- Data ownership and security concerns:
- Milestones:
- Initial tasks:
- Dependencies:

## 9. Quality and delivery
- Acceptance criteria:
- Required gates:
- Test strategy:
- Security/privacy considerations:
- Deployment target:
- Rollback/recovery approach:
- Observability and support plan:

## 10. Governance
- Approved scope:
- Actions requiring owner approval:
- External agents/providers approved:
- Agent permissions and restrictions:
- Data-sharing restrictions:
- Budget/vendor commitments:
- Initial blockers:

## 11. Initialization checklist

1. Confirm product brief and owner.
2. Select `light`, `standard`, or `full` tier with rationale. These lowercase values are the serialized values required by `schemas/project.schema.yaml`.
3. Complete a Business Analysis discovery pass and identify unresolved questions.
4. Run Project Intelligence research for decisions that need evidence.
5. Establish product direction, outcome, and initial scope.
6. Record lifecycle stage dispositions and revisit conditions.
7. Draft architecture and a delivery plan.
8. Pin the central Skills release/version and commit SHA.
9. Define applicable gates and acceptance criteria.
10. Record approvals, risks, and blockers.
11. Confirm the first authorized next action.

Do not mark initialization complete while material scope, risk, or architecture decisions remain unresolved. A decision may remain open if the project is explicitly blocked or the related work is deferred with owner visibility.

## 12. Handoff to product workspace

- Read the pinned Skills and standards.
- Treat this package as the approved starting context only for explicitly approved decisions.
- Keep product state and evidence in this repository.
- Record subsequent decisions, approvals, blockers, gate results, and stage transitions.
- Report the current state and next action to the Master registry.
