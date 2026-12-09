# Quality Attributes and Architecture Trade-offs

## Attribute prompts

Assess only attributes relevant to the product's use and risk.

| Attribute | Architecture questions |
|---|---|
| Security | Which assets, identities, trust boundaries, and abuse cases matter? |
| Privacy | What data is necessary, where does it flow, and when is it deleted? |
| Availability | Which workflows need to remain usable during which failures? |
| Reliability | What errors, retries, consistency, and recovery behavior are needed? |
| Performance | Which user-visible operations need measured latency/throughput? |
| Scalability | Which resource or workload is expected to grow, and how? |
| Maintainability | Can the team understand, test, change, and operate the design? |
| Modifiability | Which likely changes should be isolated? |
| Interoperability | Which external contracts and compatibility guarantees matter? |
| Observability | Can the team detect, diagnose, and explain failures? |
| Recoverability | What backups, restore objectives, and recovery exercises are needed? |
| Cost efficiency | What are the main cost drivers and capacity trade-offs? |

## Trade-off examples

- Strong consistency may simplify correctness but constrain availability or latency across distributed boundaries.
- Caching may improve read performance but introduces invalidation, freshness, and privacy concerns.
- Asynchronous processing can improve responsiveness and decoupling but adds eventual consistency, retry, ordering, and operational concerns.
- Microservices can support independent ownership/deployment but increase network, data, observability, and operations complexity.
- Managed services can reduce operational burden but may increase vendor dependence or constrain data location.
- Serverless components can reduce infrastructure management but introduce platform limits, cold-start or execution constraints, and usage-based cost variability.

These are not universal rankings. Evaluate them against the actual product requirements.

## Decision record prompts

For each material trade-off:
- Which requirement is being optimized?
- Which quality attribute may worsen?
- Who experiences the consequence?
- Can the trade-off be reversed?
- What evidence or metric will tell us it is failing?
- What is the migration or mitigation path?
