---
name: fast-app-open-response
description: Diagnose app startup, responsiveness, network latency and rendering bottlenecks using real measurements.
---

# Fast app open and response

Measure first. Distinguish cold start, warm start, first meaningful content, first interaction, steady frame time and network latency. Establish device, build configuration, data size, operating conditions and repeated measurements. Include slow-tail metrics as well as median.

- Trace startup work. Move nonessential initialization away from the first interaction, load required data in dependency order, remove redundant work, and bound caches. Do not trade correct startup or security for fast-looking placeholders.
- Profile CPU, GPU, memory, I/O and network separately. Avoid blocking UI threads; batch events at appropriate boundaries, cancel obsolete requests, and use platform-supported scheduling.
- Analyze real API traces; address slow queries, oversized payloads, unnecessary round trips and duplicate transfers. Preserve authentication, cancellation, error and offline behavior.
- Test on representative devices and with realistic data, cold/warm state, poor network, and repeated interactions. Use comparisons on the same workload and output.
- Optimize the largest verified bottleneck, retest, and report before/after timing, environment, quality tradeoffs and remaining limits. Never invent performance improvements.
