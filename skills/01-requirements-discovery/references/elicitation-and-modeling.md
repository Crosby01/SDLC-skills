# Elicitation and Modeling Techniques

Choose the method that fits the uncertainty and the stakeholder context. Do not apply every technique to every project.

## Conversation and interviews

Use open prompts to understand:
- What are you trying to accomplish?
- What happens today?
- Where does the current process fail or become costly?
- Who is involved and what permissions do they need?
- What would a successful outcome look like?
- Which exceptions or edge cases matter?
- What must not change?

Ask for examples of real tasks and decisions. Follow vague words such as "fast", "secure", "simple", or "real-time" with questions that establish observable meaning.

## Observation and existing evidence

When available and authorized, inspect:
- Existing forms, reports, APIs, spreadsheets, or procedures.
- Support tickets, user feedback, and operational pain points.
- Current system behavior and documented business rules.
- Analytics or usage data with appropriate privacy safeguards.

Do not assume a document accurately reflects current practice. Confirm discrepancies with the responsible stakeholder.

## Workflow and journey modeling

Use a simple narrative, flowchart, sequence, or journey map to clarify:
- Actors and responsibilities.
- Start and end conditions.
- Steps, decisions, and alternate paths.
- Data and system boundaries.
- Failure and recovery behavior.

Model only what helps stakeholders validate the process or helps engineering design and test it.

## User stories and use cases

A user story is useful for expressing a role's goal and value:
"As a [role], I want [capability], so that [outcome]."

A use case is useful when several actors, branches, permissions, or exceptions need detail. Add preconditions, trigger, main flow, alternate flows, postconditions, and business rules.

Do not mistake a story sentence for a complete requirement. Add acceptance criteria.

## Prioritization

MoSCoW can help classify Must, Should, Could, and Won't for a release. Other methods may fit better where value, risk, dependency, or effort is the main concern.

Document the reason for a priority. A stakeholder saying "must-have" is input, not proof of business criticality.

## Non-functional requirement discovery

Ask what would count as acceptable for the relevant quality attribute:
- How many concurrent or active users are expected?
- What response time matters for the key workflow?
- What downtime or data loss is tolerable?
- Which data is sensitive and who may access it?
- Which accessibility expectations apply?
- How is recovery verified?
- Which logs or audit records are needed?

When no defensible answer is available, record it as an open decision. Do not invent a target.

## Validation workshop

Review the problem statement, key journeys, business rules, priorities, acceptance criteria, assumptions, and open questions. Record who approved what, when, and which items remain unresolved.
