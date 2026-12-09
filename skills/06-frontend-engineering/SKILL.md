# Skill: Frontend Engineering

- **Skill ID:** `frontend-engineering`
- **Version:** `0.1.0`
- **Owner:** SDLC Master Orchestrator
- **Primary phase:** Client-side implementation
- **Status:** Initial specification

## 1. Purpose

Implement the user-facing application as a responsive, accessible, secure, performant, and maintainable client experience. Translate approved UI/UX artifacts and product requirements into working interfaces, integrate with backend contracts, and verify behavior across relevant states and devices.

Frontend engineering is not simply reproducing static mockups. It includes browser behavior, state, data flow, error handling, accessibility, security, performance, and maintainability.

## 2. When to use this skill

Use it when building or changing:
- Web app or website interfaces.
- Mobile/hybrid client interfaces where the project uses a frontend stack.
- Navigation, pages, forms, dashboards, and interactive components.
- API client integration and client-side state.
- Responsive layouts and accessibility behavior.
- Frontend performance, testing, or maintainability.

For backend-only APIs, mark this skill not applicable unless an admin UI, API explorer, or other client is in scope.

## 3. Responsibilities and boundaries

### This skill owns
- Client-side application structure and components.
- Routing/navigation implementation.
- Client-side state and data fetching.
- API integration and error/loading/empty states.
- Form behavior and client-side validation for usability.
- Responsive behavior and accessibility implementation.
- Browser security, performance, and frontend tests.
- Visual/interaction fidelity to approved designs.

### This skill does not own
- Final product requirements or prioritization (Business Analysis/Product Management).
- Visual design direction and interaction specifications (UI/UX Design).
- System-wide architecture decisions (System Architecture).
- Server-side business rules, data integrity, and authorization enforcement (Backend Engineering).

Frontend validation improves usability but must never be treated as a replacement for server-side validation or authorization.

## 4. Required inputs

Use existing artifacts:
- Approved requirements and acceptance criteria.
- UI/UX designs, flows, tokens, component and responsive specifications.
- System architecture and relevant ADRs.
- API contracts, schemas, authentication/session model, and error model.
- Supported browsers/devices/viewports and localization needs.
- Existing frontend framework, repository conventions, design system, and test tooling.
- Accessibility, performance, security, and deployment constraints.

If designs or API contracts are incomplete, identify the missing behavior and resolve it with the relevant specialist. Do not invent core product behavior or silently diverge from the design.

## 5. Procedure

### Step 1 — Inspect the project and define scope

Review the current app structure, dependencies, build process, routing, design system, API client, and test conventions. Identify files and behaviors affected. Preserve existing conventions unless there is an approved reason to change them.

### Step 2 — Establish page, route, and component structure

Implement pages and components around coherent responsibilities and reusable patterns. Avoid both giant page components and abstractions that add no value.

Define:
- Route boundaries and access behavior.
- Layout and shared shells.
- Component responsibilities and data contracts.
- Composition and reuse strategy.
- Error boundaries and not-found behavior where relevant.

Keep component state local unless it must be shared. Avoid global state by default.

### Step 3 — Implement design tokens and visual system

Use approved design tokens and component specifications. Keep colors, spacing, typography, dimensions, and interaction states consistent. Do not substitute arbitrary values for design tokens without recording a design decision.

Use the project's approved UI library and styling approach. Avoid adding multiple overlapping component systems without a clear reason.

### Step 4 — Implement data and state flows

Define:
- Server state versus local UI state.
- Loading, empty, success, error, and stale states.
- Cache invalidation and refresh behavior.
- Optimistic updates and rollback where appropriate.
- Pagination and large-data handling.
- Form state, validation, and submission behavior.
- Cancellation and race-condition handling.

Treat API responses as untrusted input. Do not assume client state is authoritative for permissions or business rules.

### Step 5 — Integrate APIs safely

Use documented API contracts and typed request/response models where supported. Centralize common networking behavior as appropriate:
- Base URL and environment configuration.
- Authentication/session handling.
- Error mapping and safe messages.
- Timeouts/cancellation if supported.
- Retry behavior only for operations where it is safe.
- Request correlation and diagnostics.

Never place server secrets or privileged API keys in browser bundles. Avoid logging access tokens or sensitive payloads. Handle session expiry and authorization failures clearly.

### Step 6 — Implement accessibility and responsive behavior

Implement semantic elements, labels, keyboard interactions, focus management, status announcements, contrast, and reduced-motion behavior as specified. Do not rely on color alone.

Test real layouts at the project's target viewport ranges with representative content. Ensure navigation, tables, dialogs, forms, and touch interactions remain usable on small screens and at zoomed text sizes.

### Step 7 — Handle security and browser risks

Consider:
- Cross-site scripting and safe rendering of untrusted content.
- CSRF where cookie-based authentication and architecture make it relevant.
- Secure session/token storage according to approved architecture.
- Content Security Policy and security headers with deployment owners.
- Open redirects and unsafe URL handling.
- Sensitive data in local storage, logs, URLs, or browser history.
- Dependency and supply-chain risk.
- Authorization UI as a convenience, not a security boundary.

Do not invent a client-side workaround for missing backend security. Raise the gap and require server-side enforcement.

### Step 8 — Test the interface

Use an appropriate mix:
- Unit/component tests for logic and interaction.
- Integration tests for pages and API wiring.
- End-to-end tests for critical journeys.
- Accessibility checks plus manual keyboard/assistive-technology review where required.
- Visual regression or screenshot comparison where useful.
- Performance checks for bundle size, rendering, and user-visible responsiveness.

Test loading, empty, success, validation failure, server failure, unauthorized, forbidden, and network interruption states as relevant.

### Step 9 — Optimize and harden

Based on actual bottlenecks and product needs, consider:
- Code splitting and lazy loading.
- Asset sizing and caching.
- Image formats and responsive images.
- Avoiding unnecessary rendering and expensive computations.
- Bundle analysis.
- Content layout stability.
- Safe client-side caching and invalidation.

Do not optimize from guesses or introduce complexity without measurable value.

### Step 10 — Review and hand off

Provide:
- Routes/components and behavior implemented.
- Design deviations and approvals.
- API integration and environment configuration notes.
- Test commands and actual results.
- Accessibility/security/performance evidence and limitations.
- Screenshots or recordings at agreed viewports when applicable.
- Known issues and follow-up work.

Submit reviewable changes and do not merge/deploy without the required approval.

## 6. Required outputs

As applicable:
- Frontend source and component structure.
- Route and access behavior.
- API integration/client models.
- Responsive/accessibility implementation.
- Unit/component/integration/e2e test evidence.
- Visual review screenshots.
- Build and performance evidence.
- Environment/configuration notes.
- PR summary and known limitations.

Use templates under `templates/frontend-engineering/`.

## 7. Quality checks

Before handoff:
- User-facing behavior maps to approved requirements and designs.
- Components and state are organized coherently.
- Loading, empty, error, success, and permission states are covered.
- API integration matches current contracts.
- Frontend does not rely on client-side authorization as security.
- Secrets and sensitive data are not exposed to the browser.
- Responsive behavior and accessibility have been reviewed.
- Critical journeys and meaningful failures have test coverage.
- Browser/performance checks are appropriate for the project tier.
- Visual deviations are recorded and approved where needed.
- Build and tests have actual evidence.

## 8. Safety and integrity

- Do not put backend credentials, private keys, or privileged secrets in client code.
- Do not bypass backend authorization or weaken validation to make a UI flow appear functional.
- Do not inject untrusted HTML or execute user-provided content unsafely.
- Use authorized data and avoid exposing sensitive information in analytics, logs, or client storage.
- Do not claim cross-browser, accessibility, or performance support without corresponding checks.
- Treat API responses and user content as untrusted.
