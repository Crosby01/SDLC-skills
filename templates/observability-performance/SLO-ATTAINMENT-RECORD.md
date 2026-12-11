# SLO Attainment Evidence Record

Use one record per evaluation window. Serialize using `schemas/slo-attainment.schema.yaml`.

An objective's approved status does not establish that it was attained. Only report `met` or `not_met` when the measurement window, event population, query, measured value, target and evidence references are available. Use `insufficient_data` when the evidence is incomplete or unreliable.

## Objective and evaluation
- `record_id`:
- `objective_id`:
- `objective_status_snapshot`: `approved` / `active`
- `evaluation_window_start`: ISO 8601 date-time
- `evaluation_window_end`: ISO 8601 date-time
- `evaluated_at`: ISO 8601 date-time
- `evaluator`:

## Measurement evidence
- `measurement_source`:
- `measurement_query`:
- `good_events`:
- `total_events`:
- `measured_value`:
- `target_value`:
- `evidence_refs[]`: immutable query output, export, dashboard snapshot, or test artifact references.

## Result
- `result`: `met` / `not_met` / `insufficient_data`
- `limitations[]`:
- `notes`:

The reviewer must verify that the event population and calculation match the approved SLI definition, the target matches the objective version in force during the window, and the evidence covers the stated window. Schema validation checks record shape; it does not independently prove that telemetry is truthful or that the calculation is mathematically correct.
