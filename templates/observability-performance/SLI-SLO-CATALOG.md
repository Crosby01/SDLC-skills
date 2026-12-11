# Service Indicator and Objective Record

Use one record per service objective. Serialize using `schemas/service-objective.schema.yaml`. A proposed target is not an approved objective, and an approved objective is not evidence of attainment.

## Identity and ownership
- `objective_id`:
- `service`:
- `workflow` (optional):
- `owner`:
- `review_date`: YYYY-MM-DD
- `status`: `draft` / `proposed` / `approved` / `active` / `retired`

## Service Level Indicator (SLI)
Serialize these fields inside the required nested `sli` object:
- `sli.name`:
- `sli.definition`:
- `sli.good_event`:
- `sli.total_event_population`:
- `sli.unit`:
- `sli.direction`: `higher_is_better` / `lower_is_better` / `within_range`

## Measurement
- `measurement_source`:
- `evaluation_window`:
- `exclusions[]`: one string per exclusion, with rationale.

## Target and approval
- `target.value`:
- `target.description`:
- `target.target_type`: `internal_objective` / `contractual_sla` / `regulatory_requirement` / `proposed`
- `target.approved_by`:
- `target.approved_at`: ISO 8601 date-time

A `draft` or `proposed` objective may contain an unapproved candidate target. An `approved` or `active` objective MUST include target value/type and approval identity/timestamp. A `proposed` target cannot be marked approved or active. Internal objectives are not automatically contractual SLAs or regulatory requirements.

## Measurement limitations
- `limitations[]`: data gaps, sampling, known bias, changes that invalidate comparison, and retention/access constraints.

## Review history
| Date | Change | Rationale | Approved by | Evidence |
|---|---|---|---|---|
