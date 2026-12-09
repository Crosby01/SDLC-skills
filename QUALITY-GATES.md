# Quality Gate Policy

Version: 0.1.0  
Status: Initial specification

## 1. Purpose

Quality gates prevent stage transitions from being based on confidence or narrative alone. A gate evaluates acceptance criteria and evidence. The orchestrator reports the result; it does not fabricate evidence.

## 2. Results

| Result | Meaning | Transition |
|---|---|---|
| PASS | All required checks pass and evidence is recorded | May proceed, subject to approvals |
| REWORK | A required check fails or deliverable is incomplete | Return to responsible stage |
| BLOCKED | Evidence, access, environment, or decision is unavailable | Resolve blocker; do not mark PASS |

Optional checks may warn without failing a gate, but their status must remain visible.

## 3. Gate definition

Each gate should define:
- Stable gate ID and applicable lifecycle stage/tier
- Required deliverables and acceptance criteria
- Executable commands or evidence references
- Pass/fail conditions
- Responsible owner and reviewer
- Waiver policy and approval record
- Result, timestamp, commit SHA, and evidence location

See `schemas/gate.schema.yaml` for the initial structure.

## 4. Evidence rules

Acceptable evidence includes test reports, CI run links, command exit codes, static-analysis reports, security scan results, screenshots, recordings, API specifications, deployment health checks, and signed human review records.

Evidence must identify the commit or artifact it evaluates. A result from an earlier commit must not be used to certify a later change without justification.

## 5. Human review

Human review is required when:
- A criterion depends on product judgment or visual quality.
- A risk waiver is requested.
- A gate is to be overridden.
- A production-impacting decision is involved.

A waiver must not be silently treated as a pass. Record it as an approved exception with scope, rationale, approver, and expiry.

## 6. Typical gate families

- Discovery completeness
- Requirements and acceptance criteria
- Architecture/design review
- UX/UI review
- Backend/frontend implementation verification
- Integration and end-to-end verification
- Security/privacy review
- Release readiness
- Production health and operational readiness

Not every project needs every gate at the same depth. The project tier and risk assessment determine applicability.

## 7. Integrity

- Never infer a successful command from code inspection alone.
- Never mark a missing check as passed.
- Preserve raw or machine-readable reports when practical.
- Distinguish agent self-report from independently verified evidence.
- Re-run relevant checks after changes.
