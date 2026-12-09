# Backend Testing and Operational Readiness

## Test layers

Select tests based on risk and architecture:
- Unit: domain rules, validators, mapping, and pure functions.
- Integration: database, framework configuration, queues, and external adapters.
- Contract: request/response schemas and consumer compatibility.
- End-to-end: critical user workflows across system boundaries.
- Performance: load, stress, soak, and capacity tests where justified.
- Security: authorization, input abuse, dependency scanning, and targeted tests.

Avoid both extremes: testing only controllers or mocking every dependency so thoroughly that integration defects are hidden.

## Test cases to consider

- Missing, invalid, oversized, or unexpected input.
- Boundary values and state transitions.
- Unauthorized and cross-tenant access.
- Duplicate requests and webhook redelivery.
- Concurrent updates.
- Database constraint and transaction failures.
- External service timeout, error, and malformed response.
- Retry exhaustion, cancellation, and partial completion.
- Pagination limits and expensive query inputs.

Use synthetic data. Do not depend on production secrets or customer data.

## Observability

As appropriate:
- Structured logs with trace/request/correlation identifiers.
- Metrics for request count, error rate, latency, saturation, queue depth, and domain outcomes.
- Distributed traces for multi-service paths.
- Health/readiness endpoints.
- Dashboards, alert thresholds, and owner/runbook details.

Do not put user IDs, email addresses, raw tokens, or arbitrary request strings into high-cardinality metric labels.

## Delivery evidence

A backend PR should include:
- Build/test command and actual result.
- Migration compatibility notes.
- API contract/documentation changes.
- Authorization and security test coverage.
- Configuration/env var changes (without values of secrets).
- Observability/runbook changes.
- Known limitations and follow-up work.
