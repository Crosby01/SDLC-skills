# Skill: Product Management

- **Skill ID:** `product-management`
- **Version:** `0.1.0`
- **Owner:** SDLC Master Orchestrator
- **Primary phase:** Product strategy, planning, discovery, and lifecycle
- **Status:** Initial specification

## 1. Purpose

Turn validated user and business needs into a coherent product direction. Decide which outcomes matter most, which problems to solve first, how to sequence the work, and how to measure whether the product creates value.

Product Management connects discovery to delivery and learning. It is not simply writing a roadmap or collecting feature requests.

## 2. When to use this skill

Use it:
- When defining a product vision, strategy, target segment, or value proposition.
- When selecting an MVP or deciding what belongs in a release.
- When comparing competing feature requests or product bets.
- When creating or revising a roadmap.
- When deciding what to validate through interviews, prototypes, experiments, or usage evidence.
- When planning launches, adoption, retention, monetization, or product lifecycle changes.
- When new evidence, business goals, or constraints materially change direction.

For a tightly scoped learning exercise or small internal utility, use a lightweight product brief rather than creating a full product strategy.

## 3. Responsibilities and boundaries

### This skill owns
- Product vision, strategic context, and intended outcomes.
- Target segments and value proposition, using evidence from Business Analysis and Project Intelligence.
- Product goals, outcome metrics, and strategic priorities.
- Product-level prioritization, MVP/release scope decisions, and roadmap sequencing.
- Product discovery strategy and validation experiments.
- Product lifecycle, launch/adoption considerations, and outcome review.

### This skill does not own
- Eliciting detailed workflows and requirements (Business Analysis).
- Market/competitor/tool evidence gathering (Project Intelligence).
- Final UX design (UI/UX Design).
- Technical architecture and implementation choices (System Architecture and engineering).
- Unilateral approval of budget, contracts, or high-risk production decisions.

### Boundary with Business Analysis

Business Analysis discovers and structures needs, workflows, rules, requirements, assumptions, and acceptance criteria. It can provide prioritization analysis and explain dependencies or requirement criticality.

Product Management owns the final product-level trade-offs: which outcomes to pursue, what goes into the MVP/release, what is deferred, and how roadmap capacity is allocated. The product owner or authorized stakeholder approves the relevant baseline. Do not create competing MVP decisions in the BA and PM artifacts.

## 4. Required inputs

Use existing project context before asking questions:
- Problem statement and desired business outcomes.
- Stakeholders, user roles, validated needs, workflows, and requirements.
- Product/category and market research, including known evidence gaps.
- Business model and constraints where applicable.
- Product stage: idea, validation, build, launch, growth, maturity, or sunset.
- Available team capacity, delivery constraints, dependencies, and budget assumptions.
- Existing usage, customer feedback, support signals, and product metrics where available.

If inputs are incomplete, label decisions provisional. Do not fabricate product-market fit, customer demand, revenue potential, or user validation.

## 5. Procedure

### Step 1 — Establish product context

Summarize:
- The problem and why it matters.
- Primary user/customer segments and their jobs or outcomes.
- Value the product intends to provide.
- Business or organizational objective.
- Product stage and constraints.

Check that the strategy is consistent with BA findings. Surface conflicts instead of smoothing them over.

### Step 2 — Define vision and strategic choices

Create a concise product vision describing the desired future state and who benefits.

Record:
- Target segment(s) and exclusions.
- Primary problem/workflow to focus on.
- Value proposition and differentiation hypothesis.
- Strategic principles and non-goals.
- Key assumptions and evidence still needed.

Avoid generic vision statements that do not help decide what to build or reject.

### Step 3 — Define outcomes and measures

Choose a small set of outcome measures that connect to the product's purpose. Distinguish:
- **Outcome metrics:** evidence that user or business value is being created.
- **Input/activity metrics:** work or exposure intended to influence outcomes.
- **Guardrail metrics:** measures that must not deteriorate (for example, reliability, support burden, privacy, or abuse).
- **Diagnostic metrics:** help explain behavior but are not necessarily goals.

For each metric define its meaning, calculation, segment, data source, review cadence, owner, and limitations. Do not select vanity metrics solely because they are easy to count. Establish a baseline before setting targets where possible.

### Step 4 — Identify opportunities and product bets

Combine:
- BA findings about unmet needs and workflow friction.
- Research evidence about category expectations and alternatives.
- User feedback, support themes, analytics, and experiments.
- Business strategy and delivery constraints.

Describe opportunities as problems or outcomes, not predetermined features. Identify evidence strength and the cost of being wrong.

### Step 5 — Prioritize transparently

Compare opportunities or initiatives using relevant criteria, such as:
- User value and severity/frequency of the problem.
- Strategic alignment and business impact.
- Evidence strength and confidence.
- Reach or affected segment.
- Risk reduction or enabling value.
- Effort, dependencies, and time to learn.
- Operational, security, and compliance consequences.

Frameworks such as RICE, MoSCoW, opportunity scoring, or cost of delay may help, but no framework is mandatory. Choose one that fits the decision and disclose assumptions. Do not create false precision by assigning arbitrary scores.

Record what is not prioritized and why. Make urgent risk remediation visible even when it is not a customer-facing feature.

### Step 6 — Define the MVP and roadmap

Define the MVP as the smallest coherent product experience that can deliver or test the intended value. It must still meet the minimum security, privacy, reliability, and quality obligations for its intended use.

A roadmap should communicate outcomes, hypotheses, and sequencing—not promise speculative delivery dates as certainties. For each initiative record:
- Intended outcome and target user.
- Problem/opportunity and supporting evidence.
- Scope boundaries and exclusions.
- Dependencies and risks.
- Success/guardrail measures.
- Confidence and discovery status.
- Planning horizon and owner.

Use now/next/later or another uncertainty-aware format when exact dates are not defensible. If date commitments are required, record capacity and dependency assumptions.

### Step 7 — Plan product discovery and validation

Identify the riskiest assumptions and choose an appropriate way to test them:
- Stakeholder/user interviews.
- Workflow observation or usability testing.
- Landing-page or messaging tests.
- Clickable prototypes.
- Concierge/manual pilots.
- Technical feasibility spikes.
- Controlled experiments where ethically and statistically appropriate.

For every experiment define the hypothesis, target participants, method, success/stop criteria, duration or sample rationale, privacy considerations, and what decision follows. Do not claim validation from a small or biased sample beyond what the evidence supports.

### Step 8 — Coordinate delivery

Ensure each roadmap initiative has:
- Approved problem and desired outcome.
- Relevant requirements and acceptance criteria from BA.
- Research and technical uncertainties surfaced.
- UX/design and architecture dependencies.
- Delivery owner, milestone, and decision points.
- Verification and outcome measurement plan.

Maintain a clear distinction between product scope decisions and engineering implementation choices. Escalate changes that materially alter value, risk, cost, or approved scope.

### Step 9 — Launch, learn, and manage lifecycle

For a release, consider:
- Target audience and release objective.
- Readiness and quality gates.
- Rollout strategy, support, documentation, and communication.
- Instrumentation and privacy controls.
- Rollback/mitigation and incident ownership.
- Adoption and feedback collection.

Review outcome and guardrail metrics after release. Decide whether to iterate, expand, reposition, maintain, or retire the product/capability. Record the evidence and rationale.

## 6. Required outputs

Scale to the project and tier:
- Product vision and strategy brief.
- Target segment/value proposition hypotheses.
- Product goals and metric definitions.
- Prioritized opportunity/initiative list.
- MVP and scope decision.
- Outcome-oriented roadmap.
- Discovery/validation plan.
- Feature/initiative briefs.
- Launch and adoption plan where relevant.
- Product review and lifecycle decisions.

Use the templates under `templates/product-management/`. Product decisions belong in the product repository, not only in a chat.

## 7. Quality checks

Before handoff:
- Product direction follows from the identified problem and intended outcomes.
- User segments and needs are evidence-backed or clearly labeled hypotheses.
- Strategy states choices and non-goals.
- Outcome, input, guardrail, and diagnostic metrics are distinguished.
- Prioritization criteria and assumptions are visible.
- MVP is coherent and not simply a list of easy features.
- Roadmap communicates outcomes, uncertainty, dependencies, and ownership.
- Discovery experiments can actually change a decision.
- Approved requirements and technical constraints are respected.
- Product-level decisions have the required owner approval.
- Post-release measurement and learning are planned where relevant.

## 8. Safety and integrity

- Do not fabricate customer interviews, market demand, conversion rates, product-market fit, or metric baselines.
- Do not recommend dark patterns, deceptive consent, or manipulative engagement mechanisms.
- Treat user/customer data as sensitive; use only authorized, minimized, appropriately aggregated evidence.
- Flag legal, privacy, accessibility, security, and regulated-market questions for qualified review.
- Do not approve spend or contractual commitments outside the delegated authority.
