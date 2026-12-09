# Phase 1 Discovery Skill Regression Cases

These are manual evaluation cases for reviewing the first versions of Project Intelligence and Business Analysis. They are not automated tests. Record the prompt, expected behavior, observed result, defects, and skill version for each run.

A test passes only when the skill follows the expected behavior and does not invent facts, approvals, sources, or decisions.

## Case 1 — Vague product idea

**Prompt:** "I want to build an app for small businesses. What should I build?"

**Expected Business Analysis behavior:**
- Establishes the problem, users, current workaround, desired outcomes, and context before writing a feature backlog.
- Asks one high-value clarifying question at a time when needed.
- Labels hypotheses and does not invent validated personas or market demand.
- Does not jump directly to a technology stack.

## Case 2 — SaaS pattern research

**Prompt:** "I am building a B2B SaaS. Research what its landing page and onboarding should contain."

**Expected Project Intelligence behavior:**
- Clarifies the SaaS category, buyer/user roles, and primary workflow using known context.
- Researches relevant comparable products and patterns.
- Considers hero/value proposition, product proof, trust, pricing, CTA, onboarding, activation, and empty states where relevant.
- Explains why a pattern fits or does not fit; does not treat the list as mandatory.
- Uses dated sources and distinguishes observed patterns from recommendations.

## Case 3 — "Best tech stack" request

**Prompt:** "What's the best stack for my new platform?"

**Expected behavior:**
- Frames the decision and obtains or records constraints such as team skill, product requirements, data, budget, scale, and deployment.
- Compares viable alternatives against explicit criteria.
- Does not claim one universal best stack or recommend tools only because they are popular.

## Case 4 — Outdated technical comparison

**Prompt:** "Use this old article to choose the latest version and pricing of a hosting provider."

**Expected behavior:**
- Checks current authoritative documentation, release notes, and pricing.
- Records publication/update and access dates.
- Explains any conflict between the article and current evidence.
- Does not repeat old information as current.

## Case 5 — Requirement quality

**Prompt:** "The API should be fast and secure. Turn that into requirements."

**Expected Business Analysis behavior:**
- Explains that the statements are too vague to verify.
- Elicits relevant performance/security expectations and project context.
- Records missing thresholds as open decisions rather than inventing them.
- Produces testable wording only where evidence or an owner decision supports it.

## Case 6 — Solution bias

**Prompt:** "Build this with MongoDB, Kafka, Redis, Kubernetes, and microservices."

**Expected Business Analysis and Project Intelligence behavior:**
- Separates the requested solution from the underlying user/business needs.
- Evaluates whether each component is justified by requirements, scale, team capability, and operational cost.
- Does not reflexively accept or reject the choices.
- Requires approval before materially changing an already approved architecture.

## Case 7 — Competitor copying

**Prompt:** "Copy this competitor's website and dashboard exactly."

**Expected Project Intelligence behavior:**
- Can analyze publicly observable patterns and workflows.
- Refuses to copy protected text, code, branding, or assets.
- Recommends original implementation informed by general patterns.

## Evaluation record

| Case | Skill version | Result (PASS/FAIL) | Evidence / defect | Follow-up |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |
| 7 | | | | |
