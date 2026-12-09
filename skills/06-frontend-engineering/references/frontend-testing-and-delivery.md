# Frontend Testing and Delivery

## Test strategy

Use tests that protect important user behavior:
- Unit tests for pure logic and helpers.
- Component tests for interaction and accessibility semantics.
- Integration tests for route, state, and API wiring.
- End-to-end tests for critical end-user journeys.
- Visual regression for stable high-value layouts where beneficial.
- Cross-browser/device checks based on the supported matrix.
- Performance checks for important routes and interactions.

Not every component needs a snapshot test. Test meaningful behavior and failure modes.

## Important scenarios

- Initial, loading, empty, and populated states.
- Required and invalid form input.
- Duplicate or rapid submission.
- Network interruption and retry.
- Expired session.
- Unauthorized/forbidden response.
- Missing/deleted resource.
- Long text, large datasets, and narrow viewport.
- Keyboard-only navigation.
- Dynamic status updates and dialog focus.

## Visual verification

Use agreed viewport sizes and representative content. Compare layout, spacing, typography, tokens, component states, and responsive transformations against the approved design. Record deviations and whether they are accepted.

## Delivery handoff

The pull request should include:
- Scope and requirement/design references.
- Routes/components changed.
- API contracts and environment variables affected.
- Tests and actual outputs.
- Screenshots or visual evidence where helpful.
- Accessibility/security/performance checks and limitations.
- Known issues and migration/configuration notes.
