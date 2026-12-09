# Design Systems, Accessibility, and Responsive Design

## Design system foundations

Define semantic tokens for:
- Color roles (background, surface, text, border, action, status).
- Typography roles and scales.
- Spacing and layout.
- Breakpoints and content widths.
- Radius, elevation, borders, and focus indicators.
- Motion duration/easing where used.

Define components with:
- Purpose and when to use/not use.
- Anatomy and variants.
- Interactive and non-interactive states.
- Responsive behavior.
- Content constraints.
- Accessibility semantics.
- Examples and anti-patterns.

Prefer semantic tokens (for example, `text-primary`) over embedding raw color values throughout screens.

## Accessibility

Use the project-adopted accessibility standard and keep the version explicit in project records. Evaluate:
- Keyboard access and logical focus order.
- Visible focus.
- Semantic headings, landmarks, controls, and names.
- Screen-reader announcements for dynamic changes.
- Contrast and non-color cues.
- Zoom and text resizing.
- Reduced motion.
- Captions/transcripts or alternatives for relevant media.
- Error identification and recovery.
- Touch/pointer alternatives and target usability.

Automated scans are useful but cannot prove full accessibility. Combine automated checks with manual keyboard and assistive-technology review where required.

## Responsive behavior

Specify behavior, not only static breakpoint screenshots:
- Which elements reflow, stack, collapse, scroll, or disappear.
- Navigation transformation.
- Table/data-heavy content strategy.
- Image and media sizing.
- Touch interactions and action placement.
- Sticky/fixed elements and viewport limitations.
- Minimum supported viewport and orientation if relevant.

Test representative viewport widths and real content lengths. Do not assume a desktop layout will become usable simply by shrinking it.

## Component-library selection

Coordinate with Project Intelligence and Frontend Engineering before adopting a library. Evaluate:
- Required components and customizability.
- Accessibility behavior and documented limitations.
- Framework/runtime compatibility.
- Theming and tokens.
- Bundle/performance impact.
- Maintenance, license, and dependency health.
- Whether the design can be implemented cleanly without lock-in.
