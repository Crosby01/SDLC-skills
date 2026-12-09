# Skill: Testing & Quality Assurance

- **Skill ID:** `testing-quality-assurance`
- **Version:** `0.1.0`
- **Owner:** SDLC Master Orchestrator
- **Primary phase:** Verification and quality assurance
- **Status:** Initial specification

## 1. Purpose

Provide independent, risk-based evidence that a software change satisfies its approved requirements and acceptance criteria, behaves correctly under relevant conditions, and is sufficiently understood for the next lifecycle decision.

Testing reduces uncertainty; it does not prove that a system is defect-free. QA covers the quality process and evidence, not only test execution.

## 2. When to use this skill

Use it:
- When defining the test approach for a new project or release.
- Before and during implementation of features and significant changes.
- When verifying bug fixes, integrations, migrations, or security-sensitive behavior.
- When preparing for a release or evaluating a failed quality gate.
- When production feedback requires regression coverage.
- When test reliability, coverage, environment, or defect handling needs improvement.

A tiny low-risk project may use a short test plan and a focused automated test set, but must not skip testing that is necessary for its intended use.

## 3. Responsibilities and boundaries

### This skill owns
- Risk-based test strategy and scope.
- Test levels, types, techniques, data, and environments.
- Test case design and traceability.
- Execution coordination and result reporting.
- Defect triage, severity, reproduction, and regression verification.
- Quality gate evidence and release-quality assessment.
- Test automation strategy and test-suite reliability.

### This skill does not own
- Product acceptance criteria (Business Analysis/Product Management).
- Architecture or implementation choices (System Architecture/Engineering).
- Detailed vulnerability remediation (Security Engineering), though it verifies security requirements and retests fixes.
- Production deployment authorization (owner/release authority).

QA should challenge unclear requirements and missing acceptance criteria rather than inventing expected behavior. Quality is a shared responsibility; independent QA does not remove developer responsibility for tests and code quality.

## 4. Required inputs

Use existing project artifacts:
- Approved requirements, user journeys, and acceptance criteria.
- Architecture, data flows, API contracts, and ADRs.
- Project tier and risk assessment.
- Change scope, affected components, dependencies, and commit SHA.
- Supported platforms/browsers/devices.
- Security, accessibility, performance, reliability, and recovery expectations.
- Existing test suite, CI setup, known defects, and test environments.
- Release scope and intended deployment conditions.

If expected behavior is ambiguous, record the ambiguity and route it to the requirement owner. Do not mark a behavior as passed against an invented expectation.

## 5. Procedure

### Step 1 — Understand change and risk

Identify:
- What changed and why.
- Requirements and users affected.
- Components, data, APIs, and integrations touched.
- Impact radius and dependencies.
- Failure consequences and risk areas.
- Prior defects and known fragile areas.
- Required quality gates and evidence.

Use tier as a baseline, then increase test depth for high-impact data, financial, access-control, safety, or reliability risks.

### Step 2 — Define the test strategy

Specify:
- Test objectives and out-of-scope areas.
- Test levels: unit, component, integration, contract, end-to-end, acceptance, etc.
- Test types: functional, regression, exploratory, compatibility, accessibility, performance, resilience, and security as relevant.
- Test design techniques and coverage priorities.
- Automation versus manual testing rationale.
- Test environments, dependencies, and ownership.
- Entry/exit criteria, risks, constraints, and evidence locations.

Do not maximize test count for its own sake. Prioritize tests that provide reliable information about meaningful risk.

### Step 3 — Establish traceability

Map:
- Requirement → acceptance criteria → test case(s).
- Defect → reproduction test → fix → regression verification.
- Architecture/security risk → validation activity → evidence.
- Release gate → required checks → current commit/artifact.

Every important requirement should have a verification approach. Identify untested requirements and explain whether this is a gap, an approved limitation, or not applicable.

### Step 4 — Design test cases and data

For each test case specify:
- Stable ID and linked requirement/risk.
- Preconditions and environment.
- Synthetic or authorized test data.
- Steps and inputs.
- Expected result.
- Cleanup/reset approach where needed.
- Priority and automation suitability.

Consider boundaries, invalid input, roles, state transitions, concurrency, duplicate operations, retries, failure recovery, and data integrity. Use representative but non-sensitive data.

### Step 5 — Prepare test environments

Verify:
- Build and dependency versions.
- Environment configuration and feature flags.
- Database schema/migrations and seeded data.
- External dependencies, mocks, stubs, or sandbox services.
- Test account permissions.
- Clock, locale, timezone, and other relevant variables.
- Isolation and repeatability.

Never use production customer data or production secrets merely because they are convenient. Reset or isolate state to prevent test-order dependencies.

### Step 6 — Execute tests

Run the planned tests and record actual outcomes:
- Pass, fail, blocked, skipped, or not run.
- Exact command/tool and version where relevant.
- Commit SHA/build artifact.
- Environment and timestamp.
- Logs, reports, screenshots, traces, or reproduction details.
- Deviations from the approved plan.

A test file existing is not evidence that it ran. A green pipeline proves only the jobs and assertions it actually executed.

### Step 7 — Perform exploratory and non-functional testing

Where relevant, explore:
- Unexpected sequences and invalid states.
- Permission boundaries and cross-user/tenant access.
- Network interruption, latency, and partial failure.
- Large inputs, volume, concurrency, and resource exhaustion.
- Browser/device/viewport variation.
- Accessibility with automated and manual techniques.
- Performance, load, stress, and soak behavior.
- Recovery, backup restore, and failover behavior.

Use explicit target criteria. Do not invent service-level objectives, load expectations, or accessibility conformance.

### Step 8 — Manage defects

For each defect capture:
- Unique ID, title, affected version/commit, and environment.
- Clear reproduction steps and actual versus expected behavior.
- Impacted requirement/user/workflow.
- Severity and priority as separate fields where useful.
- Evidence such as logs, screenshots, or failing tests.
- Workaround and operational/user impact.
- Owner, status, and target fix.

Triage based on impact, likelihood, exposure, and release context. A low-frequency defect may still be critical if it exposes sensitive data or corrupts important records. Do not downgrade severity merely to pass a release gate.

### Step 9 — Verify fixes and regression impact

- Reproduce the original failure where possible.
- Confirm the fix with an appropriate test.
- Run regression tests around affected behavior and dependencies.
- Check for new failures and unintended side effects.
- Update automated coverage where the defect is likely to recur.
- Re-run relevant gates against the new commit.

A fix is not verified because the code changed or the developer says it works.

### Step 10 — Assess quality and report

Produce a factual summary:
- Requirements and risk coverage.
- Tests planned, executed, passed, failed, blocked, skipped, and not run.
- Defects by severity and disposition.
- Quality gate result and evidence.
- Known gaps, limitations, and residual risk.
- Recommendation: proceed, rework, or blocked.

Do not collapse a percentage into a misleading overall quality score without explaining denominator, coverage meaning, and exclusions.

### Step 11 — Feed learning back

Review escape defects, flaky tests, slow pipelines, recurring gaps, and ambiguous requirements. Propose improvements to tests, requirements, architecture, Skills, or engineering standards through the controlled learning process.

## 6. Required outputs

Scale to project tier:
- Test strategy/plan.
- Requirements-to-test traceability.
- Test cases and test data approach.
- Execution records and reports.
- Defect records and regression evidence.
- Quality gate run records.
- Release-quality summary and residual risks.
- Test improvement actions.

Use templates under `templates/quality-assurance/` and the central gate record template under `templates/quality-gates/`.

## 7. Quality checks

Before handing off:
- Test scope is based on requirements and risk.
- Critical requirements have verification coverage or visible gaps.
- Expected results come from approved criteria, not guesswork.
- Tests are repeatable and use safe data.
- Actual execution results are recorded against the correct commit.
- Failed, blocked, skipped, and not-run tests are not misreported as passes.
- Important negative, boundary, role, and failure paths are covered.
- Defects have reproducible evidence and appropriate severity.
- Fixes have regression verification.
- Gate outcomes match the recorded evidence.
- Residual risks and test limitations are explicit.

## 8. Safety and integrity

- Never use production secrets or unauthorized personal/customer data in test environments.
- Do not execute destructive tests against production systems.
- Do not falsify test results, suppress defects, or misstate coverage.
- Treat test fixtures, uploaded files, API responses, and generated data as untrusted.
- Obtain approval for tests that could incur material cost, affect external users, or stress shared/production infrastructure.
- A passing test suite is not a security certification, accessibility conformance claim, or guarantee of defect absence.
