# Telemetry Design and Data Handling

## Start with a question

For each signal, document:
- Operational/product question.
- Signal type and event/measurement definition.
- Producing component and collection point.
- Required context and dimensions.
- Owner and intended response.
- Destination, access, and retention.
- Known blind spots and collection overhead.

Do not add telemetry merely because a tool supports it.

## Three common signal types

### Logs
Use structured events for discrete state changes, failures, audit-relevant activities, and diagnostic context. Define severity conventions and stable field names. Use correlation identifiers to connect a request's activity, but do not place personal identifiers in searchable fields unless required and approved.

### Metrics
Use numerical measurements and bounded dimensions for trends, rates, ratios, and aggregation. Prefer explicit units and consistent naming. Avoid labels that grow with every request or user, as they can create high cardinality and cost.

### Traces
Use spans to understand request flow and dependency timing across service boundaries. Propagate trace context deliberately. Choose sampling that retains representative normal traffic and useful failure/slow-request evidence.

## OpenTelemetry and portability

OpenTelemetry is a vendor-neutral set of APIs, SDKs, semantic conventions, and collection components for telemetry. It may reduce instrumentation coupling, but does not remove the need to choose compatible exporters, storage, retention, access controls, and operational ownership.

Check language/framework support and current maturity before adoption. Keep vendor-specific attributes and query dependencies isolated where practical.

## Privacy and security

- Classify telemetry content and access.
- Redact tokens, cookies, passwords, payment values, and unnecessary personal data.
- Avoid full request/response body capture by default.
- Define access by role and environment.
- Set retention and deletion periods from business, privacy, and operational requirements.
- Encrypt transmission and storage where required.
- Protect telemetry endpoints from public ingestion abuse.
- Ensure test telemetry cannot be confused with production data.

## Reliability of telemetry

Telemetry pipelines can fail or lag. Define whether the application should buffer, drop, or backpressure when exporters are unavailable. Avoid letting observability failures destabilize the service being observed. Monitor the collector and telemetry pipeline itself when it is operationally important.
