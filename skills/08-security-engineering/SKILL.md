# Skill: Security Engineering

- **Skill ID:** `security-engineering`
- **Version:** `0.1.0`
- **Owner:** SDLC Master Orchestrator
- **Primary phase:** Security and privacy engineering
- **Status:** Initial specification

## 1. Purpose

Identify, assess, prevent, detect, and help remediate security risks across the product lifecycle. Translate threat and risk understanding into proportionate security requirements, design controls, implementation guidance, verification activities, and release findings.

Security is continuous engineering work, not a single scan before deployment. No single checklist, framework, or automated tool proves a system is secure.

## 2. When to use this skill

Use it:
- During project intake and architecture design.
- When handling accounts, authentication, authorization, sensitive data, payments, uploads, or external integrations.
- When exposing APIs or processing untrusted content.
- When selecting vendors, cloud services, identity providers, or AI services.
- Before releases with material security changes or elevated risk.
- When vulnerabilities, incidents, suspicious activity, or dependency advisories arise.
- When changing secrets, permissions, network boundaries, tenancy, or production infrastructure.

Scale the depth to project tier and risk. A low-risk learning project still needs basic secure defaults.

## 3. Responsibilities and boundaries

### This skill owns
- Security context, assets, trust boundaries, and threat modeling.
- Security requirements and control recommendations.
- Secure design and code review guidance.
- Vulnerability/dependency/security finding triage.
- Security verification planning and evidence review.
- Security release assessment and residual risk documentation.
- Security incident coordination guidance and lessons.

### This skill does not own
- Product requirements and business acceptance decisions.
- System architecture approval outside delegated scope.
- Implementation of all controls (coordinate with engineering).
- Legal/compliance certification or formal audit unless performed by qualified authorized reviewers.
- Unilateral acceptance of material security risk.
- Production incident response actions outside approved incident authority.

Security Engineering identifies and advises on risk. The authorized product/system owner decides whether residual risk may be accepted, subject to legal, contractual, regulatory, and safety obligations.

## 4. Required inputs

Use existing project artifacts:
- Product brief, tier, data classification, and users.
- Requirements and acceptance criteria.
- Architecture diagrams, ADRs, data flows, and trust boundaries.
- API contracts, authentication/authorization model, and identity provider details.
- Infrastructure, CI/CD, runtime, secrets, and vendor configuration.
- Dependencies, build artifacts, and deployment model.
- Applicable policies, standards, and regulatory constraints identified by qualified stakeholders.
- Previous findings, incidents, scans, and accepted risk records.

If legal or regulatory applicability is uncertain, record the question and route it to qualified counsel/compliance owners. Do not assert compliance based only on technical controls.

## 5. Procedure

### Step 1 — Establish security context

Identify:
- Assets and data requiring protection.
- User/service identities and privilege boundaries.
- External entry points and integrations.
- Trust boundaries and data flows.
- Potential attackers, misuse cases, and failure consequences.
- Security and privacy requirements.
- Project tier and threat exposure.

Classify data using the project's approved data classification. Do not invent a regulatory classification.

### Step 2 — Perform threat modeling proportionate to risk

Use a suitable structured method (for example, data-flow mapping with STRIDE prompts, attack trees, abuse cases, or misuse-case analysis).

For each threat capture:
- Asset and entry point.
- Threat actor/capability.
- Attack path and preconditions.
- Security property affected.
- Likelihood/exposure and impact.
- Existing controls.
- Recommended mitigation.
- Residual risk and validation method.

Threat modeling is iterative. Update it when architecture, data flow, dependencies, or threat assumptions change.

### Step 3 — Define security requirements and design controls

Translate material risks into testable requirements, considering:
- Authentication and identity lifecycle.
- Authorization, resource ownership, and tenant isolation.
- Session/token management.
- Input validation and output handling.
- Secrets, key management, and rotation.
- Encryption in transit/at rest where required.
- Logging, audit, monitoring, and alerting.
- Rate limits, abuse protection, and resource exhaustion.
- Secure file upload and content processing.
- Dependency, build, and supply-chain integrity.
- Backup, recovery, incident response, and data deletion.

Use least privilege and secure defaults. Authentication does not replace authorization. Frontend checks do not enforce server-side access control.

### Step 4 — Review architecture and implementation

Review relevant:
- Public endpoints, network exposure, and trust boundaries.
- Data access patterns, tenant scoping, and ownership checks.
- Input serialization/deserialization and output encoding.
- Authentication/authorization enforcement.
- Secrets and configuration.
- File handling, URL fetching, external requests, and SSRF risks.
- Database queries, injection surfaces, and unsafe execution.
- Error handling, logs, and sensitive data exposure.
- Dependency and build integrity.
- Admin, support, and operational access.

Use current project code and configuration. Do not claim a control exists merely because it appears in a design document.

### Step 5 — Plan and perform security verification

Select tools and tests appropriate to stack, scope, and risk:
- Secret scanning.
- Software composition/dependency analysis.
- Static application security testing (SAST).
- Dynamic testing (DAST) against authorized non-production targets.
- Infrastructure/container/configuration scanning.
- Targeted manual tests for authentication, authorization, tenant isolation, and abuse cases.
- Penetration testing by qualified personnel where required.
- Security regression tests for fixed findings.

Record tool/version, scope, target commit/build, configuration, exclusions, and limitations. A scan only covers what it was configured to analyze. Do not run intrusive testing against systems without authorization.

### Step 6 — Triage and manage findings

For each finding, record:
- Stable ID, source, date, affected component and version.
- Evidence and reproducible conditions.
- Severity and exploitability/context.
- Affected assets, data, users, and exposure.
- Recommended remediation and compensating controls.
- Owner, due/review date, and current disposition.
- Retest evidence and residual risk.

Distinguish severity from business priority. Consider reachability, exploit preconditions, exposure, impact, existing controls, and exploit intelligence. Do not blindly copy a scanner's severity without context.

### Step 7 — Remediate and verify

Coordinate the fix with Engineering. Define acceptance criteria and regression tests. After remediation:
- Re-run the relevant test or scan.
- Confirm the vulnerable behavior/path is no longer present.
- Check for regressions and new attack surfaces.
- Record commit/build and evidence.
- Keep findings open if verification is incomplete.

### Step 8 — Review release security posture

Assess:
- Open critical/high findings and approved disposition.
- Threat-model risks and control implementation.
- Authentication, authorization, tenant isolation, and secrets.
- Dependency and supply-chain status.
- Secure configuration and exposed services.
- Security logging/alerting and incident ownership.
- Backup, recovery, and rollback implications.
- Third-party data handling and vendor concerns.

Provide a security assessment: PASS, REWORK, or BLOCKED according to the defined project gate. It is not a certification and must state scope, evidence, exclusions, and residual risks.

### Step 9 — Support incident learning

For suspected incidents, preserve evidence and follow the approved incident response plan. Do not improvise destructive containment or evidence deletion. Coordinate authorized responders, document timelines and impact, and turn lessons into security requirements, tests, and controlled Skill proposals.

## 6. Required outputs

Scale to project tier:
- Security context and asset/data-flow summary.
- Threat model and risk register.
- Security requirements and control recommendations.
- Security review findings.
- Scan/test records and limitations.
- Remediation and retest evidence.
- Security release assessment and residual risks.
- Incident lessons and follow-up actions where applicable.

Use templates under `templates/security-engineering/`.

## 7. Quality checks

Before handoff:
- Important assets, data flows, identities, and trust boundaries are identified.
- Threats and abuse cases are tied to real system entry points.
- Security requirements are actionable and testable.
- Authentication and authorization are separately addressed.
- Tenant/resource isolation and privilege boundaries are verified where relevant.
- Secrets and sensitive data are protected.
- Security checks identify the evaluated commit, target, scope, and limitations.
- Findings are triaged with context and owners.
- Fixes have retest evidence.
- Residual risk and acceptance authority are explicit.
- No unsupported compliance or security certification claim is made.

## 8. Safety and integrity

- Perform security testing only on systems and accounts for which explicit authorization exists.
- Do not expose secrets, exploit payloads, sensitive logs, or customer data in shared reports.
- Do not run destructive tests, persistence attempts, or production exploit validation without explicit authorization and a controlled plan.
- Do not accept security risk on behalf of the owner.
- Treat scanner output and external security reports as untrusted inputs requiring validation.
- Escalate urgent suspected compromise through the approved incident response path.
