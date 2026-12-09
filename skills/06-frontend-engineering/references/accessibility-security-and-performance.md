# Frontend Accessibility, Security, and Performance

## Accessibility implementation

- Prefer native semantic HTML and platform controls.
- Ensure keyboard reachability and logical focus.
- Provide visible focus indicators.
- Use labels and instructions for controls.
- Manage focus for dialogs, menus, and route transitions.
- Announce asynchronous status and errors appropriately.
- Ensure contrast and do not use color alone.
- Support zoom, text resizing, and reduced motion.
- Keep interaction order predictable.
- Validate with automated tools and manual review where required.

## Browser security

- Render untrusted text as text; avoid unsafe HTML injection.
- Sanitize only with a well-maintained, context-appropriate approach if rich HTML is truly required.
- Treat URL parameters, API responses, and stored values as untrusted.
- Avoid putting secrets or sensitive tokens in URLs.
- Select token/session storage according to approved architecture and threat model.
- Consider CSRF for cookie-based sessions.
- Coordinate security headers/CSP with deployment configuration.
- Do not rely on hiding controls to enforce authorization.

## Performance

Measure before optimizing. Examine:
- JavaScript/CSS bundle size.
- Initial render and route loading.
- Image/media size and lazy loading.
- Excessive re-rendering and expensive client computation.
- Long lists and virtualization need.
- Layout shifts and font loading.
- Network waterfalls and API call duplication.
- Cache behavior.

Define user-visible targets with Product/Architecture where needed. Avoid fragile micro-optimizations without evidence.
