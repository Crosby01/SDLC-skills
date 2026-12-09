# Security Finding

Complete one record per finding. Serialize using `schemas/security-finding.schema.yaml`; the field names below are schema keys.

## Identity and classification
- `finding_id`:
- `title`:
- `source`:
- `reported_at`: ISO 8601 date-time (for example, `2026-12-09T14:30:00Z`)
- `affected_component`:
- `affected_version`:
- `affected_commit`:
- `environment`:
- `severity`: `critical` / `high` / `medium` / `low` / `informational` / `unknown`
- `priority`: `urgent` / `high` / `normal` / `low` / `deferred`
- `status`: `NEW` / `TRIAGED` / `IN_PROGRESS` / `FIXED` / `VERIFIED` / `CLOSED` / `FALSE_POSITIVE` / `RISK_ACCEPTED` / `DEFERRED`
- `owner`:
- `due_date`: YYYY-MM-DD

## Description and evidence
- `description`:
- `affected_assets[]`: one string per affected asset/data class/user group.
- `exploitability`:
- `impact`:
- `evidence[]`: redacted report references; never include secrets or sensitive production data.

## Remediation
- `remediation`:
- `compensating_controls[]`: one string per control.

## Verification
Serialize these fields inside the nested `verification` object:
- `verification.commit`:
- `verification.result`: `PASS` / `FAIL` / `BLOCKED` / `NOT_RUN`
- `verification.evidence[]`:
- `verification.verified_by`:
- `verification.verified_at`: ISO 8601 date-time

## Risk acceptance (if applicable)
Serialize these fields inside the nested `risk_acceptance` object:
- `risk_acceptance.rationale`:
- `risk_acceptance.scope`:
- `risk_acceptance.approver`:
- `risk_acceptance.approval_reference`:
- `risk_acceptance.expires_at`: YYYY-MM-DD

Do not set status to `RISK_ACCEPTED` without a recorded approver, rationale, scope, approval reference, and expiry/review date. A finding marked `FIXED` is not `VERIFIED` until retesting produces evidence.
