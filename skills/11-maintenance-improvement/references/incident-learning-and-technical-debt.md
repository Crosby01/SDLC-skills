# Incident Learning and Technical Debt

## Evidence-based incident review

A useful review captures:
- Impacted users, service, data, and workflows.
- Detection source and time, response timeline, and recovery.
- Confirmed observations separated from hypotheses.
- Contributing conditions across design, code, data, process, dependencies, and operations.
- Controls that prevented, detected, limited, or failed to limit impact.
- Recovery and communication effectiveness.
- Corrective/preventive actions, owners, dates, and verification.

Use a blameless approach focused on improving system conditions. Blameless does not mean avoiding accountability for completing agreed actions.

## Action quality

A useful corrective action:
- Addresses a contributing condition, not only a symptom.
- Has a named owner.
- Has a due or review date.
- Defines evidence of completion and how effectiveness will be measured.
- Identifies dependencies and required approvals.

A ticket being opened or marked done is not proof that the underlying risk has fallen.

## Technical debt

Record the debt's:
- Location/component and description.
- Origin or reason it was accepted.
- Repeated cost or risk it creates.
- Affected change areas and teams.
- Impact and likelihood rationale.
- Remediation options, effort, and side effects.
- Owner and proposed review date.
- Evidence that would show the debt was reduced.

Debt can be a rational trade-off. The objective is to make its consequences visible and revisit it when assumptions or costs change.

## Improvement measures

Select measures that reflect meaningful outcomes, for example:
- Repeat incident rate and time to detect/recover.
- Change failure rate and rollback frequency.
- Defect recurrence and customer-impact duration.
- Dependency age/support exposure.
- Build/deploy friction and lead time.
- Manual operational effort.
- Performance/reliability trends.
- Time spent maintaining fragile components.

Interpret measures in context. Avoid optimizing a metric at the expense of user experience, safety, or system maintainability.
