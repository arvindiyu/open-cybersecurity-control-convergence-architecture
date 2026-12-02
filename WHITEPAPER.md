# From Many Reports to Few Fixes: A Vendor-Neutral Control Architecture for Code, Cloud, Endpoint, and AI Security

| | |
|---|---|
| **Version** | 0.1.0 (working draft) |
| **Date** | 2026-12-01 |
| **Status** | For review. Standards versions verified as of this date ([references](docs/references.md)) |
| **Audience** | Security architecture, application security, cloud security, security operations, platform engineering, AI platform, governance and compliance |
| **Scope** | Controls from the developer workstation to runtime, edge, endpoint, identity, SaaS, AI systems, and security operations |
| **Author** | Arvind Janardhanan ([@arvindiyu](https://github.com/arvindiyu)) |
| **License** | © 2026 Arvind Janardhanan. [CC BY-SA 4.0](LICENSE). Reuse requires credit; published adaptations must use the same license |

## How to read this paper

The paper describes **controls**: what each one does, where it lives in the lifecycle, what it consumes, what it produces, and which functional team owns the operating burden. It names **capability roles**, never products. Roles are vendor-shaped, not product-shaped: one product may cover several roles, and several products may serve one role.

Every substantive statement is tagged with a claim ID such as [C-004](docs/claim-register.md#c-004). The [claim register](docs/claim-register.md) records each claim's type, provenance, confidence, assumptions, known counterexample, and a worked example. Claim types:

| Type | Meaning |
|---|---|
| Source Fact | Stated by the source material or by a cited external standard |
| Normative Control | A requirement that a cited standard or framework supports |
| Design Recommendation | This paper's architectural judgment. Reasonable organizations may choose differently |
| Example | Illustrative scenario or number. Not a measurement |
| Open Decision | Must be decided by the adopting organization |
| Unverified | Plausible but not yet supported by evidence; treat with caution |

The architecture is **one possible path**, not the only valid one. Each major section lists its assumptions and alternative implementations. The full set is in [assumptions.md](docs/assumptions.md) and [alternative-implementations.md](docs/alternative-implementations.md).

---

## 1. Executive summary

Most security programs do not lack detections. They lack **convergence**. The same underlying problem, such as a vulnerable component, an over-privileged role, or a leaked credential, surfaces as separate findings in a code scanner, a cloud posture tool, an edge firewall, an endpoint sensor, and a SIEM. Each finding lands in a different console with a different owner guess. Asset owners receive hundreds of reports and fix few root causes.

This paper proposes a control architecture built on six ideas:

1. **Capability roles, not products.** There are 28 roles. Each is defined by function, lifecycle placement, inputs, outputs, and operating owner ([C-001](docs/claim-register.md#c-001), [C-002](docs/claim-register.md#c-002)).
2. **One control authority per lifecycle stage.** Other roles contribute context, telemetry, or secondary detection, but exactly one role decides ([C-004](docs/claim-register.md#c-004)).
3. **Stable data contracts and join keys.** Contracts make products replaceable, and join keys make signals joinable ([C-003](docs/claim-register.md#c-003), [C-019](docs/claim-register.md#c-019)).
4. **A security data lake in a two-way loop with an asset and ownership graph and a posture layer.** Signals flow in; root causes, priorities, and decisions flow back ([C-018](docs/claim-register.md#c-018)).
5. **Root-cause consolidation.** Many raw signals become one owner action delivered in the owner's existing workflow ([C-007](docs/claim-register.md#c-007)).
6. **An AI security control plane.** It governs models, agents, tools, and data across the AI development lifecycle, with unambiguous protocol vocabulary ([C-024](docs/claim-register.md#c-024)).

The catalog contains **132 controls** with stable IDs ([model/controls.md](model/controls.md)). Every control family has a worked example in [examples/](examples/README.md).

---

## 2. The problem: many reports, few fixes

Three structural causes produce signal fragmentation:

- **No shared subject.** Tools identify the same asset differently (repository path, image digest, cloud resource ID, hostname), so their findings cannot be joined.
- **No single decision-maker per stage.** Several tools claim to be the system of record for the same control. Duplicate blocks, conflicting severities, and gaps where each assumes the other decides are the result.
- **Findings, not causes.** Tools report symptoms per instance. A single shared IaC module that creates an over-privileged role across many services produces one finding per service, not one finding per module ([C-008](docs/claim-register.md#c-008)).

The design goal is to change the unit of work delivered to an asset owner from **a finding** to **a root cause with evidence**.

---

## 3. Scope, principles, and terminology

**In scope:** developer workstation, source control, build, artifact, cloud, runtime, edge and API, endpoint and identity, network and SaaS, AI systems, security operations, and the cross-cutting governance layer.

**Out of scope:** physical security, operational technology, product selection, and organization-specific current state. A blank [capability coverage template](model/capability-coverage.md) is provided for current-state assessment instead.

### Principles

1. Roles are contracts. Products are evaluated per role against the [role-to-product test](model/roles.md#role-to-product-evaluation-test).
2. Every stage has exactly one authority. That is a design recommendation, not a law ([C-004](docs/claim-register.md#c-004)).
3. Observed state is not ground truth. Every signal declares coverage, freshness, and confidence ([C-010](docs/claim-register.md#c-010)).
4. Remediation lands in the owner's workflow (pull request, ticket, or change), not a new console ([C-015](docs/claim-register.md#c-015)).
5. Evidence is a byproduct of normal operation ([C-031](docs/claim-register.md#c-031)).
6. Every enforcing gate declares its failure mode ([C-029](docs/claim-register.md#c-029)).
7. Automation that writes to production is reversible and, for high-impact changes, human-approved ([C-026](docs/claim-register.md#c-026)).

**Terminology:** acronyms are defined in the [glossary](docs/glossary.md). Ambiguous acronyms are never used bare. In particular, "ACP" is always written out ([C-023](docs/claim-register.md#c-023)).

---

## 4. Reference architecture

The reference architecture has five layers: control points, an AI security control plane rail, normalization, the security data lake, and correlation, which leads to owner action and security operations. A closed feedback loop turns outcomes into new or tuned controls.

```mermaid
flowchart LR
  subgraph CP["Control points: one authority per stage"]
    direction TB
    DEV["Developer: DWC"]
    SRC["Source: SCP"]
    BLD["Build: PSS"]
    ART["Artifact: AAC"]
    CLD["Cloud: CPP"]
    RUN["Runtime: CDR"]
    EDG["Edge and API: WAAP and APIS"]
    EPI["Endpoint and Identity: EPP, EDR, ITDR"]
    NET["Network and SaaS: NGFW, SASE, CASB"]
  end

  subgraph AIR["AI security control plane rail"]
    direction TB
    AGB["AGB: AI-BOM, model policy, tool allowlist"]
    AISPM["AISPM: runtime AI posture, agent behavior"]
    GW["Policy enforcement points: AI gateway, tool proxy"]
  end

  NORM["Normalize: asset_id, owner_id, control_id, applied_at, observed_at, evidence_ref"]
  SDL[("Security data lake: raw telemetry, normalized findings, immutable evidence")]

  subgraph CORE["Correlate"]
    direction TB
    AOG["AOG: asset and ownership graph"]
    ASPM["ASPM: root cause, priority, routing"]
    RED["RED: attack validation"]
  end

  ACT["Owner action: one pull request, ticket, block, or isolate per root cause"]
  SOC["SOC: SIEM correlation and SOAR response"]

  CP -->|"Plane Events and Findings"| NORM
  AIR -->|"AI telemetry"| NORM
  NORM --> SDL
  SDL <-->|"two-way: signals in, decisions back"| CORE
  CORE -->|"Root-Cause Alert"| ACT
  SDL --> SOC
  SOC -->|"response actions"| ACT
  ACT -.->|"closed-loop feedback: new policy, detection, or gate"| CP
  ACT -.-> AIR
```

*Source: [diagrams/01-reference-architecture.mmd](diagrams/01-reference-architecture.mmd)*

**How to read it.** Control points decide and emit. The AI rail spans every stage because AI appears in development, build, and runtime. Normalization stamps the join keys. The lake stores raw and normalized records and immutable evidence. Correlation, using the asset and ownership graph (AOG), posture management (ASPM), and attack validation (RED), reads from the lake and writes decisions back. Owners receive one action per root cause. Security operations works from the same lake.

**Assumptions:** [A-01](docs/assumptions.md#a-01), [A-02](docs/assumptions.md#a-02), [A-07](docs/assumptions.md#a-07).

**Alternatives:** an event bus instead of a lake-first design, federated query instead of central storage ([D-03](docs/alternative-implementations.md#d-03-lake-first-event-bus-or-federated-query)), and an asset-management-anchored graph instead of a security-owned one ([D-04](docs/alternative-implementations.md#d-04-security-owned-graph-or-platform-anchored-graph)).

**Worked example:** [WF-15 signal consolidation](examples/WF-15-signal-consolidation.md).

---

## 5. Lifecycle spine: where controls live

The spine has ten lifecycle stages, a cross-cutting AI stage, and a cross-cutting governance layer. A stage may contain more than one decision point (for example, edge and API has inline request enforcement and an API system of record). Each decision point has one authority.

```mermaid
flowchart LR
  S1["1 Developer<br/>IDE, CLI, pre-commit"] --> S2["2 Source<br/>repository, pull request"]
  S2 --> S3["3 Build<br/>CI/CD pipeline"]
  S3 --> S4["4 Artifact<br/>registry, admission"]
  S4 --> S5["5 Cloud<br/>accounts, Kubernetes, data"]
  S5 --> S6["6 Runtime<br/>workload, host, process"]
  S6 --> S7["7 Edge and API<br/>web, API, gateway"]
  S8["8 Endpoint and Identity<br/>laptop, server, directory, session"]
  S9["9 Network and SaaS<br/>segmentation, access edge, SaaS"]
  S10["10 AI systems<br/>models, agents, tools, data"]
  S11["11 Security operations<br/>detect, respond, recover"]
  X["Cross-cutting governance<br/>SDL, AOG, ASPM, RED, GRN, AAO"]

  S10 -.-> S1
  S10 -.-> S3
  S10 -.-> S6
  S8 --- S9
  S6 --> S11
  S7 --> S11
  S8 --> S11
  S9 --> S11
  X -.-> S2
  X -.-> S5
  X -.-> S11
```

*Source: [diagrams/02-lifecycle-spine.mmd](diagrams/02-lifecycle-spine.mmd)*

| Stage | Where it is applied | Control objective | Authority | Evidence sent to the lake | Owner action | Example |
|---|---|---|---|---|---|---|
| 1 Developer | IDE, CLI, pre-commit hook | Find and fix before code leaves the workstation | DWC | Local finding, artifact hashes, triage decision | Fix before push or request an exception | [WF-01](examples/WF-01-precommit-gate.md) |
| 2 Source | Webhooks, pull requests, repository settings | Every repository covered; policy-violating changes do not merge | SCP | Repository, commit, pull request, ownership lineage | Merge, remediate, or defer with rationale | [WF-02](examples/WF-02-pull-request-policy-gate.md) |
| 3 Build | CI/CD pipeline | Trustworthy build, provenance, risk-aware deploy gate | PSS | Build verdict, provenance, SBOM, AI-BOM | Repair the input or approve a gated release | [WF-03](examples/WF-03-build-provenance-and-deploy-gate.md) |
| 4 Artifact | Registry promotion; Kubernetes API-server admission | Only signed, attested, policy-compliant artifacts run in production | AAC | Digest, signature, attestation, admission verdict | Replace the artifact or request a time-bound exception | [WF-04](examples/WF-04-container-image-admission.md) |
| 5 Cloud | Accounts, Kubernetes, data stores | Configuration, entitlement, and data exposure within policy | CPP | Asset, exposure, entitlement, sensitive-data signal | Fix IaC, policy, identity, or exposure | [WF-06](examples/WF-06-shared-iac-module-privilege.md) |
| 6 Runtime | Workloads, hosts, processes | Detect and contain in-progress threats | CDR | Runtime event, process, identity, reachability | Contain, investigate, then fix the root cause | [WF-08](examples/WF-08-leaked-credential-in-production.md) |
| 7 Edge and API | Web edge, API gateway | Block malicious requests now; know and protect every API | WAAP (requests); APIS (API system of record) | Request, API asset, policy decision, attack pattern | Block now; create a durable code or policy fix | [WF-09](examples/WF-09-internet-reachable-injection.md) |
| 8 Endpoint and Identity | Laptops, servers, directory, sessions | Prevent, detect, and respond on hosts and identities | EPP (prevent); EDR (host detection and response); ITDR (identity) | Device, process, user, session, isolation action | Isolate, revoke, investigate, remediate | [WF-12](examples/WF-12-endpoint-to-identity-compromise.md) |
| 9 Network and SaaS | Perimeter, segments, access edge, SaaS tenants | Explicit access, constrained egress, controlled SaaS data | NGFW (network); SASE (access); CASB (SaaS) | Flow, session, SaaS grant, data verdict | Tighten segmentation, revoke grants, restrict egress | [WF-13](examples/WF-13-risky-saas-integration.md) |
| 10 AI systems | AI development, model registry, agent runtime, tool servers, agent-to-agent links | Registered, constrained, observed AI | AGB (development side); AISPM (runtime side) | Model, agent, prompt, tool call, data flow, policy decision | Register, constrain, investigate, or remediate the AI workload | [WF-10](examples/WF-10-unregistered-ai-agent.md) |
| 11 Security operations | SIEM, SOAR, case management | Correlate, respond, recover, learn | SIEM (correlation); SOAR (response) | Incident, response action, lessons | Run the playbook; feed lessons back | [WF-11](examples/WF-11-zero-day-response.md) |
| Governance | Lake, graph, posture, validation, remediation | Normalize, attribute, correlate, route, prove | SDL, AOG, ASPM, RED, GRN, AAO | Canonical finding, Root-Cause Alert, evidence pack | One pull request, ticket, or response run per root cause | [WF-15](examples/WF-15-signal-consolidation.md) |

**Kubernetes admission placement.** Kubernetes admission controllers act on requests to the API server when objects are created or updated, not when a node pulls an image ([C-011](docs/claim-register.md#c-011)). Artifact controls therefore run at registry promotion and at workload admission.

**Assumptions:** [A-01](docs/assumptions.md#a-01), [A-09](docs/assumptions.md#a-09).

**Alternatives:** collapse stages 5 and 6 into one posture-and-detection authority when one platform serves both ([D-08](docs/alternative-implementations.md#d-08-single-platform-consolidation-or-best-of-breed-roles)).

---

## 6. Control authority model

The enterprise objective is not to pick the product with the most features. It is to define one **control authority** for each stage, with every other role contributing **context, telemetry, or secondary detection**. Without that, several tools claim to be the system of record for the same decision ([C-004](docs/claim-register.md#c-004)).

When one authority exists, multiple observers of the same attack become a strength rather than noise ([C-005](docs/claim-register.md#c-005)):

```mermaid
flowchart TB
  subgraph Stage["Stage: inline web and API traffic"]
    WAAP["WAAP: authority<br/>decides allow, block, challenge"]
  end
  APIS["APIS: API inventory and schemas"] -->|context| WAAP
  CDR["CDR: runtime context"] -->|context| WAAP
  TIC["TIC: signatures and bot feeds"] -->|enrichment| WAAP
  WAAP -->|"Plane Event: edge.block"| SIEM["SIEM: event sink"]

  subgraph Observers["Same attack, six observers"]
    O1["WAAP sees an injection payload"]
    O2["APIS sees business-logic abuse"]
    O3["CSS sees an unparameterized query"]
    O4["CPP sees an exposed vulnerable workload"]
    O5["ITDR sees a misused credential"]
    O6["EDR sees an anomalous database process"]
  end
  Observers -->|"grouped by asset_id and root_cause_id"| RCA["One Root-Cause Alert"]
```

*Source: [diagrams/03-authority-vs-contributors.mmd](diagrams/03-authority-vs-contributors.mmd)*

### Authority register

This register is carried from the source blueprint and neutralized. The SDL row is added. Publishing and reviewing this register is itself a control (GOV-13).

| Decision point | Authority | Contributors | Decision note |
|---|---|---|---|
| Developer workstation: artifacts, local scan, AI assist | DWC | AGB, GRN, CSS, ASPM | The first and cheapest gate. Others feed it rather than block a push themselves |
| Source control: orchestration, lifecycle, leaks | SCP | CSS, TIC, AGB, ASPM, RED | One install per organization. ASPM annotates; SCP decides |
| CI/CD: provenance, SBOM, AI-BOM, deploy gate | PSS | CSS, AGB, APIS, ASPM, AOG | Scanners provide findings, ASPM provides policy, AOG provides the owner, PSS gates |
| Artifact admission | AAC | CSS, PSS, CPP, ASPM | The last chance before production. One controller, one verdict |
| Cloud posture: CSPM, CWPP, Kubernetes, CIEM, DSPM | CPP | CSS, AOG, ASPM, ITDR, AISPM | IaC says what should exist; CPP reports what is observed |
| Cloud runtime detection and response | CDR | CPP, EDR, ITDR, SIEM, TIC | Posture without detection is slow; detection without posture lacks context |
| Identity threat detection and response | ITDR | CPP (CIEM), EDR, SIEM, SASE, TIC | CIEM is posture; ITDR is detection and response |
| Endpoint prevention | EPP | TIC, EDR, ITDR | Prevention and detection are separate roles even when one agent delivers both |
| Endpoint detection and response | EDR | EPP, ITDR, SIEM, TIC, SOAR | EDR owns host observations; SIEM still owns correlation at scale |
| Mobile application and device | MSL | CSS, EDR, AOG, ASPM | Device management is a telemetry source, not the application-security owner |
| Network enforcement and segmentation | NGFW | CPP, SIEM, TIC, SASE | Segmentation inside the cloud is coordinated with cloud posture |
| User and branch access | SASE | ITDR, EDR, CASB, NGFW | Access decisions are identity- and posture-based |
| SaaS security and data exposure | CASB | ITDR, SASE, CPP (DSPM), SIEM | The only role that sees SaaS end to end |
| Inline web and API traffic | WAAP | APIS, CDR, SIEM, TIC | Asks "is this request malicious?" |
| API discovery, posture, testing, behavior (including model and tool APIs) | APIS | WAAP, AGB, CPP (DSPM), CDR, SIEM | Asks "should this caller perform this action?" |
| AI development lifecycle | AGB | DWC, SCP, PSS, AISPM | Owns AI-BOM, model-use policy, coding-agent guardrails |
| AI runtime | AISPM | CPP, APIS, EDR, CDR, AGB | The runtime half of the AI control plane |
| External attack surface | ASM | CPP, APIS, TIC, AOG | The only outside-in view |
| Threat intelligence and code leaks | TIC | ASM, EDR, CDR, SCP | Intelligence exists to enrich detectors and prioritize response |
| Attack validation | RED | ASPM, AOG, CPP, ITDR, APIS, GRN | Separates theoretical from demonstrated exploitability ([C-009](docs/claim-register.md#c-009)) |
| Automated remediation | GRN | AOG, ASPM, DWC, AAO, RED | Fixes are a role, not a feature |
| Asset and ownership | AOG | Every signal source | If this fails, findings continue but nothing is remediated ([C-006](docs/claim-register.md#c-006)) |
| Cross-plane correlation, prioritization, evidence | ASPM | CSS, PSS, AGB, APIS, CPP, CDR, AISPM, AOG, RED, GRN | Not a scanner; the correlation, priority, and routing layer |
| Agent orchestration | AAO | GRN, RED, AGB, AISPM, ASPM, SOAR | Sequences multi-step agent workflows under approval gates |
| SOC correlation and hunting | SIEM | Every detector, TIC, AOG | One normalized schema across detectors |
| SOC response and case management | SOAR | SIEM, EDR, CDR, ITDR, WAAP, GRN, AOG | Where playbooks become runs |
| Compliance posture and evidence packs | ASPM | PSS, AAC, CPP, SIEM, AOG, SDL | Evidence is assembled from normal operation |
| Security data storage, normalization, custody **(added)** | SDL | Every emitter, AOG, ASPM, SIEM | Owns join-key enforcement, freshness, and evidence custody |

**Assumptions:** [A-10](docs/assumptions.md#a-10).

**Alternatives:** layered multi-authority with an explicit precedence order, and federated authorities per business unit ([D-02](docs/alternative-implementations.md#d-02-centralized-or-federated-enforcement)).

**Worked example:** [WF-09 internet-reachable injection](examples/WF-09-internet-reachable-injection.md).

---

## 7. Capability roles

The full catalog is in [model/roles.md](model/roles.md). There are 28 roles grouped by where they decide:

| Group | Roles |
|---|---|
| Build-side | DWC, SCP, CSS, PSS, AAC |
| Cloud and runtime | CPP, CDR |
| External | ASM, TIC |
| Edge and API | WAAP, APIS |
| Endpoint, identity, network, SaaS | EPP, EDR, ITDR, MSL, NGFW, SASE, CASB |
| AI | AGB, AISPM |
| Governance | SDL, AOG, ASPM, RED, GRN, AAO |
| Security operations | SIEM, SOAR |

**Operating burden versus remediation burden.** The operating owner runs the control: deployment, tuning, health, and evidence. The asset owner, resolved by AOG, fixes what the control finds. Conflating the two is a common reason security teams become ticket routers ([C-015](docs/claim-register.md#c-015)). Owner assignments in the catalog are recommendations ([C-016](docs/claim-register.md#c-016)).

**Many-to-many products.** A single platform may serve CPP, CDR, and part of AISPM. That reduces integration work but concentrates risk: if the platform fails, several roles fail at once. Each role's failure mode should be declared independently ([C-014](docs/claim-register.md#c-014)).

**Alternatives:** build, buy, or extend per role ([D-01](docs/alternative-implementations.md#d-01-build-buy-or-extend-per-role)); single-platform consolidation or best-of-breed ([D-08](docs/alternative-implementations.md#d-08-single-platform-consolidation-or-best-of-breed-roles)).

---

## 8. Control model

The full catalog is in [model/controls.md](model/controls.md). The 65 source controls keep their original IDs, and 67 labeled additions close completeness gaps.

| Family | Controls | Primary stage |
|---|---|---|
| DEV | 6 | Developer |
| SCM | 7 | Source |
| CICD | 10 | Build |
| REG | 7 | Artifact |
| VUL | 4 | Cross-cutting |
| CLD | 12 | Cloud |
| API and EDGE | 8 | Edge and API |
| MOB | 5 | Developer to endpoint |
| END and IDN | 9 | Endpoint and identity |
| NET and SAAS | 8 | Network and SaaS |
| DPR | 4 | Cross-cutting |
| AI | 16 | AI systems |
| GOV | 16 | Governance |
| SDL | 5 | Governance |
| SOC | 6 | Security operations |
| RES and TEV | 9 | Cross-cutting |
| **Total** | **132** | |

**Control functions and the NIST Cybersecurity Framework.** This paper uses Preventive, Detective, and Responsive as a control-function taxonomy. Those labels are not the CSF 2.0 Functions (Govern, Identify, Protect, Detect, Respond, Recover) ([C-032](docs/claim-register.md#c-032)). The mapping is approximate:

| Control function | Typical CSF 2.0 Function |
|---|---|
| Preventive | Protect; Govern for policy and authority controls |
| Detective | Detect; Identify for inventory and posture controls |
| Responsive | Respond; Recover for rollback, key recovery, and restoration |

**Tiers** (Required, Emerging, Experimental) reflect a point-in-time judgment and should be reassessed at least annually ([C-037](docs/claim-register.md#c-037)).

---

## 9. Data contracts and join keys

Seven contracts are defined in [model/data-contracts.md](model/data-contracts.md): Finding, Triage Decision, Fix Instruction, Asset Node, Plane Event, Root-Cause Alert, and Evidence Pack. The Root-Cause Alert is formalized here from the sources' prose.

Seven join keys appear on every record: `asset_id`, `owner_id`, `control_id`, `applied_at`, `observed_at`, `evidence_ref`, and `root_cause_id`. Every record also carries quality fields for coverage, freshness, and confidence ([C-019](docs/claim-register.md#c-019), [C-010](docs/claim-register.md#c-010)).

**Practical test for any product under evaluation:** ask it to ingest an existing finding, write to the asset graph with a supplied `asset_id`, emit a Plane Event the lake can consume, and return a Fix Instruction in the shared shape ([C-003](docs/claim-register.md#c-003)). Contracts reduce lock-in. They do not remove migration cost, because history, tuning, and workflows still move.

---

## 10. Security data lake, asset graph, and posture loop

The lake is not a passive archive. It sits in a **two-way loop** with the asset and ownership graph and the posture layer ([C-018](docs/claim-register.md#c-018)). When one platform provides both posture and graph capabilities, the two-way arrow runs between the lake and that platform. No product needs to be named for the architecture to hold.

```mermaid
sequenceDiagram
  autonumber
  participant CP as Control point
  participant SDL as Security data lake
  participant AOG as Asset and ownership graph
  participant ASPM as Posture and correlation
  participant OWN as Asset owner
  CP->>SDL: Plane Event or Finding with join keys and quality fields
  SDL->>AOG: Unresolved identifiers for asset and owner resolution
  AOG-->>SDL: asset_id, owner_id, business_risk, relations
  SDL->>ASPM: Normalized, asset-tagged findings
  ASPM->>ASPM: Cluster by root cause, add reachability and exploitability
  ASPM-->>SDL: Root-Cause Alert, priority, Triage Decisions
  ASPM->>OWN: One action per root cause
  OWN-->>ASPM: Merge, defer with expiry, or request help
  ASPM-->>SDL: Outcome written as evidence
  SDL-->>CP: Policy or detection update, closing the loop
```

*Source: [diagrams/04-lake-graph-posture-loop.mmd](diagrams/04-lake-graph-posture-loop.mmd)*

**Why the lake gets its own role.** None of the source canvases names the lake as a role, yet all of them treat it as the hub. Without an operating owner, join-key enforcement, freshness objectives, access control, and evidence custody fall between teams ([C-017](docs/claim-register.md#c-017)). The lake also concentrates sensitive data (credentials in findings, personal data in prompts and identity logs), so redaction, retention, residency, and least-privilege access are controls in their own right ([C-043](docs/claim-register.md#c-043)).

**Assumptions:** [A-02](docs/assumptions.md#a-02), [A-06](docs/assumptions.md#a-06).

**Alternatives:** [D-03](docs/alternative-implementations.md#d-03-lake-first-event-bus-or-federated-query), [D-04](docs/alternative-implementations.md#d-04-security-owned-graph-or-platform-anchored-graph), and [D-05](docs/alternative-implementations.md#d-05-standalone-correlation-or-posture-platform-extension).

---

## 11. Signal consolidation

```mermaid
flowchart TB
  A["Raw findings and events<br/>every role, many consoles<br/>(illustrative: tens of thousands per month)"]
  B["Asset-tagged<br/>same volume, now addressable by asset_id and owner_id"]
  C["Per-asset risk records<br/>deduplicated and grouped by root cause<br/>(illustrative: hundreds)"]
  D["Validated priority<br/>reachability, exposure, exploitability evidence<br/>(illustrative: tens per service)"]
  E["Root-cause fixes<br/>one pull request, IaC change, rotation, or rule per cause"]
  F["Owner action in existing workflow<br/>merge, defer with expiry, or request help, all recorded"]
  A -->|"AOG stamps keys"| B
  B -->|"ASPM correlates"| C
  C -->|"RED and runtime context; demote, never delete"| D
  D -->|"GRN composes fix"| E
  E -->|"routed by owner_id"| F
```

*Source: [diagrams/05-signal-consolidation.mmd](diagrams/05-signal-consolidation.mmd)*

The volumes shown are illustrative and come from the sources' examples, not from measurement ([C-036](docs/claim-register.md#c-036)). The asset-tagging step matters most: nothing downstream works without it ([C-006](docs/claim-register.md#c-006)). Validation **demotes** findings that were not shown to be exploitable but does not delete them. They remain for drift detection, and "not shown exploitable" never means "proven safe" ([C-009](docs/claim-register.md#c-009), [C-038](docs/claim-register.md#c-038)).

### Consolidated alert patterns

Every pattern is a worked example. The service-level targets are illustrative ([C-035](docs/claim-register.md#c-035)).

| Pattern | Raw signals before consolidation | Root cause | One owner action | Illustrative target | Example |
|---|---|---|---|---|---|
| Leaked cloud credential active in production | Secret scan, public-leak monitor, cloud key use, unusual API activity, endpoint cloud alert | Credential lifecycle failure: committed, left active, with production reach | Revoke and rotate; purge from history; move to workload identity | Contain now; fix within 24 hours | [WF-08](examples/WF-08-leaked-credential-in-production.md) |
| Shared IaC module grants excessive production access | IaC policy, one entitlement finding per consuming service, data-access path, runtime use | One shared module creates the same over-privileged role across many services | One pull request to the module; downstream roles re-evaluated on next deploy | Fix within 7 days | [WF-06](examples/WF-06-shared-iac-module-privilege.md) |
| Internet-reachable SQL injection | Static analysis pattern, exposure, edge block, API anomaly, host process event | Unparameterized query reachable from the public edge, touching order data | Parameterize the query; keep the edge rule with expiry; validate after deploy | Fix within 72 hours | [WF-09](examples/WF-09-internet-reachable-injection.md) |
| Unregistered AI service making external calls | AI-BOM policy failure, tool-call telemetry, cloud egress, API inventory, workload behavior | AI dependency, agent identity, and tool destination missing from the approved service record | Register model and agent; apply tool policy; constrain egress; document data handling | Decide within 14 days | [WF-10](examples/WF-10-unregistered-ai-agent.md) |
| Kubernetes service account reaches privileged cloud permissions | Kubernetes RBAC, entitlement finding, IaC policy, cloud audit log, workload identity | Wildcard cluster role or over-broad workload role exceeds the service's contract | Scope RBAC and workload role; redeploy; validate effective permissions | Contain within 4 hours; fix within 24 hours | [WF-07](examples/WF-07-kubernetes-workload-identity.md) |
| Running container uses an unapproved vulnerable image | Composition analysis and SBOM, registry scan, admission policy, workload exposure, image drift | Deployed digest built from a stale base image and reachable in production | Rebuild from the approved base; regenerate SBOM; sign and attest; redeploy | Fix within 72 hours | [WF-04](examples/WF-04-container-image-admission.md) |
| Vulnerable component reaches a sensitive service | Composition finding (often duplicated across scanners), SBOM lineage, reachability, data-path context | Transitive component whose vulnerable path is reachable in a sensitive service | Upgrade or replace the direct dependency; rebuild and attest; validate | Fix within 72 hours | [WF-05](examples/WF-05-reachable-vulnerable-component.md) |
| Zero-day: newly exploited component across the estate | Threat intelligence, SBOM inventory, exposure graph, edge events, runtime hunt, SIEM correlation | Exploited vulnerability present on internet-reachable assets with a credible path | Activate the zero-day playbook; one evidence pack | Contain within 4 hours; mitigate within 24 hours | [WF-11](examples/WF-11-zero-day-response.md) |

**Assumptions:** [A-05](docs/assumptions.md#a-05), [A-14](docs/assumptions.md#a-14).

---

## 12. AI security control plane and AISDLC

The **AI security control plane** is the cross-plane set of governance, identity, policy, telemetry, and response for AI models, agents, tools, and data. It is a composite, not a single product or role ([C-024](docs/claim-register.md#c-024)):

```mermaid
flowchart LR
  subgraph DEVSIDE["Development side: AGB"]
    IDE["Coding assistant policy<br/>approved assistants, tool-server allowlist"]
    BOM["AI-BOM<br/>models, prompts, datasets, tools"]
    EVAL["Evaluation and adversarial tests"]
    REG["Model registry and use policy"]
  end

  subgraph IDENTITY["Identity"]
    AID["Agent identity with owner"]
    DEL["Delegation: on-behalf-of, scoped, short-lived"]
  end

  subgraph RUNTIME["Runtime enforcement"]
    GW["AI gateway<br/>input and output guardrails, defense in depth"]
    MCP["Model Context Protocol tool boundary<br/>per-tool authorization, consent"]
    A2A["Agent2Agent boundary<br/>authenticated peers, bounded delegation"]
    SBX["Sandbox and egress allowlist"]
  end

  subgraph POSTURE["Runtime posture: AISPM"]
    INV["Deployed AI inventory"]
    BEH["Agent behavior and attack paths"]
  end

  SDL[("Security data lake<br/>redacted prompts, tool calls, decisions")]

  REG --> GW
  BOM --> INV
  IDE --> MCP
  AID --> MCP
  AID --> A2A
  DEL --> A2A
  GW --> SDL
  MCP --> SDL
  A2A --> SDL
  SBX --> SDL
  SDL --> BEH
  BEH -->|"Root-Cause Alert"| OWNER["AI workload owner: register, constrain, remediate"]
  EVAL --> REG
```

*Source: [diagrams/06-ai-security-control-plane.mmd](diagrams/06-ai-security-control-plane.mmd)*

### AISDLC: controls by phase

The AI Secure Development Life Cycle (AISDLC) applies secure-development practice to AI-specific artifacts. AISDLC is a shorthand used in this paper, not a standardized term. NIST SP 800-218A extends the Secure Software Development Framework (SSDF) for generative AI and dual-use foundation models ([R-02](docs/references.md#r-02)). The NIST AI Risk Management Framework organizes AI risk work into Govern, Map, Measure, and Manage ([R-03](docs/references.md#r-03)), and its Generative AI Profile adds generative-AI-specific risks ([R-04](docs/references.md#r-04)). OWASP AISVS provides testable requirements, including for agentic and MCP security ([R-12](docs/references.md#r-12)).

| Phase | Controls | AI RMF function |
|---|---|---|
| Plan and design | Threat model including tool and agent abuse; data classification; use policy (AI-04) | Govern, Map |
| Data | Dataset provenance and classification in the AI-BOM (AI-02); redaction (DPR-02) | Map |
| Build and evaluate | AI-BOM attestation (CICD-04); evaluation (AI-03); adversarial testing (AI-14); change-impact analysis (AI-07) | Measure |
| Deploy | Registry approval (AI-04); agent identity (AI-08); tool allowlist (AI-09); sandbox and egress (AI-11) | Manage |
| Operate | Gateway guardrails (AI-05); runtime posture (AI-13); agent-to-agent trust (AI-10); telemetry (AI-16); human approval (AI-12) | Manage, Measure |
| Retire | Decommission agent identities and tool grants; retain evidence per policy (IDN-05, DPR-03) | Manage |

### Protocol vocabulary

Ambiguous protocol vocabulary causes real requirement errors, so this paper uses full names ([C-022](docs/claim-register.md#c-022), [C-023](docs/claim-register.md#c-023)).

| Term | What it is | Control implication |
|---|---|---|
| Model Context Protocol (MCP) | An open protocol connecting model hosts and clients to servers that expose tools, resources, and prompts. The specification requires explicit user consent before tool invocation and data exposure, and defines an authorization framework for HTTP transports | Treat each tool server as an asset with an owner. Allowlist servers, authorize per tool, scope tokens narrowly, and log every call (AI-09, AI-16). The protocol does not decide what a tool is allowed to do in your environment; your policy does |
| Agent2Agent (A2A) | An open protocol for communication and task delegation between agents. Agents advertise capabilities through agent descriptors | Authenticate peers, verify descriptors, bound delegation depth and scope, record delegation chains (AI-10) |
| Agent Communication Protocol | A protocol launched in 2025 that merged into A2A under the Linux Foundation in August 2025 | Do not specify it for new work. Never write "ACP" bare |
| Agent control plane | An architecture term for the management layer governing agents. Not a protocol | Use "AI security control plane" for the security composite described here |

MCP and A2A are complementary: one covers model-to-tool context and the other agent-to-agent collaboration. Neither is a complete authorization model for an enterprise ([C-022](docs/claim-register.md#c-022)). Gateway guardrails reduce prompt-injection risk but do not eliminate it. They are defense in depth alongside least-privilege tools, sandboxing, and human approval for high-impact actions ([C-021](docs/claim-register.md#c-021), [C-026](docs/claim-register.md#c-026)).

**Assumptions:** [A-08](docs/assumptions.md#a-08), [A-11](docs/assumptions.md#a-11).

**Alternatives:** [D-06](docs/alternative-implementations.md#d-06-central-ai-gateway-or-distributed-ai-policy).

**Worked examples:** [WF-10](examples/WF-10-unregistered-ai-agent.md), [WF-20](examples/WF-20-agent-proposed-remediation.md).

---

## 13. Domain coverage

The source capability matrix covered nine domains: application security, supply chain, container and Kubernetes, cloud and infrastructure, API, AI and LLM, data, mobile, and detection and response. The completeness review found these areas under-specified and added them:

| Added area | Why it matters | Controls |
|---|---|---|
| Endpoint and identity operations | Roles existed, but there were no controls | END-01..04, IDN-01..05 |
| Network, access edge, and SaaS | Roles existed, but there were no controls | NET-01..05, SAAS-01..03 |
| Inline web protection | Role existed, but there were no controls | EDGE-01..04 |
| Vulnerability and component lifecycle, including end of life | Needed for zero-day and end-of-life work | VUL-01..04 |
| Non-human identity and agent delegation | A growing share of credentials and access paths | IDN-05, AI-08..10 |
| Data protection for security telemetry | The lake concentrates sensitive data | DPR-01..04 |
| Governance: exceptions, supplier risk, independent assurance | Needed for audit-ready operation | GOV-11..16 |
| Resilience: failure modes, break-glass, key compromise, recovery | Gates and keys fail | RES-01..05 |
| Testing, evaluation, verification, and validation | Controls need efficacy evidence | TEV-01..04, AI-14 |

Use the [capability coverage template](model/capability-coverage.md) to record current state without naming products.

---

## 14. Maturity

[model/maturity.md](model/maturity.md) defines L1 to L3 for all 28 roles. Score current and target levels per role. The gap is the investment plan. The source ladder covered 16 roles plus a combined detection-and-response row; the remaining roles were added for completeness.

---

## 15. Operating model and ownership

| Responsibility | Who carries it |
|---|---|
| Running a control (deploy, tune, keep healthy, emit evidence) | Operating owner of the authority role ([model/roles.md](model/roles.md)) |
| Fixing what a control finds | Asset owner resolved by AOG |
| Setting severity and service-level policy | AppSec Engineering with GRC ([A-10](docs/assumptions.md#a-10)) |
| Approving exceptions | Accountable asset owner, with security sign-off above a risk threshold (GOV-11) |
| Keeping the authority register current | Security architecture, through GOV-13 |
| Owning orphaned assets until claimed | Organization-defined. This is an open decision ([C-016](docs/claim-register.md#c-016)) |

**Service levels.** The sources use 4-hour, 24-hour, 72-hour, 7-day, and 14-day targets in examples. These are illustrative. Each organization sets its own targets by severity, exposure, and business risk ([C-035](docs/claim-register.md#c-035)).

**Worked examples:** [WF-15](examples/WF-15-signal-consolidation.md), [WF-18](examples/WF-18-exception-lifecycle.md).

---

## 16. Implementation: one possible path

This sequence is one path, ordered by dependency rather than by calendar. Organizations with different starting points should reorder it.

1. **Foundations (dependencies for everything else).** Publish the authority register (GOV-13). Stand up the lake with join-key enforcement (SDL-01). Build the asset and ownership graph and tagging contract (GOV-01, GOV-02). Ensure organization-wide source control coverage (SCM-01) and measure sensor coverage (END-04, GOV-07).
2. **Trustworthy gates.** Pull request and deploy gates (SCM-06, CICD-08). Admission (REG-01). Declared failure modes and break-glass (RES-01, RES-02). Time-bound exceptions (GOV-11).
3. **Consolidation.** Root-cause clustering (SDL-05, GOV-04). Owner routing with service levels (GOV-06). The eight alert patterns in section 11 as acceptance tests.
4. **Validation and automation.** Attack validation (TEV-02). Templated remediation (GRN). Agent orchestration with approval and rollback (AI-12, RES-05).
5. **AI control plane.** AI inventory and AI-BOM (AI-01, AI-02). Agent identity and tool authorization (AI-08, AI-09). Runtime posture (AI-13).

The source authors' tier judgment is a useful starting point. Required items include organization-wide source control integration, an engine-agnostic scan service, pipeline sidecar provenance, artifact admission, cloud posture, the asset and ownership graph, and the normalized data fabric. Emerging items include ASPM, AI governance and AI-BOM, API security, cloud detection, hardened images, mobile security, and SLSA-aligned attestation. Experimental items include agent orchestration, AI gateway guardrails, change-impact analysis, build-farm anomaly detection, and autonomous remediation at scale ([C-037](docs/claim-register.md#c-037)).

**Alternatives:** [D-01](docs/alternative-implementations.md#d-01-build-buy-or-extend-per-role) through [D-09](docs/alternative-implementations.md#d-09-agent-autonomy-level).

---

## 17. Evidence, assurance, and feedback

```mermaid
flowchart LR
  C["Control decision<br/>gate, admission, block, detection"] --> PE["Plane Event"]
  PE --> EV[("Immutable evidence<br/>hash, signer, time, retention")]
  EV --> PACK["Evidence Pack<br/>per release or incident"]
  PACK --> MAP["Framework mapping<br/>SSDF practices, SLSA levels, CSF 2.0 outcomes"]
  MAP --> ASSURE["Independent assurance"]
  ASSURE -->|"control gaps"| GOVN["Control authority register and exceptions"]
  PE --> COV["Coverage and freshness metrics"]
  COV -->|"degraded coverage"| GOVN
  INC["Incident lessons"] --> GOVN
  GOVN -->|"new or tuned control"| C
```

*Source: [diagrams/07-evidence-feedback-loop.mmd](diagrams/07-evidence-feedback-loop.mmd)*

- **SBOMs** are produced in SPDX or CycloneDX. OWASP ASVS is an application security verification standard, not an SBOM format; ASVS verification results can be attached as evidence ([C-012](docs/claim-register.md#c-012)).
- **SSDF and SLSA** are mapped separately. SSDF is a set of practices. SLSA defines tracks and levels. Claim a declared SLSA track and level per artifact, never "SLSA compliance" in general ([C-013](docs/claim-register.md#c-013)).
- **Incident response** is part of risk management throughout the lifecycle, as NIST SP 800-61 Revision 3 frames it. Lessons learned become new detections, controls, and runbooks (SOC-06) ([C-033](docs/claim-register.md#c-033)).
- **Coverage telemetry** is a control. A control that silently stops observing part of the estate is worse than a known gap ([C-041](docs/claim-register.md#c-041)).

**Worked examples:** [WF-19](examples/WF-19-release-evidence-pack.md), [WF-16](examples/WF-16-coverage-and-sensor-health.md).

---

## 18. Decision prompts

These are carried from the source whiteboard, neutralized:

1. Which roles do we operate at L2 or above today? Which are at L1 or absent? *(This forces an honest baseline before any product conversation.)*
2. For each role, is the data contract stable? Could we replace the underlying product within a quarter? *(This surfaces lock-in risk.)*
3. What does our asset and ownership graph contain today, and how fresh is it? *(Most posture initiatives stall here.)*
4. Which controls are duplicated across products, and which products serve only one role? *(Duplication is a consolidation opportunity; single-role products give renewal flexibility.)*
5. Where does AI sit in our architecture: as a capability layer or as a coupling to one product? *(AI should be a layer consumed by every stage.)*
6. What evidence pack would we produce for the next audit, and which controls feed it? *(Compliance pull reveals gaps before auditors do.)*
7. If our largest supplier disappeared tomorrow, which roles would fail open? *(This is concentration risk; see [C-014](docs/claim-register.md#c-014).)*

---

## 19. Limitations and open decisions

- **No measurements.** Volumes, reductions, connector counts, and scan-worker counts are examples from the sources ([C-036](docs/claim-register.md#c-036)).
- **Ownership is organization-specific.** The functional-team assignments are recommendations ([C-016](docs/claim-register.md#c-016)).
- **Fast-moving standards.** AI protocol and AI security standards changed during 2025 and 2026. Versions are pinned in [references.md](docs/references.md) and should be rechecked before adoption ([A-13](docs/assumptions.md#a-13)).
- **Tiers are judgments.** Required, Emerging, and Experimental reflect the source authors' view at the time ([C-037](docs/claim-register.md#c-037)).
- **Unverified claims.** AI change-impact analysis on pull requests is promising but not proven at enterprise scale ([C-048](docs/claim-register.md#c-048)).
- **Not covered:** physical security, operational technology, product selection, and cost models.

Open decisions are tracked in [alternative-implementations.md](docs/alternative-implementations.md) and in the claim register under type "Open Decision".

---

## Appendix A. Repository map

| Path | Contents |
|---|---|
| [model/roles.md](model/roles.md) | 28 capability roles and functional teams |
| [model/controls.md](model/controls.md) | 132 controls with stable IDs |
| [model/data-contracts.md](model/data-contracts.md) | Seven contracts and join keys |
| [model/maturity.md](model/maturity.md) | L1 to L3 per role |
| [model/capability-coverage.md](model/capability-coverage.md) | Blank current-state assessment template |
| [examples/](examples/README.md) | 21 worked control workflows |
| [diagrams/](diagrams/README.md) | Mermaid diagram sources |
| [docs/claim-register.md](docs/claim-register.md) | Every claim with provenance and confidence |
| [docs/references.md](docs/references.md) | External sources with verification dates |
| [docs/source-crosswalk.md](docs/source-crosswalk.md) | How source material maps to this repository |
| [docs/assumptions.md](docs/assumptions.md) | Assumptions register |
| [docs/alternative-implementations.md](docs/alternative-implementations.md) | Decision records with alternatives |
| [docs/glossary.md](docs/glossary.md) | Acronyms and terms |
| [docs/validation-checklist.md](docs/validation-checklist.md) | Completeness and accuracy review |
