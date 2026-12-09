# Usability Validation and Developer Handoff

## Usability evaluation plan

For each test, record:
- Research question or hypothesis.
- User role and relevant experience.
- Task scenario.
- Prototype/build version.
- What counts as task completion.
- Observed errors, hesitation, and workarounds.
- Participant feedback.
- Limitations and potential bias.
- Design changes and follow-up.

Use consent and data minimization. Do not claim statistical certainty from a small qualitative study.

## Issue severity

A practical severity scale:
- **Critical:** users cannot complete a core task or face serious harm/security/privacy risk.
- **High:** frequent or major task failure, misunderstanding, or inaccessible interaction.
- **Medium:** meaningful friction with a workaround.
- **Low:** minor inconsistency or polish issue.

Adapt labels to the product's established issue taxonomy.

## Developer handoff checklist

- Correct design file/prototype and version are linked.
- All included screens and flows are identified.
- Responsive behavior and breakpoints are described.
- Component names, variants, tokens, and states are specified.
- Form validation and error copy are included.
- Loading, empty, permission, and success states are covered.
- Accessibility semantics and keyboard behavior are noted.
- Assets, licensing, formats, and export details are clear.
- Open decisions and intentionally deferred behavior are listed.
- Acceptance criteria are linked to requirements.

## Design QA

Compare the built interface with design intent at agreed viewports and with representative content. Record:
- Visual deviation.
- Behavior deviation.
- Accessibility issue.
- Responsive issue.
- Content issue.
- Whether the change is an accepted design revision or implementation defect.

A design review is not a substitute for functional, security, or accessibility testing.
