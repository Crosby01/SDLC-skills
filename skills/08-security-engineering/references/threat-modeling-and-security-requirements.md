# Threat Modeling and Security Requirements

## Scope the model

Identify:
- Systems, services, data stores, clients, and external dependencies.
- Assets: accounts, personal data, payment records, intellectual property, availability, and signing keys as applicable.
- Actors: users, administrators, service identities, vendors, and plausible attackers.
- Entry points: APIs, UI, uploads, webhooks, authentication flows, CI/CD, admin tools, and network interfaces.
- Trust boundaries and data flows.

## Threat prompts

Use a structured method such as STRIDE or abuse cases to ask:
- Spoofing: can an attacker impersonate an identity or service?
- Tampering: can data, requests, artifacts, or state be modified without authorization?
- Repudiation: can important actions occur without sufficient audit evidence?
- Information disclosure: can sensitive data be read or inferred?
- Denial of service: can resource or dependency limits be exhausted?
- Elevation of privilege: can a user/service gain unintended permissions?

These are prompts, not proof that every category applies.

## Threat record

For each material threat:
- ID and title.
- Asset and trust boundary.
- Threat actor and capability.
- Preconditions and attack path.
- Impact and likelihood/exposure rationale.
- Existing controls.
- Mitigation and owner.
- Verification method/evidence.
- Residual risk and approval requirement.

## Security requirement writing

Make requirements testable. Examples of requirement patterns:
- A caller may access a resource only when an explicit ownership/permission rule evaluates true.
- Sensitive values must not appear in application logs or client-visible responses.
- A webhook must be authenticated and duplicate delivery must not cause repeated side effects.
- Privileged secrets must remain server-side and be scoped to minimum required permissions.

The actual rule, role, data type, and threshold must come from approved project context. Examples are not universal default requirements.
