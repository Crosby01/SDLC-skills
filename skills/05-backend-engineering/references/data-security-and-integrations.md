# Backend Data Security and Integration Practices

## Persistence and data integrity

- Model ownership and constraints explicitly.
- Use migrations to evolve deployed schemas.
- Keep migrations reviewable and test them against representative prior states.
- Use constraints and transactions to protect invariants.
- Use indexes based on known access patterns and query evidence.
- Use pagination and query limits to bound work.
- Avoid unnecessary data duplication and uncontrolled cascading deletes.
- Define backup, restore, retention, export, and deletion behavior.

## Authentication and authorization

For protected resources, test:
- Unauthenticated caller.
- Authenticated caller with required permission.
- Authenticated caller without required permission.
- User accessing another user's resource.
- Tenant A accessing Tenant B data.
- Disabled, expired, or invalid identity/token.
- Privileged/admin paths.

Default deny where appropriate. Do not infer object authorization from a valid JWT alone. Verify claims, issuer/audience, signature, expiry, and key lifecycle according to the selected identity design.

## External service calls

For outbound integrations:
- Use TLS and verify endpoints.
- Store secrets in approved secret management.
- Configure timeouts and bounded retries.
- Respect provider quotas and backoff guidance.
- Validate response data.
- Avoid logging credentials or sensitive payloads.
- Plan fallback and reconciliation for partial failure.
- Record provider outages and correlation IDs.

For inbound webhooks:
- Verify authenticity/signature where supported.
- Validate timestamps/replay windows where applicable.
- Make processing idempotent.
- Acknowledge only according to the provider's delivery contract.
- Store minimal audit evidence.

## File uploads and untrusted content

Where uploads are supported, validate size, type, extension and content as appropriate; use safe storage, randomized object keys, access controls, malware/content scanning if risk requires, and avoid executing user-provided content. Prevent path traversal and resource exhaustion. Do not trust a client-supplied MIME type alone.

## Secret and log hygiene

Never commit secrets. Never return them in API responses. Redact tokens, passwords, keys, personal identifiers, and sensitive payloads from logs. Ensure exception paths follow the same rules.
