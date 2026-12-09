# Service Indicator and Objective Record

Use one record per service objective. Keep candidate targets separate from approved objectives. The structured field names and enum values below align with `schemas/service-objective.schema.yaml`.

## Identity and ownership
- Objective ID:
- Service:
- Workflow (if applicable):
- Owner (schema field `owner`):
- Technical owner:
- Review date:
- Status: `draft` / `proposed` / `approved` / `active` / `retired`

## Service Level Indicator (SLI)
- Name:
- Definition:
- Good event:
- Total event population:
- Unit:
- Direction: `higher_is_better` / `lower_is_better` / `within_range`
- Measurement source:
- Evaluation window:
- Exclusions and rationale:

## Target and approval
- Target value:
- Target description:
- Target type: `internal_objective` / `contractual_sla` / `regulatory_requirement` / `proposed`
- Approved by:
- Approved at (ISO 8601):
- Evidence/approval reference:

Do not mark an objective `approved` or `active` without the appropriate owner approval. An internal objective is not automatically a contractual SLA or regulatory requirement.

## Error budget policy (if adopted)
- Calculation:
- Reporting:
- Burn thresholds:
- Decision authority:
- Agreed actions:
- Exceptions:

## Measurement limitations
- Data gaps:
- Sampling:
- Known bias:
- Changes that invalidate comparison:
- Retention/access constraints:

## Review history
| Date | Change | Rationale | Approved by | Evidence |
|---|---|---|---|---|
