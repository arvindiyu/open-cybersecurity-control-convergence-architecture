# Alternative Implementations

The reference architecture is one possible path. Each decision below records the option the paper uses, the credible alternatives, and when to choose each. All decisions are open for the adopting organization.

### D-01 Build, buy, or extend per role

| Option | Choose when | Trade-off |
|---|---|---|
| Buy a product for the role **(paper default for most roles)** | A mature market exists and the product meets the contracts | Subscription cost; roadmap dependency |
| Build in-house | The role is a differentiator, such as a scan service tuned to internal languages, or no product fits | Operating burden and staffing |
| Extend an existing platform | An owned platform already serves an adjacent role, such as extending a scan service to API-specification testing | Scope creep; the platform becomes a single point of failure |

**Decision test:** apply the [role-to-product evaluation test](../model/roles.md#role-to-product-evaluation-test).

### D-02 Centralized or federated enforcement

| Option | Choose when | Trade-off |
|---|---|---|
| Central authority per stage **(paper default)** | One platform team can run each gate for the whole organization | Can bottleneck; one policy for diverse teams |
| Federated authorities per business unit, with shared contracts | Business units run separate platforms or regulatory regimes | Inconsistent policy; harder coverage measurement |
| Layered multi-authority with a precedence order | Defense-in-depth requires two blocking points, such as edge and application | Must document which verdict wins and how conflicts are logged |

### D-03 Lake-first, event bus, or federated query

| Option | Choose when | Trade-off |
|---|---|---|
| Lake-first: copy everything into a central store **(paper default)** | Correlation and evidence need history; a data platform exists | Storage cost; residency exposure |
| Event bus with stream processing, lake as sink | Response latency matters more than history | Harder to rebuild state; schema evolution on the bus |
| Federated query over source tools | Residency rules or data volumes block copying | Query latency; tools must stay online for evidence |
| Lakehouse table formats | Analytics and security share one platform | Shared-platform governance and access control |

### D-04 Security-owned graph or platform-anchored graph

| Option | Choose when | Trade-off |
|---|---|---|
| Security-owned graph run by the Security Data Platform **(paper default)** | No trustworthy enterprise asset registry exists | Duplicates parts of IT asset management |
| Anchored on the enterprise asset or service registry | A fresh, trusted registry exists | Security-specific relations, such as non-human identity ownership, may be missing |
| Anchored on the posture platform's graph | One platform already sees most assets | Couples the spine of the architecture to one product ([C-014](claim-register.md#c-014)) |

### D-05 Standalone correlation or posture-platform extension

| Option | Choose when | Trade-off |
|---|---|---|
| Standalone ASPM consuming all sources **(paper default)** | Signals come from many products | Another platform to run |
| Extend an existing posture platform to perform correlation | One platform already holds most signals | Weaker visibility of sources outside that platform |
| Correlation in the lake using in-house logic | Strong data engineering capacity | Maintenance burden; slower feature growth |

### D-06 Central AI gateway or distributed AI policy

| Option | Choose when | Trade-off |
|---|---|---|
| Central AI gateway for model calls, plus tool proxies **(paper default)** | Many teams call external or shared models | Latency; single point of failure; bypass risk |
| Distributed policy in each agent framework or software development kit | Agents run in diverse environments, such as edge or partner systems | Inconsistent enforcement; harder evidence |
| Hybrid: central policy definition, distributed enforcement | Large estates | Policy-distribution complexity |

In every option, guardrails are defense in depth ([C-021](claim-register.md#c-021)).

### D-07 Platform-native or sidecar enforcement

| Option | Choose when | Trade-off |
|---|---|---|
| Sidecar or plugin controls in pipelines and gateways **(paper default)** | The platform lacks native security features | Tenants may bypass or tamper with them |
| Platform-native controls (build-platform provenance, registry policy, gateway policy) | The platform supports them | Lock-in to platform capabilities |

### D-08 Single-platform consolidation or best-of-breed roles

| Option | Choose when | Trade-off |
|---|---|---|
| Best-of-breed per role, joined by contracts **(paper default)** | Roles have distinct maturity needs | Integration work |
| One platform covering many roles | Integration capacity is limited | Concentration risk; weaker roles accepted |

### D-09 Agent autonomy level

| Level | Description | Prerequisites |
|---|---|---|
| 0 | Suggestions only | None |
| 1 **(paper default)** | Agents open pull requests and draft changes; humans approve and merge | Fix Instruction contract, rollback, audit trail |
| 2 | Low-impact changes auto-applied; high-impact changes approved | Impact classification, sandbox, monitoring, rollback tested |
| 3 | Broad autonomous change within guardrails | Proven efficacy at level 2; independent assurance |

See [C-026](claim-register.md#c-026) and [WF-20](../examples/WF-20-agent-proposed-remediation.md).
