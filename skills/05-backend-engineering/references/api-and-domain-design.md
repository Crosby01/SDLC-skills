# Backend API and Domain Design

## Domain behavior before transport details

Identify domain concepts, invariants, state transitions, and operations before shaping endpoints. Keep business rules in an appropriate application/domain layer rather than scattering them across controllers and persistence callbacks.

Use names and boundaries that reflect the problem domain. Avoid unnecessary layering where a small, clear module is sufficient.

## API contract

For each operation, specify:
- Resource/action and intended consumer.
- Authentication requirement.
- Authorization policy, including resource ownership.
- Request fields, types, limits, and validation.
- Response representation.
- Success and error status behavior.
- Pagination, filtering, sorting, and rate/volume limits.
- Idempotency, concurrency, and side effects.
- Versioning and compatibility expectations.

Use a consistent error format with a stable machine-readable code and safe human-readable message. Do not expose stack traces, SQL, internal secrets, or sensitive implementation detail.

## Validation and domain invariants

Validate untrusted input at boundaries, then enforce domain invariants in the service/domain logic. Client-side validation is for usability; server-side validation is mandatory for correctness and security.

Distinguish:
- Syntactic validation: format, type, range, length.
- Semantic validation: whether the request makes sense in the domain.
- Authorization: whether this caller may perform this operation on this resource.

## Transactions and concurrency

Define the consistency boundary. Use database constraints as a final integrity guard where applicable. Consider duplicate submissions, concurrent updates, lost updates, idempotency keys, and retry behavior.

Do not keep long-running external network calls inside database transactions unless there is a clear, justified pattern.

## API compatibility

For public or consumed APIs:
- Avoid breaking changes without a version/deprecation plan.
- Document optional/default fields and error cases.
- Test consumer/provider compatibility where relevant.
- Keep schema and implementation aligned.
