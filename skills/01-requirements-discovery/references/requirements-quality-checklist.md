# Requirements Quality Checklist

Use this checklist when validating a draft or approved requirements baseline.

## Requirement quality

A good requirement is:
- **Necessary:** tied to a business/user need or an explicit constraint.
- **Clear:** one reasonable interpretation.
- **Atomic:** does not hide several unrelated behaviors in one statement.
- **Feasible:** plausible within known technical, budget, and policy constraints.
- **Consistent:** does not contradict another requirement or business rule.
- **Verifiable:** can be checked through inspection, demonstration, analysis, or test.
- **Traceable:** has a stable ID and a source or rationale.

## Acceptance criteria quality

Check that criteria:
- Describe observable outcomes, not implementation details unless required.
- Cover the main path and material exception paths.
- Include role/authorization behavior when relevant.
- Specify data outcomes and side effects.
- State thresholds only when an authoritative decision or source exists.
- Can be mapped to one or more tests or review evidence.

## Common defects

- "The system should be user-friendly." No observable definition.
- "The API must be fast." No agreed measurement or threshold.
- "Use PostgreSQL." This is a solution/technology decision, not a user requirement, unless a real constraint requires it.
- "Admins can manage everything." Undefined role, scope, and permitted actions.
- "Send notifications." Missing trigger, recipient, channel, timing, failure behavior, and user controls.
- "Support payments." Missing payment methods, lifecycle, refunds, failed payments, currency, and provider constraints.

## Baseline integrity

Before marking requirements approved, confirm:
- The correct owner/stakeholder reviewed them.
- Decisions and unresolved items are recorded.
- Scope changes have an impact assessment.
- The baseline version and approval date are present.
- Drafts are not described as approved.
