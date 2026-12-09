# ADR-NNN: <Decision title>

Use `schemas/adr.schema.yaml` for the serialized record. The exact schema mapping is shown in code formatting.

- `id`: `ADR-NNN` (at least three digits)
- `title`:
- `status`: `PROPOSED` / `ACCEPTED` / `REJECTED` / `SUPERSEDED`
- `date`: YYYY-MM-DD
- `decision_owner`:
- `approver`:
- `related_requirements[]`:
- `related_adrs[]`:

## Context
- `context`: what problem or architectural question requires a decision? Include relevant constraints and drivers.

## Decision
- `decision`: state the selected approach clearly. A proposal is not accepted until the required approver records acceptance.

## Options considered
Populate the required `options[]` array with one object per alternative. Each object contains:
- `options[].name`:
- `options[].benefits[]`:
- `options[].risks[]`:
- `options[].rationale`:

## Consequences
Serialize as the required nested `consequences` object:
- `consequences.positive[]`:
- `consequences.negative[]`:
- `consequences.mitigations[]`:

## Validation and evidence
- `validation_evidence[]`: prototype, test, review, benchmark, or operational evidence. Link actual evidence; do not claim unperformed validation.

## Revisit conditions
- `revisit_conditions[]`: measurable event, requirement change, incident, cost threshold, or new evidence that should trigger reconsideration.
