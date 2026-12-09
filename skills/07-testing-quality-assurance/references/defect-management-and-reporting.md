# Defect Management and Quality Reporting

## Defect report

A useful defect report contains:
- Stable ID and concise title.
- Affected release/build/commit and environment.
- Requirement, workflow, or risk affected.
- Preconditions and reproducible steps.
- Expected and actual result.
- Reproduction frequency.
- Impact and severity rationale.
- Logs/screenshots/network traces with secrets removed.
- Workaround and affected user scope.
- Owner, status, and fix version.

## Severity and priority

Severity describes impact. Priority describes how urgently the defect should be addressed. They are related but not identical.

Example severity descriptions:
- Critical: severe security/privacy exposure, major data corruption/loss, or system-wide core workflow outage.
- High: major workflow unavailable or substantial user impact with no reasonable workaround.
- Medium: important behavior impaired with a workaround or limited scope.
- Low: minor issue, cosmetic defect, or limited inconvenience.

Adapt the scale to the product. Do not automatically equate a low-frequency defect with low severity.

## Triage

Consider:
- Actual user/business impact.
- Exploitability or data exposure.
- Likelihood and frequency.
- Workaround and recoverability.
- Release timing and blast radius.
- Legal, contractual, security, and safety obligations.

Only authorized owners may accept material residual risk. QA records the decision and its scope; it does not conceal the issue.

## Test summary report

Include:
- Build/commit and environment.
- Scope and test strategy.
- Counts by pass/fail/blocked/skipped/not run.
- Requirements and risk coverage.
- Open defects by severity/status.
- Flaky or unavailable test dependencies.
- Evidence links.
- Residual risk, exclusions, and recommendation.

Do not present a single pass percentage without denominator and coverage context.
