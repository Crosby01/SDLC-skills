# Test Strategy and Test Design

## Risk-based scope

Assess risk using:
- Impact if the feature fails.
- Likelihood of failure or change.
- Exposure and number/type of affected users.
- Complexity and dependency count.
- Data sensitivity and integrity consequences.
- Detectability and recovery difficulty.

Use a simple qualitative scale where reliable numbers do not exist. State the rationale; do not manufacture precise risk scores.

## Test levels

| Level | Main purpose | Typical scope |
|---|---|---|
| Unit | Verify isolated logic and invariants | Functions, domain rules, validators |
| Component | Verify a component with controlled collaborators | UI components, service modules |
| Integration | Verify real boundaries work together | Database, framework, queue, external adapter |
| Contract | Verify interface compatibility | API schemas, event contracts, consumer/provider |
| End-to-end | Verify important real workflows | User journey across multiple system boundaries |
| Acceptance | Confirm agreed user/business behavior | Stakeholder acceptance against criteria |

Choose based on architecture and risk. Avoid rigid test-pyramid rules that do not fit the system.

## Test design techniques

Use where useful:
- Equivalence partitioning.
- Boundary value analysis.
- Decision tables.
- State transition testing.
- Pairwise/combinatorial coverage.
- Error guessing based on prior defects.
- Exploratory charters.

Test a defect-prone path or high-impact rule more deeply than a trivial static display.

## Coverage and traceability

Track requirement coverage and risk coverage separately. Code coverage may identify unexecuted lines/branches but does not prove requirement completeness or correctness.

For each critical requirement, identify:
- Acceptance criteria.
- Verification method.
- Test IDs/evidence.
- Current status.
- Approved limitation, if any.

## Entry and exit criteria

Entry examples:
- Requirements and expected results are sufficiently clear.
- Build and test environment are available.
- Test data and dependencies are prepared.
- Candidate build/commit is identified.

Exit examples:
- Required tests executed.
- Blocking defects resolved or explicitly dispositioned by authorized owner.
- Gate evidence is current.
- Residual risk and untested scope are documented.

Set project-specific criteria. Do not treat a sample list as automatic policy for every tier.
