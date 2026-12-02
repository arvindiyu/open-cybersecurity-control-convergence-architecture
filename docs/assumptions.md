# Assumptions Register

The architecture is one possible path. These assumptions make it the right path. If an assumption does not hold, follow the linked alternative.

### A-01

- **Assumption:** The organization runs workloads in public cloud, with containers and Kubernetes in production.
- **If false:** Drop or reduce the Kubernetes-specific controls (REG-01, REG-02, CLD-12). Keep posture and identity controls for the platforms in use.
- **Linked alternative:** [D-08](alternative-implementations.md#d-08-single-platform-consolidation-or-best-of-breed-roles)

### A-02

- **Assumption:** A central security data lake exists or is planned, with capacity to store raw telemetry, normalized findings, and evidence.
- **If false:** Use federated query or an event bus. The SDL role still exists logically.
- **Linked alternative:** [D-03](alternative-implementations.md#d-03-lake-first-event-bus-or-federated-query)

### A-03

- **Assumption:** Source control is centralized enough that one integration per organization boundary can reach every repository.
- **If false:** Run one integration per source control platform, all feeding the same contracts.
- **Linked alternative:** [D-02](alternative-implementations.md#d-02-centralized-or-federated-enforcement)

### A-04

- **Assumption:** An HR or identity system can resolve human owners, and teams can be mapped to services.
- **If false:** Start with a service registry maintained by engineering leadership, and accept slower ownership freshness.
- **Linked alternative:** [D-04](alternative-implementations.md#d-04-security-owned-graph-or-platform-anchored-graph)

### A-05

- **Assumption:** Engineering teams accept remediation in their own workflow (pull request, ticket, change) as part of normal work.
- **If false:** Consolidation still reduces volume, but routing needs an executive mandate and service-level accountability.
- **Linked alternative:** [D-02](alternative-implementations.md#d-02-centralized-or-federated-enforcement)

### A-06

- **Assumption:** Security telemetry, including prompts and identity logs, can be collected, retained, and joined lawfully in the relevant jurisdictions.
- **If false:** Apply stricter redaction, regional lakes, or federated query.
- **Linked alternative:** [D-03](alternative-implementations.md#d-03-lake-first-event-bus-or-federated-query)

### A-07

- **Assumption:** Products expose APIs or exports that can meet the data contracts.
- **If false:** Build an adapter, or treat the product as unfit for the role.
- **Linked alternative:** [D-01](alternative-implementations.md#d-01-build-buy-or-extend-per-role)

### A-08

- **Assumption:** AI coding assistants, AI services, and agents with tool access are in use or planned.
- **If false:** Keep AI-01 (inventory) and AI-04 (policy) and defer the rest.
- **Linked alternative:** [D-06](alternative-implementations.md#d-06-central-ai-gateway-or-distributed-ai-policy)

### A-09

- **Assumption:** The security function can require admission policy in production clusters, together with platform engineering.
- **If false:** Enforce at registry promotion only, and monitor drift.
- **Linked alternative:** [D-07](alternative-implementations.md#d-07-platform-native-or-sidecar-enforcement)

### A-10

- **Assumption:** AppSec Engineering and GRC jointly own severity, service-level, and exception policy.
- **If false:** Name the policy owner explicitly before automating gates.
- **Linked alternative:** [D-02](alternative-implementations.md#d-02-centralized-or-federated-enforcement)

### A-11

- **Assumption:** Agent autonomy starts with human approval for high-impact actions.
- **If false:** Higher autonomy needs stronger sandboxing, rollback, and monitoring first.
- **Linked alternative:** [D-09](alternative-implementations.md#d-09-agent-autonomy-level)

### A-12

- **Assumption:** A business-risk classification (critical services, regulated data) exists or can be created.
- **If false:** Use internet exposure and data sensitivity as interim proxies.
- **Linked alternative:** [D-05](alternative-implementations.md#d-05-standalone-correlation-or-posture-platform-extension)

### A-13

- **Assumption:** Standards versions are current as of 2026-12-01 (see [references.md](references.md)).
- **If false:** Recheck protocol and AI security sources first; they change fastest.
- **Linked alternative:** none

### A-14

- **Assumption:** Volumes, counts, and service-level targets in examples are illustrative.
- **If false:** Not applicable. Replace them with measured values when available.
- **Linked alternative:** none
