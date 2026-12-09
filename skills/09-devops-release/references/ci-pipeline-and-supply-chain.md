# CI Pipeline and Software Supply Chain

## CI workflow principles

A useful pipeline should be:
- Repeatable and understandable.
- Triggered at the right events.
- Fast enough for useful feedback.
- Strict on required checks.
- Least-privilege.
- Traceable to source commit and artifact.
- Safe when processing untrusted pull requests.

## Typical stages

Adapt to the repository:
1. Checkout and validate source.
2. Restore dependencies from trusted registries.
3. Format/lint/static checks.
4. Unit and integration tests.
5. Contract and end-to-end checks where appropriate.
6. Dependency and secret checks.
7. Build/package.
8. Produce reports and immutable/versioned artifacts.
9. Publish artifacts only from approved trusted contexts.
10. Deploy only through separately authorized release controls.

Do not grant untrusted pull-request workflows access to production secrets. Review the security model of reusable workflows and third-party actions.

## Supply-chain controls

Consider:
- Pinned action/plugin/tool versions.
- Dependency lockfiles and integrity checks.
- Trusted registries and repository policy.
- Dependency review and vulnerability monitoring.
- Artifact digests and immutable version references.
- Container base image provenance and update policy.
- Build provenance/attestation where justified.
- Signed releases where the ecosystem and threat model require it.
- Restricted write permissions and protected environments.

## CI evidence

Record:
- Workflow name and run ID/link.
- Source commit SHA.
- Toolchain versions.
- Jobs/checks and statuses.
- Artifact name, digest, and location.
- Security/dependency report references.
- Failures, skipped jobs, and limitations.

A successful workflow is only evidence for the checks and artifact it actually produced.
