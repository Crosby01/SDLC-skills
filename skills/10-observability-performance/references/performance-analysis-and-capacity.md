# Performance Analysis and Capacity Engineering

## Baseline quality

Every baseline should identify:
- Build/version/commit and environment.
- Hardware/runtime/container configuration.
- Workload and traffic mix.
- Dataset shape and size.
- Concurrency, ramp-up, duration, and warm-up.
- Tool and configuration.
- Latency percentiles, throughput, error rate, and resource utilization.
- Dependencies and external service behavior.
- Limitations and repeatability notes.

A test with synthetic data or a small local database may not predict production capacity. State what it does and does not represent.

## Performance investigation

Correlate evidence across:
- Application profiles and request traces.
- Database query plans, lock waits, connection pools, and I/O.
- Cache hit ratio, eviction, and invalidation.
- CPU, memory, garbage collection, file descriptors, and threads.
- Network, DNS, TLS, and dependency latency.
- Queue backlog, worker utilization, and processing lag.
- Frontend bundle, rendering, and browser network timings.

Find the limiting resource before selecting an optimization.

## Tail latency and saturation

Do not rely only on averages. Review percentiles such as p50, p95, or p99 when meaningful, alongside error rate and resource saturation. Explain the workload and sample size behind percentile claims.

## Capacity planning

Estimate expected demand and capacity from observed behavior and explicit growth assumptions. Identify bottlenecks, headroom, scaling constraints, cost, and operational trade-offs. Label projections as estimates and revisit them as actual workload changes.

## Safe experiments

Performance/load/stress/soak/chaos testing requires a bounded target, approved environment, rate/volume limits, stop conditions, safe data, cost review, monitoring, and cleanup. Production testing needs explicit authorization and a specific plan.

## Verify optimization

Capture before/after measurements under comparable versions, environments, data, and workloads. Record functional regressions, resource trade-offs, operational complexity, and confidence. A microbenchmark improvement may not translate to user-visible improvement.
