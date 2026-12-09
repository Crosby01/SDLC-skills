# Maintenance Lifecycle and Dependency Health

## Ownership and service lifecycle

Record:
- Product/service and technical owner.
- Maintainer/support contact and escalation route.
- Environments and operating dependencies.
- Expected support level and lifecycle horizon.
- Maintenance/release cadence where applicable.
- Backup, restore, retention, and continuity responsibilities.
- Vendor and contractual support obligations.

A service with no accountable maintainer is a risk even when no active defects are known.

## Dependency and platform inventory

Include, as relevant:
- Direct and transitive application dependencies.
- Language runtimes, frameworks, build tools, and plugins.
- Database engines, caches, brokers, and storage services.
- Container base images, operating systems, and orchestration platforms.
- Cloud services, external APIs, identity providers, and vendor packages.
- Certificates, domains, and expiring operational credentials.

Track current version, target/supported version, source of support information, last checked date, known advisories, compatibility constraints, owner, and planned action.

## Support and end-of-life verification

Prefer official vendor/project lifecycle pages, release notes, security advisories, and documented support policies. Record:
- Exact product/version and support type.
- End-of-maintenance/security-fix date where published.
- Source URL and access/check date.
- Whether extended/commercial support exists.
- Upgrade or replacement options.
- Project-specific constraints and owner decision.

Do not equate "latest release" with "best upgrade target." Confirm compatibility and maintenance maturity.

## Maintenance cadence

Define a cadence proportionate to risk:
- Security advisories and critical patches: monitor according to exposure and policy.
- Dependency/platform lifecycle: review periodically and before major releases.
- Technical debt/maintainability: review alongside planning and retrospectives.
- Backup/restore and recovery: exercise according to recovery risk and obligations.
- Certificate, domain, and credential expiry: monitor before expiration.
- Vendor service and API changes: monitor notices and deprecation policy.

The calendar is a project decision. Do not apply a universal monthly/quarterly schedule without considering risk and product constraints.
