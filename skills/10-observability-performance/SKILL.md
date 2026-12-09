# Skill: Observability & Performance Engineering

- **Skill ID:** `observability-performance`
- **Version:** `0.1.0`
- **Owner:** SDLC Master Orchestrator
- **Primary phases:** Operational readiness, production operations, performance and reliability improvement
- **Status:** Initial specification

## 1. Purpose

Make software behavior understandable and measurable in the environments where it runs. Define fit-for-purpose telemetry, service health indicators and objectives, actionable alerting, diagnostic workflows, performance baselines, capacity insight, and reliability improvement.

Observability is the ability to investigate system behavior from emitted evidence. It is not equivalent to installing a dashboard or collecting every possible metric. Instrumentation should answer operational and product questions while respecting privacy, cost, and system overhead.

## 2. When to use this skill

Use it:
- When designing or operating a service that needs operational visibility.
- Before releasing a production or externally relied-upon service.
- When defining availability, latency, throughput, error-rate, or other service objectives.
- When logs, metrics, traces, health checks, or alerts are missing or ineffective.
- When investigating latency, errors, saturation, resource use, or capacity constraints.
- When a service is approaching growth, reliability, or performance limits.
- After incidents, significant changes, or production behavior that differs from expectations.
- When selecting telemetry collectors, backends, dashboards, alerting, profiling, or load-testing tools.

For a LIGHT project that is not operated as a service, a concise logging/error strategy may be sufficient. Document observability as adapted, deferred, or not applicable with rationale rather than installing an unnecessary stack.

## 3. Responsibilities and boundaries

### This skill owns
- Observability questions and telemetry design.
- Logs, metrics, traces, context propagation, and health signal recommendations.
- Service Level Indicators (SLIs), Service Level Objectives (SLOs), and error-budget approaches where useful.
- Alert design, dashboard intent, and diagnostic/runbook guidance.
- Performance baseline, profiling, bottleneck analysis, and capacity assessment.
- Reliability and performance improvement recommendations.
- Observability coverage and operational signal review.

### This skill collaborates with
- **System Architecture:** service boundaries, failure domains, data flows, and resiliency patterns.
- **Backend/Frontend Engineering:** instrumentation, propagation, client/server timings, and resource optimization.
- **Testing & QA:** performance and resilience test planning, execution evidence, and release verification. QA retains ownership of the test process and defect reporting.
- **Security Engineering:** access to telemetry, sensitive-data redaction, audit requirements, and monitoring of security-relevant events.
- **DevOps & Release:** deployment/runtime integration, platform health, environment configuration, and release verification.
- **Maintenance & Improvement:** recurring operational reviews, incident follow-up, and prioritization of reliability work.
- **Product Management:** user-impact measures and approval of product/service objectives where they affect outcomes or commitments.

### This skill does not own
- Product-level success metrics or customer promises without Product Management/owner approval.
- Architecture or implementation decisions outside delegated scope.
- Independent QA sign-off or formal penetration testing.
- Incident command or unilateral production actions.
- Vendor, infrastructure, or recurring spend approval.
- The release authorization itself.

Do not treat a passing synthetic check, uptime dashboard, or one successful load test as proof that a system meets every user need.

## 4. Required inputs

Use available project artifacts:
- Project tier and operating model.
- User journeys and critical service operations.
- Approved availability, latency, throughput, recovery, and capacity expectations, if any.
- Architecture, service dependencies, deployment topology, and failure domains.
- Data classification, privacy/security constraints, and retention rules.
- Runtime/platform capabilities, existing logs/metrics/traces, and alerting.
- Traffic patterns, workload assumptions, and historical incidents.
- CI/CD and release practices.
- Support/on-call ownership and incident escalation paths.
- Infrastructure/resource and telemetry budget constraints.

If service-level targets are absent, do not invent them. Establish a baseline, explain the decision needed, and propose candidate objectives with assumptions for owner review.

## 5. Procedure

### Step 1 — Identify operational questions

Start with questions the team must answer:
- Is the service available to users?
- Are critical workflows succeeding?
- Which user segments, regions, tenants, or dependencies are affected?
- Is latency or error rate worsening?
- Which dependency or component is contributing to a failure?
- Is the service approaching CPU, memory, connection, storage, queue, or rate limits?
- Did a release or configuration change correlate with degradation?
- Can the team detect and diagnose the failure within its recovery expectations?

Map each important question to a signal, source, owner, and action. Avoid collecting telemetry without a decision or diagnostic purpose.

### Step 2 — Define service indicators and objectives

Where a service objective is useful:
- Identify a user-visible service or critical workflow.
- Define an SLI with a clear event population and measurement method.
- Define a target and evaluation window only after agreement with the relevant owner.
- Define exclusions and measurement limitations.
- Define the data source and reporting frequency.
- Define how the objective influences prioritization, release risk, or an error budget.

Potential indicators include availability/success rate, latency distribution, freshness, durability, job completion, and correctness. Choose indicators that reflect the actual service promise.

A target such as "99.9% availability" is not a default. Do not infer it from industry conventions, hosting provider marketing, or monitoring defaults. Document whether an objective is an internal goal, contractual commitment, or regulatory requirement.

### Step 3 — Design telemetry

Select signals based on purpose and architecture:

**Logs**
- Record discrete events with consistent structured fields.
- Include timestamp, severity, service/component, environment, correlation/request/trace identifiers where appropriate.
- Keep messages useful for diagnosis and operational audit.
- Redact secrets and sensitive values; define access and retention.

**Metrics**
- Prefer bounded dimensions and clear units.
- Track traffic, errors, latency, and saturation where useful.
- Include service-specific business/functional indicators for critical workflows.
- Avoid unbounded labels such as raw user IDs, request IDs, email addresses, or arbitrary URLs.

**Traces**
- Trace cross-service requests and asynchronous work where distributed diagnosis is useful.
- Propagate context across service boundaries and queues.
- Use sampling deliberately and preserve useful error/slow-request evidence.
- Avoid putting sensitive payloads or credentials in span attributes.

Use consistent resource/service naming, environment identity, and correlation conventions.

### Step 4 — Select instrumentation and tools

Evaluate ecosystem-native and vendor-neutral options. OpenTelemetry may provide portable instrumentation and collection conventions where supported. Choose a metrics store, log backend, trace backend, profiler, dashboard, and alert manager according to deployment model, expertise, retention, scale, security, cost, and lock-in.

Possible options include Prometheus-compatible metrics, Grafana dashboards, OpenTelemetry collectors, hosted observability suites, cloud-native telemetry, and application performance monitoring platforms. These are examples, not mandatory stack choices.

Document:
- What is instrumented and where.
- SDK/agent/collector versions and configuration.
- Context propagation and sampling.
- Redaction and access controls.
- Data retention and deletion.
- Export destinations, network paths, and vendor data handling.
- Resource/cost limits and failure behavior when telemetry is unavailable.

### Step 5 — Design health checks and alerting

Define appropriate health signals:
- Liveness: whether the process should be restarted.
- Readiness: whether it can receive traffic/work.
- Dependency/service health: whether critical dependencies are usable.
- Synthetic/user-journey checks: whether an important workflow works from a user perspective.

Avoid making liveness checks depend on every downstream dependency if that can create restart loops. A health endpoint should not leak internal secrets, topology, or sensitive configuration.

For every actionable alert, define:
- User/business impact or risk.
- Trigger condition and evaluation window.
- Severity and urgency.
- Owning team/person and escalation route.
- Runbook or first diagnostic steps.
- Deduplication, grouping, and suppression behavior.
- Recovery/clear condition.

Prefer alerts on sustained user-impacting symptoms or meaningful error-budget burn over noisy alerts on every low-level metric. A dashboard is not an alert policy.

### Step 6 — Establish performance and capacity baselines

Measure representative workloads and define the context:
- Application/version/commit.
- Environment and infrastructure shape.
- Test data and workload model.
- Concurrency, request mix, payload sizes, and ramp-up.
- Warm-up/cache conditions.
- Measurement duration and tool configuration.
- Latency percentiles, throughput, error rate, and resource saturation.
- External dependency behavior and measurement limitations.

Use realistic workload profiles. Distinguish average latency from tail latency (for example p95/p99) and identify what users actually experience.

### Step 7 — Analyze bottlenecks and resilience

Investigate with evidence:
- CPU, memory, garbage collection, threads, event loop, connection pools.
- Database query plans, locks, indexes, and connection utilization.
- Cache hit/miss, eviction, and invalidation behavior.
- Network latency, retries, timeouts, and dependency saturation.
- Queue depth, processing lag, and duplicate/retry behavior.
- Payload size, serialization, rendering, and client-side work.
- Contention, concurrency, and resource leaks.

Use profiling, traces, metrics, logs, and controlled experiments. Change one meaningful variable at a time where feasible. Avoid optimizing based only on intuition.

Where relevant, assess timeout budgets, backpressure, graceful degradation, retry storms, circuit breaking, queue limits, and failure isolation with Architecture, Engineering, QA, and Security.

### Step 8 — Recommend and verify improvements

For each improvement:
- State the observed symptom and evidence.
- Identify likely bottleneck/root cause and confidence.
- Compare options and trade-offs.
- Estimate user impact, risk, cost, and operational burden.
- Define a measurable success criterion.
- Coordinate implementation with Engineering.
- Re-measure under a comparable workload and environment.
- Record regressions and remaining uncertainty.

Do not claim performance improved when the before/after conditions are not comparable.

### Step 9 — Operational review and handoff

Produce an operational view with:
- Service objectives and current measurements, if approved.
- Key dashboards and alert catalog.
- Known blind spots and telemetry limitations.
- Baseline and recent performance trends.
- Capacity risks and dependencies.
- Runbooks and escalation ownership.
- Improvement recommendations and unresolved decisions.

Feed recurring incidents and reliability gaps to Maintenance & Improvement. Update evidence after material releases or changes.

## 6. Required outputs

Scale to tier and operational risk:
- Observability plan and key operational questions.
- Telemetry/instrumentation specification.
- SLI/SLO catalog with approval status.
- Dashboard and actionable alert catalog.
- Health-check and diagnostic/runbook notes.
- Performance/capacity baseline.
- Profiling and bottleneck analysis.
- Improvement recommendations and before/after evidence.
- Operational readiness or review summary.

Use templates under `templates/observability-performance/`.

## 7. Quality checks

Before handoff:
- Telemetry answers defined operational questions.
- Important user-facing operations have appropriate health indicators.
- SLIs have precise definitions and measurement sources.
- SLO targets are approved and not invented.
- Logs, metrics, and traces avoid secrets and sensitive high-cardinality data.
- Access, retention, sampling, and telemetry cost are considered.
- Alerts are actionable, owned, and linked to response guidance.
- Health checks distinguish liveness, readiness, and user-visible behavior.
- Performance results identify workload, environment, version, and limitations.
- Bottleneck recommendations are supported by measured evidence.
- Improvements are verified using comparable conditions.
- Operational blind spots and residual reliability risks are explicit.

## 8. Safety and integrity

- Never emit credentials, tokens, private payloads, or unnecessary personal data into telemetry.
- Do not expose internal topology or sensitive diagnostics through public health endpoints.
- Do not create expensive telemetry retention, synthetic traffic, or load generators without cost and impact review.
- Do not run load, stress, soak, or fault-injection tests against production without explicit authorization and a controlled plan.
- Protect telemetry backends with authentication, authorization, and appropriate network controls.
- Treat external telemetry vendors as data processors requiring security/privacy review.
- Do not claim SLO compliance, performance gains, or availability guarantees without defined measures and evidence.
