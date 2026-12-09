# Application Security Verification

## Verification layers

Use checks that match the application's stack and risk:
- SAST for selected source-code patterns and data flows.
- SCA for vulnerable or risky dependencies and license policy.
- Secret scanning for committed credentials and exposed tokens.
- DAST for externally observable behavior on authorized targets.
- Infrastructure/container/configuration checks.
- Manual tests for business-specific authorization and abuse cases.
- Penetration testing when risk, contract, or regulation requires qualified independent assessment.

## High-value application checks

Consider, where relevant:
- Authentication bypass and weak account recovery.
- Missing function/object authorization.
- Cross-user and cross-tenant access.
- Injection and unsafe query construction.
- XSS and unsafe rich content rendering.
- CSRF in relevant cookie/session architectures.
- SSRF and unsafe URL/file fetching.
- Path traversal and unsafe file upload/processing.
- Insecure deserialization and unsafe execution.
- Rate-limit and resource-exhaustion weaknesses.
- Sensitive data exposure through logs, errors, URLs, caches, or analytics.
- CORS, redirects, headers, TLS, cookies, and token configuration.
- Dependency, build artifact, and CI/CD supply-chain exposure.

Do not assume every category is relevant or claim coverage if it was not tested.

## Evidence record

Capture:
- Tool, version, configuration, and scan date.
- Target repository/commit/build and environment.
- Scope and exclusions.
- Finding identifiers and severity.
- Raw report location with sensitive values redacted.
- Triage decisions and remediation status.
- Retest evidence.

A clean automated report is limited to the scan's coverage and configuration. It is not a general security guarantee.
