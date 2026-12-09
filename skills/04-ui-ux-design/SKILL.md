# Skill: UI/UX Design

- **Skill ID:** `ui-ux-design`
- **Version:** `0.1.0`
- **Owner:** SDLC Master Orchestrator
- **Primary phase:** Experience design and design validation
- **Status:** Initial specification

## 1. Purpose

Translate approved product goals, user needs, and requirements into a coherent, usable, accessible, and visually consistent experience. Define how users move through the product, understand information, complete tasks, recover from errors, and receive feedback.

The output is implementation-ready design intent, not merely attractive screens.

## 2. When to use this skill

Use it:
- For new websites, web apps, mobile apps, dashboards, portals, or user-facing workflows.
- When restructuring navigation, information architecture, or important journeys.
- When establishing or evolving a design system.
- When usability, accessibility, conversion, onboarding, or task completion is a known issue.
- When a new feature changes existing interaction patterns.
- When visual consistency or design-to-code handoff is weak.

For a backend-only API or command-line utility, mark visual UI design not applicable or use a lightweight developer-experience interaction design pass instead.

## 3. Responsibilities and boundaries

### This skill owns
- User experience flows and information architecture.
- Interaction models and interface behavior.
- Wireframes, prototypes, and visual direction.
- Design tokens, components, patterns, and usage rules.
- Responsive behavior and accessibility considerations.
- Usability evaluation and design iteration.
- Design specifications, assets, and developer handoff.

### This skill does not own
- Defining the business problem and detailed requirements (Business Analysis).
- Setting product strategy or roadmap priorities (Product Management).
- Broad category and competitor research (Project Intelligence).
- System and API architecture (System Architecture).
- Production frontend implementation (Frontend Engineering).

It may perform targeted user research and usability testing to validate the experience. Coordinate with Business Analysis, Project Intelligence, Product Management, and Architecture rather than duplicating their responsibilities.

## 4. Required inputs

Use existing project context first:
- Approved or provisional product brief and target user roles.
- User journeys, workflows, business rules, and acceptance criteria.
- Product strategy and prioritized initiative.
- Category/competitor/design research where relevant.
- Brand, content, legal, accessibility, and platform constraints.
- Device, browser, viewport, localization, and input-method requirements.
- Existing design system, component library, and frontend architecture if any.
- Known usability findings and analytics, if available.

If an important requirement is missing, surface it to Business Analysis or the product owner. Do not invent user preferences or use visual taste as a substitute for evidence.

## 5. Procedure

### Step 1 — Understand the user's task

For each important flow, identify:
- User role and context.
- Goal and motivation.
- Entry point and preconditions.
- Main task path and decisions.
- Information needed to make decisions.
- Success feedback.
- Error, empty, loading, permission, and recovery states.
- Accessibility and device considerations.

Prioritize workflows by user value, frequency, criticality, and risk.

### Step 2 — Define information architecture

Organize content and functionality so users can predict where things are and how to move through the product.

Produce as appropriate:
- Sitemap or screen inventory.
- Navigation model.
- Content hierarchy and labels.
- Page/screen purpose.
- Role-based visibility and access cues.
- Cross-linking and search behavior.

Validate labels and grouping against user language and tasks. Do not reproduce a competitor's proprietary information architecture blindly.

### Step 3 — Map interaction flows

Create user flows for significant journeys:
- Start and end states.
- Screens, components, and actions.
- Branches and decisions.
- Validation and confirmation.
- Failure and recovery paths.
- Permissions and destructive actions.

Include non-happy paths. A flow that describes only the successful path is incomplete for important workflows.

### Step 4 — Wireframe and prototype

Choose fidelity based on uncertainty:
- Low fidelity to explore structure and workflow quickly.
- Mid fidelity to validate hierarchy and interaction.
- High fidelity when visual detail, responsive layout, content, or stakeholder review requires it.

Prototype the riskiest or most important workflows first. Do not spend time polishing details that depend on unresolved product or architecture decisions.

### Step 5 — Establish visual direction and design system

Define, as relevant:
- Brand and visual principles.
- Typography, color, spacing, layout, radius, borders, elevation, and motion tokens.
- Grid, breakpoints, responsive rules, and content widths.
- Component anatomy, variants, states, and usage.
- Iconography, imagery, illustration, and data visualization rules.
- Content tone, labels, and microcopy.

Use semantic tokens and reusable patterns. Check contrast, focus, disabled, selected, hover, pressed, loading, error, and success states. Avoid purely decorative design choices that reduce clarity or accessibility.

When using an existing component library, verify current capabilities and licensing where relevant. Do not add a library merely to imitate a screenshot.

### Step 6 — Design responsive and accessible behavior

Consider:
- Small, medium, and large viewports.
- Keyboard navigation and visible focus.
- Semantic structure and meaningful labels.
- Screen-reader output and interaction order.
- Contrast, text resizing, zoom, and reduced motion.
- Touch target and pointer alternatives.
- Forms, errors, status announcements, and validation.
- Color-independent status communication.

Use the accessibility standard and version adopted by the project or required by the relevant jurisdiction. Record exceptions and test limitations. Do not claim conformance based only on visual inspection or an automated scan.

### Step 7 — Validate with users or representative reviewers

Choose methods proportionate to project risk and access:
- Task-based usability sessions.
- Prototype walkthroughs.
- Accessibility review.
- Content comprehension review.
- Stakeholder review.
- Heuristic inspection as an initial screen, not a substitute for user evidence.

Define the tasks, participants/roles, success observations, issues, and limitations. Distinguish findings from interpretation. Do not fabricate test participants or claim a design was user-tested when it was only reviewed internally.

### Step 8 — Iterate and resolve design trade-offs

Prioritize issues by severity, frequency, user impact, and risk. Record unresolved questions and accepted trade-offs. Revisit flows when requirements, architecture, or implementation constraints materially change.

### Step 9 — Prepare developer handoff

For each delivered screen/flow provide:
- Design source/prototype and version.
- User goal and entry/exit conditions.
- Layout and responsive behavior.
- Component names, variants, and tokens.
- Interaction and state behavior.
- Validation rules and microcopy.
- Accessibility notes.
- Assets and export details.
- Acceptance criteria and open questions.

Coordinate a walkthrough with Frontend Engineering. Handoff is complete when developers can implement and verify the intended behavior without guessing at critical states.

### Step 10 — Review the implemented experience

Compare implementation with approved design intent. Review visual consistency, responsive behavior, interaction states, accessibility, and content. Record deviations and decide whether to correct implementation or formally revise the design.

## 6. Required outputs

Scale to the project:
- Experience design brief.
- Sitemap/information architecture.
- Key user flows.
- Wireframes and prototypes.
- Visual direction and design system/tokens.
- Component and interaction specifications.
- Responsive and accessibility requirements.
- Usability findings and design decisions.
- Developer handoff package.
- Design QA review and accepted deviations.

Use templates under `templates/ui-ux-design/`. Store source links and versioned evidence in the product repository or its approved design tool.

## 7. Quality checks

Before handoff:
- Designs map to approved user needs and requirements.
- Primary workflows and important alternate/error states are represented.
- Information hierarchy, navigation, and labels are understandable.
- Components and tokens are consistent and documented.
- Responsive behavior is specified for relevant viewports.
- Accessibility considerations are addressed and limitations disclosed.
- Content and interaction states are not omitted.
- Prototype/usability findings are recorded honestly.
- Assets and specifications are accessible to implementers.
- Acceptance criteria permit design fidelity and behavior to be reviewed.
- Design decisions and unresolved trade-offs are visible.

## 8. Safety and integrity

- Do not copy proprietary design files, assets, text, or brand identity. Analyze general patterns and create original work.
- Use only authorized user research data and minimize personal data.
- Do not transmit confidential designs or user data to external AI design tools without authorization.
- Treat generated mockups and AI-suggested components as drafts requiring review.
- Do not claim accessibility conformance, user validation, or design acceptance without evidence.
