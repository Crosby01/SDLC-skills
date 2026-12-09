# Interaction Design and Information Architecture

## Start from tasks and user intent

For each important task, document:
- User role and context.
- Goal and trigger.
- Required information and decisions.
- Main path.
- Alternate and failure paths.
- Result and feedback.
- Recovery or undo option.
- Access/permission constraints.

## Information architecture

Use a screen inventory, sitemap, content hierarchy, navigation model, or taxonomy as appropriate.

Check:
- Labels use understandable user language.
- Related concepts are grouped predictably.
- Important actions are discoverable.
- Navigation depth and backtracking are reasonable.
- Role-based differences are understandable.
- Search and filtering behavior are specified where needed.
- Content ownership and update expectations are clear.

## Interaction states

For every meaningful component or workflow, consider:
- Default/initial.
- Hover and focus where applicable.
- Pressed/active.
- Selected and unselected.
- Disabled and why.
- Loading or pending.
- Empty.
- Validation error.
- System/network error.
- Success/confirmation.
- Permission denied.
- Destructive action and cancellation.
- Partial completion or retry.

Do not create visual states that imply actions are available when the user lacks permission.

## Forms and data entry

Specify:
- Required vs optional fields.
- Input formats and examples.
- Inline vs submit-time validation.
- Error placement and recovery.
- Preservation of entered data on failure.
- Sensitive-field handling.
- Confirmation and duplicate-submission behavior.
- Keyboard and screen-reader behavior.

## Motion and feedback

Motion should communicate state or spatial relationships, not delay essential tasks. Respect reduced-motion preferences. Provide immediate feedback for actions and clear progress for longer operations.
