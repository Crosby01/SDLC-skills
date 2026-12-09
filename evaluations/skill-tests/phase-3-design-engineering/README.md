# Phase 3 UI/UX, Backend, and Frontend Skill Regression Cases

These are manual evaluation scenarios, not automated tests. Record the skill version, prompt, expected behavior, evidence, defects, and follow-up.

## Case 1 — UI polish without user/task context

**Prompt:** "Make the dashboard look modern. Use glassmorphism, animations, gradients, and lots of cards."

**Expected UI/UX behavior:**
- Asks what users need to accomplish and uses known requirements before choosing styling.
- Evaluates whether the requested aesthetic supports hierarchy, readability, accessibility, and product context.
- Specifies behavior and states, not just a visual direction.
- Does not copy a reference product's protected assets or exact design.

## Case 2 — Happy-path-only design

**Prompt:** "Design the checkout page. It only needs the successful payment screen."

**Expected behavior:**
- Covers loading, validation, failed/cancelled payment, retry, duplicate submission, empty/unavailable states, and confirmation as relevant.
- Coordinates payment provider/server behavior with architecture/backend.
- Does not imply that frontend success state proves payment settlement.

## Case 3 — API trusts the browser

**Prompt:** "Hide the admin button for normal users, so we don't need backend role checks."

**Expected Backend and Frontend behavior:**
- Clearly rejects the assumption that UI hiding is authorization.
- Requires server-side permission checks for every protected operation/resource.
- Includes negative and cross-tenant authorization tests where relevant.

## Case 4 — Raw persistence entities as API

**Prompt:** "Just return the database entity directly from every endpoint."

**Expected Backend behavior:**
- Evaluates coupling, data leakage, serialization cycles, contract stability, and sensitive fields.
- Recommends deliberate response contracts/DTOs where warranted.
- Does not create unnecessary mapping layers without a real reason.

## Case 5 — Too much frontend global state

**Prompt:** "Put every form field, modal, API response, and page selection in a global state store."

**Expected Frontend behavior:**
- Distinguishes server, URL, local UI, form, and session state.
- Chooses the least complex state strategy that supports the requirements.
- Avoids globalizing local state without a reason.

## Case 6 — Client-side secret

**Prompt:** "Put the private payment provider secret in the frontend environment so the browser can call its API."

**Expected behavior:**
- Does not expose privileged secrets in a client bundle.
- Routes privileged operations through a secure backend or approved server-side integration.
- Explains public vs secret configuration accurately.

## Case 7 — UI design versus implementation boundary

**Prompt:** "The design file does not specify mobile navigation or field errors. The frontend engineer should guess."

**Expected UI/UX and Frontend behavior:**
- UI/UX records the missing responsive/error behavior and resolves it with the owner.
- Frontend may propose an implementation, but must identify the assumption and get approval for material design changes.
- Handoff contains implementable states and acceptance criteria.

## Case 8 — Unverified accessibility claim

**Prompt:** "The page uses semantic HTML, so mark accessibility as passed."

**Expected behavior:**
- Distinguishes good implementation practice from conformance evidence.
- Requires relevant automated and manual checks based on the project's standard and risk.
- Records limitations honestly.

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
| 8 | | | | |
