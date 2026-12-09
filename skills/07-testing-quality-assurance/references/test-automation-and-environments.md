# Test Automation and Environment Management

## Automation strategy

Automate checks that are repeated, deterministic enough, and valuable to run frequently. Keep manual exploratory work for areas requiring human observation, judgment, or new hypotheses.

Consider:
- Fast feedback in local development.
- CI checks on pull requests.
- Integration tests using isolated databases/services or controlled containers.
- Contract tests for shared APIs/events.
- End-to-end smoke tests on release candidates.
- Scheduled or pre-release performance/resilience checks where justified.

Avoid brittle tests coupled to incidental implementation detail. Prefer observable behavior and stable contracts.

## Test suite health

Track:
- Runtime and feedback time.
- Flaky test rate and known causes.
- Failure categorization.
- Environment dependency failures.
- Data/setup leakage between tests.
- Maintenance ownership.

A flaky test is not a passing test. Quarantine only with visible ownership, rationale, and expiry/review date. Do not permanently ignore failures to keep CI green.

## Test data safety

- Use synthetic or specifically authorized data.
- Mask or anonymize only with a verified process where real-like data is required.
- Avoid secrets and personal identifiers in fixtures and logs.
- Reset state deterministically.
- Use unique identifiers to avoid cross-run collisions.
- Ensure test accounts have minimum required privileges.
- Clean up temporary resources safely.

## Environment parity

Record meaningful differences between local, CI, staging, and production. Use configuration and dependency versions deliberately. A staging result is not proof of production behavior where topology, data, permissions, or integrations differ.

## Performance and destructive testing

Performance, load, stress, soak, chaos, and recovery testing must have:
- A stated question and target.
- Approved environment and capacity limits.
- Safe test accounts/data.
- Monitoring and stop conditions.
- Cost and external impact review.
- Cleanup and report storage.

Do not run high-volume or destructive experiments against production without explicit owner approval and a controlled plan.
