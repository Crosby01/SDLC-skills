# Central Engineering Baseline Registry

## Current status

- Repository: `Crosby01/SDLC-skills`
- Release status: **PRE-RELEASE — NOT APPROVED**
- Proposed version: `0.1.0`
- Approved release tag: None
- Approved release commit: None
- Owner approval: Pending

The historical `0.1.0` changelog heading and document version labels describe an early draft milestone. They do not establish that a formal release was published or approved.

## Release identity requirements

A baseline release is identified by both:
1. An immutable semantic version, published as a Git tag (for example, `v0.1.0`).
2. The full 40-character commit SHA to which that tag resolves.

A product project must pin both values in `engineering_baseline.version` and `engineering_baseline.commit`. Never use a branch name, moving tag, abbreviated SHA, or the word `latest` as a baseline pin.

## Approval and publication

Do not create a release tag or mark a baseline approved until:
- Required repository integrity and schema/example checks pass on the exact release commit.
- Required behavioral and independent review findings are resolved or explicitly accepted by the owner.
- The integration audit records the exact candidate commit and evidence.
- The owner explicitly approves the release.

After approval, create the version tag at the reviewed commit, record the tag and full SHA here, and move the release from proposed to approved. A later commit does not silently change an already released baseline.

## Compatibility and upgrades

- Existing product projects remain pinned to their recorded version and full SHA.
- Central repository changes do not automatically upgrade product baselines.
- Upgrades require impact assessment, owner approval, migration notes where needed, and a new pinned commit.
- Use semantic versioning; schema, gate, role-boundary, or required workflow changes require compatibility assessment before assigning the next version.
