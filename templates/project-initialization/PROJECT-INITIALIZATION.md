# Project Initialization Package

Create this package in each product repository before substantial implementation. Complete sections proportionately to the project tier, but do not omit material decisions or risks merely to shorten the document. This is a human-readable input template; serialize the resulting project record using the exact schema paths shown below.

## 1. Project identity
- `id` (Project ID; lowercase kebab-case):
- `name` (Product name):
- `repository` (GitHub owner/repository):
- `workspace` (Product workspace):
- `owner` (required accountable project/product owner):
- `created_at` (YYYY-MM-DD):
- `status`: `proposed` / `active` / `paused` / `blocked` / `completed` / `archived`
- `current_stage`: current lifecycle stage using the project's agreed stage name.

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
- `tier`: `light` / `standard` / `full`
- `tier_rationale` (required):
- Risk rationale:
- Data sensitivity:
- Applicable lifecycle stages:

Record each row as one item in `stage_dispositions[]`. Use exact uppercase `disposition` values.

| stage | disposition (REQUIRED / ADAPTED / NOT_APPLICABLE / DEFERRED) | rationale | revisit_condition |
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

### Lifecycle ownership record

Serialize this section as `lifecycle`:
- `lifecycle.operational`: `true` / `false`
- `lifecycle.technical_maintainer` (required when operational is true):
- `lifecycle.support_expectation` (required when operational is true):
- `lifecycle.maintenance_review_due` (YYYY-MM-DD; required when operational is true):

### Mandatory minimum controls

Record all seven control IDs in `minimum_controls[]`. Each item needs `control_id`, `status` (`PASS`, `BLOCKED`, or `NOT_APPLICABLE`), and at least one `evidence` reference. `BLOCKED` also needs a rationale. `NOT_APPLICABLE` needs both a rationale and `approved_by`.

| control_id | What it verifies |
|---|---|
| `version_control` | Versioned source and reviewable change workflow |
| `automated_tests` | Automated tests for core behavior and important regressions |
| `secret_hygiene` | No committed credentials/private data; safe configuration |
| `input_validation` | Validation of untrusted inputs at system boundaries |
| `conditional_authorization` | Server-side authorization when authentication/protected resources exist |
| `conditional_data_recovery` | Backup/export and recovery approach when persistent data matters |
| `setup_documentation` | Reproducible setup, build, run, or test instructions |

A blocked control is not a pass. Do not record overall project quality as PASS while a mandatory control is BLOCKED.

## 7. Engineering baseline
Serialize this section as the required nested `engineering_baseline` object:
- `engineering_baseline.version` (Skills release/version):
- `engineering_baseline.commit` (Skills commit SHA; at least 7 characters):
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

When serializing optional collections, use arrays for `blockers`, `risks`, and `approvals`; use the `quality` object only when quality evidence exists. Dates must use the schema's stated date/date-time formats.

## 11. Initialization checklist
1. Confirm product brief and accountable owner.
2. Select `light`, `standard`, or `full` tier with a written rationale.
3. Record whether the project is operational; if so, name its technical maintainer, support expectation, and next maintenance review date.
4. Record evidence for all seven mandatory minimum controls.
5. Complete a Business Analysis discovery pass and identify unresolved questions.
6. Run Project Intelligence research for decisions that need evidence.
7. Establish product direction, outcome, and initial scope.
8. Record lifecycle stage dispositions and revisit conditions.
9. Draft architecture and a delivery plan.
10. Pin the central Skills release/version and commit SHA.
11. Define applicable gates and acceptance criteria.
12. Record approvals, risks, and blockers.
13. Confirm the first authorized next action.

Do not mark initialization complete while material scope, risk, or architecture decisions remain unresolved. A decision may remain open if the project is explicitly blocked or the related work is deferred with owner visibility.

## 12. Handoff to product workspace
- Read the pinned Skills and standards.
- Treat this package as the approved starting context only for explicitly approved decisions.
- Keep product state and evidence in this repository.
- Record subsequent decisions, approvals, blockers, gate results, and stage transitions.
- Report the current state and next action to the Master registry.
