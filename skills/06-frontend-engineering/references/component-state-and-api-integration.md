# Frontend Component, State, and API Integration

## Component boundaries

A component should have a clear responsibility, predictable inputs/outputs, and a manageable state model. Extract reusable components when a real repeated pattern or isolated behavior exists; do not abstract every markup fragment.

Separate presentation from domain-specific orchestration where it improves testing and maintainability.

## State categories

Distinguish:
- **Server state:** persisted data owned by the backend.
- **URL state:** shareable navigation/filter/search state.
- **Local UI state:** temporary visibility, selection, or interaction state.
- **Form state:** input values, validation, dirty/submitting status.
- **Session/identity state:** client view of the current authenticated session.

Avoid duplicating the same source of truth across several stores. Document cache freshness and invalidation rules where server state is cached.

## Async behavior

For each asynchronous operation, consider:
- Initial/loading state.
- Empty result.
- Success.
- Validation error.
- Authentication expiry.
- Forbidden access.
- Not found.
- Server failure.
- Network/offline failure.
- Retry and cancellation.
- Duplicate submission.
- Out-of-order response/race.

Optimistic updates should have rollback or reconciliation behavior. Retry only operations whose semantics make it safe.

## API integration

- Use documented, versioned contracts.
- Validate runtime data when trust or compatibility requires it.
- Centralize authentication and error handling appropriately.
- Keep server-only values out of public client configuration.
- Handle pagination and rate limits.
- Avoid leaking internal error payloads to end users.
- Coordinate contract changes with backend owners.
