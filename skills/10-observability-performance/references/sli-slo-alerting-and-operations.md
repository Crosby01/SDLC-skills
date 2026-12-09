# SLI, SLO, Alerting, and Operational Review

## Service Level Indicator (SLI)

An SLI is a quantitative measure of a user-relevant service property. Define:
- Service/workflow and user population.
- Good-event and total-event definitions.
- Measurement source and query/logic.
- Evaluation window and exclusions.
- Data quality and known blind spots.

Examples include successful request ratio, request latency distribution, scheduled job completion, data freshness, or successful completion of a critical workflow.

## Service Level Objective (SLO)

An SLO is a target for an SLI over a defined window. A candidate SLO should include:
- Owner and approval status.
- SLI definition and target.
- Evaluation window.
- Data source and reporting frequency.
- Scope, exclusions, and error-budget interpretation.
- Review date and change history.

Do not copy a generic availability percentage without a product-specific decision. An internal SLO is not automatically an SLA or contractual commitment.

## Error budget

Where the team adopts an SLO, an error budget can help balance reliability work and change velocity. Define how it is calculated, the response to burn, who makes trade-offs, and whether any release controls apply. Do not invent automatic release freezes or policy consequences.

## Alert design

A useful alert:
- Indicates user/business impact or a risk requiring action.
- Has a threshold/window that filters transient noise.
- Includes severity, owner, escalation path, and runbook.
- Avoids duplicate pages for the same incident.
- Defines when it should clear.
- Is reviewed for false positives, missed events, and alert fatigue.

Use symptom-oriented alerts for user impact and supporting cause signals for diagnosis. Not every dashboard threshold deserves a page.

## Operational review

Review:
- Service objective trends and error-budget use where applicable.
- Incidents, near misses, and customer-impacting failures.
- Alert volume, missed detections, and runbook effectiveness.
- Deployment correlation and dependency health.
- Capacity constraints and performance trends.
- Telemetry gaps, retention, access, and cost.
- Improvement actions, owners, and due/review dates.

Capture decisions and follow-up in the product repository.
