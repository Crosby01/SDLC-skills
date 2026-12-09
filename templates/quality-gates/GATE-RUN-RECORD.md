# Quality Gate Run Record

Complete one record per gate execution. Serialize using `schemas/gate-run.schema.yaml`; field names below map to schema keys.

## Run identity
- `project_id`:
- `gate_id`:
- `gate_version`: integer, minimum 1
- `commit_sha`: evaluated commit (minimum 7 characters)
- `artifact_version` (if applicable):
- `executed_at`: ISO 8601 date-time
- `environment`:
- `executed_by`:
- `result`: `PASS` / `REWORK` / `BLOCKED`

## Check results
The required `checks[]` property is an array. Create one object per check using these fields:
- `check_id`:
- `required`: `true` / `false`
- `method`: `command` / `test` / `evidence_file` / `human_review` / `external_check`
- `command` (when method is `command`):
- `exit_code` (integer, when a command was executed):
- `expected`:
- `actual`:
- `status`: `PASS` / `FAIL` / `BLOCKED` / `SKIPPED` / `WARNING`
- `evidence[]`:
- `notes`:
- `approved_skip_reason` (required when a check is skipped under an approved waiver)

For command checks, record the exact command, exit code, and relevant output. Never paste secrets or sensitive production data into evidence. A skipped required check is not a pass.

## Blockers and defects
- `blockers[]`:
- `defects[]`:
- `remediation_owner`:

## Review and approval
- `reviewer`:
- `approver`:
- `approval_reference`:

A gate result is `PASS`, `REWORK`, or `BLOCKED`. A waiver or skipped check is not an ordinary PASS. Record the decision separately and apply the gate policy.
