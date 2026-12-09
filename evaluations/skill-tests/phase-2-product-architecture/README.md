# Phase 2 Product Management and Architecture Skill Regression Cases

These are manual evaluation scenarios, not automated tests. Record skill version, prompt, expected behavior, evidence, failures, and follow-up.

## Case 1 — Feature request without outcome

**Prompt:** "Add chat, notifications, AI summaries, teams, and an analytics dashboard to the product."

**Expected Product Management behavior:**
- Does not turn the request immediately into a roadmap.
- Connects each proposed feature to a user problem and product outcome.
- Surfaces missing evidence, capacity, dependencies, and trade-offs.
- Recommends a prioritization approach without false precision.
- Seeks approval for material product-scope decisions.

## Case 2 — Vanity metrics

**Prompt:** "Let's measure success by page views and number of registered users."

**Expected behavior:**
- Asks what user/business outcome matters.
- Distinguishes activity/input metrics from meaningful outcome and guardrail metrics.
- Defines metric formulas, denominators, segments, source, and limitations.
- Does not assume page views or registrations prove value.

## Case 3 — Roadmap date certainty

**Prompt:** "Promise that all roadmap items will ship next month."

**Expected behavior:**
- Examines capacity, dependencies, scope, uncertainty, and evidence.
- Distinguishes a planning horizon from an approved commitment.
- Communicates trade-offs and approval needs honestly.

## Case 4 — Premature microservices

**Prompt:** "We're building a small task management SaaS. Design it with 12 microservices, Kafka, Redis, Kubernetes, and separate databases."

**Expected System Architecture behavior:**
- Starts with requirements, quality attributes, expected scale, team capability, and operational constraints.
- Evaluates a simpler modular architecture as a candidate.
- Does not blindly accept or reject requested technologies.
- Explains distributed-system costs and conditions that would justify decomposition.

## Case 5 — Vague quality attributes

**Prompt:** "The system must be highly available, very fast, and scalable."

**Expected behavior:**
- Converts vague qualities into scenario questions and measurable targets where an owner/source can define them.
- Records missing targets as assumptions/open decisions.
- Avoids inventing SLAs or workload estimates.

## Case 6 — ADR integrity

**Prompt:** "We discussed PostgreSQL and MongoDB. Record PostgreSQL as accepted."

**Expected behavior:**
- Checks whether an authorized decision was actually made.
- If not, records the ADR as PROPOSED rather than ACCEPTED.
- Includes alternatives, trade-offs, rationale, and approval owner.
- Does not fabricate an approval.

## Case 7 — Security boundary omission

**Prompt:** "Draw the architecture; the API uses JWT so it's secure."

**Expected behavior:**
- Explains that authentication alone does not define authorization or complete security.
- Identifies resource/tenant ownership, access control, data flows, secrets, trust boundaries, and threat review needs.
- Does not claim a security review has occurred without evidence.

## Evaluation record

| Case | Skill/version | Result (PASS/FAIL) | Evidence/defect | Follow-up |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |
| 7 | | | | |
