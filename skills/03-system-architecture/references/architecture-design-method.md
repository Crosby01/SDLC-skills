# Architecture Design Method

## 1. Start from drivers

An architecture driver is a requirement or constraint that can materially change the design. Capture:
- Business/user capabilities that the system must support.
- Quality attribute scenarios.
- Data ownership, privacy, and integration needs.
- Existing constraints and required compatibility.
- Team and operational capability.
- Expected evolution and uncertainty.

Avoid designing from a technology list before understanding the drivers.

## 2. Quality attribute scenarios

A useful scenario describes:
- **Stimulus:** what happens.
- **Source:** who or what causes it.
- **Environment:** under what conditions.
- **Response:** required system behavior.
- **Measure:** how the response is evaluated.

Example structure:
"When [source] performs [stimulus] under [environment], the system responds with [behavior], measured by [threshold]."

Use actual targets from product requirements or approved decisions. Do not invent latency, availability, or throughput objectives.

## 3. Architecture views

Use views that answer real stakeholder questions. A lightweight C4-style set is often useful:
- **Context:** users, system, external dependencies.
- **Container/deployment units:** applications, services, data stores, and runtime boundaries.
- **Component:** major responsibilities inside a container where necessary.
- **Dynamic/sequence:** important workflows, synchronous calls, events, and failure paths.
- **Deployment:** infrastructure, network, environments, and operational boundaries.

A small project may need only a context and component diagram. Do not create diagrams for their own sake.

## 4. Evaluate architectural styles

For each candidate, consider:
- Requirement fit.
- Complexity and operational burden.
- Team familiarity and delivery speed.
- Failure isolation and data consistency.
- Security and deployment boundaries.
- Scalability and performance.
- Testing and local development.
- Cost and migration path.

A modular monolith may be the appropriate starting point for many small products. Distributed architecture needs a concrete reason, such as independent scaling/ownership, fault isolation, or organizational boundaries, and must account for network failure, observability, deployment, and data consistency.

## 5. Component and domain boundaries

Define:
- Responsibility and owner.
- Public interface and contracts.
- Data it owns.
- Dependencies it may call.
- Events it emits/consumes where applicable.
- Failure and retry behavior.
- Extension and replacement points.

Use bounded contexts or similar domain boundaries when the business domain genuinely has distinct models and ownership. Avoid splitting services solely because a diagram looks cleaner.

## 6. Architecture validation

Validate the most consequential assumptions early. Options include:
- Thin-slice end-to-end prototype.
- API or event contract test.
- Data-volume and query experiment.
- Load/performance test.
- Dependency compatibility proof.
- Failure/recovery exercise.
- Security/threat-model walkthrough.
- Deployment and rollback rehearsal.

Choose a validation method and evidence before claiming the architecture meets the requirement.
