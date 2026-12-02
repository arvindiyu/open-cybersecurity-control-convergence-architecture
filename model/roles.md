# Capability Role Catalog

A **capability role** is a vendor-shaped job in the control architecture, not a product. It is defined by five things: what it does, where it lives in the lifecycle, what it consumes, what it produces, and which functional team owns the operating burden.

- One product may cover several roles. A cloud-native application protection platform, for example, may serve the Cloud Posture Platform (CPP), Cloud Detection and Response (CDR), and part of the AI Security Posture Management (AISPM) roles.
- Several products may serve one role. Two scanning engines behind one Code Scan-as-a-Service (CSS) interface are still one role.
- A role is evaluated against its data contracts ([data-contracts.md](data-contracts.md)), not against a feature list.

Claim references: [C-001](../docs/claim-register.md#c-001), [C-002](../docs/claim-register.md#c-002), [C-014](../docs/claim-register.md#c-014).

## Functional teams

The operating owner runs the control: it keeps the control deployed, tuned, healthy, and producing evidence. The **remediation burden**, which means fixing what a control finds, sits with the asset owner resolved by the Asset and Ownership Graph (AOG). See [C-015](../docs/claim-register.md#c-015).

| Functional team | Typical operating burden |
|---|---|
| AppSec Platform | Builds and runs developer-facing security services: workstation tooling, source control integration, scan service, remediation agents |
| AppSec Engineering | Application risk policy, triage standards, testing strategy, posture and prioritization logic |
| Developer Experience | Developer workflow integration, IDE distribution, adoption |
| Platform Engineering | CI/CD platform, container platform, registries, API gateways |
| Cloud Platform | Accounts and landing zones, organization guardrails, network IaC |
| Cloud Security | Cloud posture, entitlement management, cloud detection content, external exposure |
| Security Operations (SOC) | Detection triage, correlation, hunting, response execution |
| Incident Response | Incident command, playbooks, post-incident learning |
| Threat Intelligence | External intelligence, leak monitoring, enrichment |
| Offensive Security | Attack validation, red teaming, penetration testing |
| Identity and Access Management | Workforce and non-human identity, authentication, privileged access |
| Endpoint Engineering | Endpoint prevention and sensor fleet |
| Network Security | Firewalls, segmentation, secure access edge, inline web protection |
| AI Platform | Model hosting, model registry, agent runtime, AI gateways |
| AI Security | AI governance policy, AI posture, AI threat modeling (often inside AppSec) |
| Security Data Platform | Security data lake, normalization, join keys, evidence store |
| Mobile Platform | Mobile build, release, and device fleet |
| Governance, Risk and Compliance (GRC) | Control framework mapping, exceptions, evidence, supplier risk |
| Privacy and Data Protection | Data classification policy, retention, residency, data loss prevention |
| IT Asset Management | Configuration management database and business service registry |
| Service and asset owners | Remediation of findings on the assets they own |

## Role catalog

Lifecycle stages refer to the spine in [WHITEPAPER.md](../WHITEPAPER.md#5-lifecycle-spine-where-controls-live). The ownership column is a design recommendation ([C-016](../docs/claim-register.md#c-016)). Each organization should confirm it.

| ID | Role | Lifecycle stage | What it does | Consumes | Produces | Operating owner | Supporting teams |
|---|---|---|---|---|---|---|---|
| DWC | Developer Workstation Companion | Developer | Runs local scans, maintains security artifacts (intent, guardrails, SBOM and AI-BOM manifests), offers AI-assisted fixes, enforces a pre-commit gate | Local workspace, enterprise findings, fix suggestions, AI tool policy | Local findings, artifact files, triage decisions, pre-commit verdict | AppSec Platform | Developer Experience, AI Security |
| SCP | Source Control Control Plane | Source | Organization-wide source control integration: event-driven scan orchestration, finding lifecycle tied to repository events, pull request checks and annotations, repository policy drift | Source control webhooks, repository metadata, commits, pull requests | Scan requests, pull request checks, finding lifecycle events, repository policy state | AppSec Platform | Platform Engineering |
| CSS | Code Scan-as-a-Service | Source, Build | Multi-engine scan fleet: static analysis, IaC, composition analysis with SBOM, secrets, container, mobile static analysis, API specification. Per-type queues and an engine-agnostic interface | Scan requests from source control, CI/CD, API, or manual triggers | Normalized findings in one schema, scan reports | AppSec Platform | AppSec Engineering |
| PSS | Pipeline Security Sidecar | Build | Brokers secrets into jobs, emits build provenance plus SBOM and AI-BOM, generates release attestations, enforces risk-aware deploy gates | Build artifacts, pipeline metadata, finding stream, gating policy | Provenance, SBOM, AI-BOM, attestations, deploy-gate verdict | Platform Engineering | AppSec Platform |
| AAC | Artifact Admission Controller | Artifact | Verifies signatures and attestations at registry promotion and at workload admission, mandates approved base images, detects drift from the last attested build, quarantines vulnerable artifacts | Artifact digest, signatures, attestations, policy | Admit or deny verdict, quarantine action, remediation ticket | Platform Engineering | Cloud Security |
| CPP | Cloud Posture Platform | Cloud, Runtime | Cloud posture (CSPM), workload protection (CWPP), Kubernetes posture, entitlement management (CIEM), data posture (DSPM), agentless or sensor-based. The primary observed-state source for cloud assets | Cloud APIs, workload telemetry, Kubernetes API, identity systems | Posture findings, reachability context, entitlement findings, data exposure signals | Cloud Security | Cloud Platform |
| CDR | Cloud Detection and Response | Runtime | Real-time detection of in-progress cloud threats: anomalous identity behavior, workload compromise, exfiltration. Separate from posture because cadence and data shape differ | Workload, identity, and network telemetry, posture context | Live detections, enriched alerts, containment actions | Security Operations (SOC) | Cloud Security |
| ASM | Attack Surface Management | External | Outside-in discovery of internet-facing assets, shadow infrastructure, exposed services. Reconciles the outside-in view with the internal asset graph | Internet scans, DNS, certificate transparency, threat feeds | External asset inventory, exposure findings, reconciliation deltas | Cloud Security | Threat Intelligence |
| TIC | Threat Intelligence and Code Leak Monitor | External | Monitors paste sites, public mirrors, package registries, and marketplaces for code leaks, credential exposure, typosquats, and threat-actor activity | External feeds, code search, package registry signals | Leak findings, indicators of compromise, package supply-chain alerts | Threat Intelligence | AppSec Engineering |
| APIS | API Security Layer | Build, Edge and API | API discovery from gateways and traffic, API posture, business-logic abuse detection, specification-driven API testing. Includes model and tool APIs | Gateway logs, traffic mirrors, API specifications | API inventory, API posture and test findings, behavioral detections | AppSec Engineering | Platform Engineering |
| MSL | Mobile Security Layer | Source, Build, Endpoint | Mobile application security testing (static and emulator-based dynamic), mobile threat defense and device posture consumed as context | Mobile repositories, emulator runs, device management signals | Mobile findings, runtime traces, device posture context | AppSec Engineering | Mobile Platform, Endpoint Engineering |
| AGB | AI Governance and BOM Plane | AI (development side) | AI visibility across the lifecycle, AI-BOM (models, prompts, fine-tunes, datasets, agent tools), model-use policy, guardrails for coding agents | Repository AI artifacts, model registry, AI tool catalog, policy | AI inventory, AI-BOM, governance verdicts | AI Security | AI Platform, GRC |
| AISPM | AI Security Posture Management | AI (runtime side) | Discovers deployed models, AI services, agents, and SaaS AI. Maps model-data-infrastructure relationships, analyzes AI attack paths, detects unregistered or misbehaving agents | Cloud and SaaS AI telemetry, model registry, egress to model services, agent and tool-call traffic | AI runtime inventory, AI posture findings, AI attack paths, agent behavior alerts | AI Security | Cloud Security, AI Platform |
| EPP | Endpoint Protection Platform | Endpoint and Identity | Prevents known and behavioral malware, exploits, and ransomware on laptops, servers, and workloads | Process, file, and network events, signature and behavioral content | Block or allow verdicts, quarantine actions | Endpoint Engineering | SOC |
| EDR | Endpoint Detection and Response | Endpoint and Identity | Host telemetry, behavioral detection, remote response, hunting. Extends to cross-domain detection when correlated with identity and cloud | Sensor telemetry: process, file, network, user events | Detections, investigation timelines, isolation and response actions | Security Operations (SOC) | Endpoint Engineering |
| ITDR | Identity Threat Detection and Response | Endpoint and Identity | Authentication monitoring, credential attack and lateral movement detection, identity response (session revocation, step-up authentication). Distinct from CIEM, which is posture | Directory and identity provider logs, authentication events, session and token telemetry | Identity detections, session responses, attack-path annotations | Identity and Access Management | SOC |
| NGFW | Network Security Plane | Edge and API, Runtime | Application-aware filtering, intrusion prevention, TLS inspection where lawful, DNS and URL filtering, east-west segmentation | Traffic flows, application signatures, threat feeds, policy | Allow, deny, or inspect decisions, flow logs, intrusion events | Network Security | Cloud Platform |
| SASE | Secure Access Service Edge | Endpoint and Identity, Edge | Per-application identity-based access (ZTNA), secure web gateway, cloud-delivered firewall, policy-integrated wide-area networking | Identity, device posture, application catalog, policy | Session decisions, inline inspection results, access logs | Network Security | Identity and Access Management, Endpoint Engineering |
| CASB | Cloud Access Security Broker | SaaS | Sanctioned and unsanctioned SaaS discovery, OAuth application risk, inline and API-based SaaS controls, data loss prevention on SaaS flows | SaaS API telemetry, proxy traffic, OAuth grant events | SaaS inventory, SaaS risk findings, data loss prevention verdicts | Cloud Security | Identity and Access Management, Privacy and Data Protection |
| WAAP | Web Application and API Protection | Edge and API | Inline HTTP(S) enforcement: common web attack filtering, virtual patching, bot and account-takeover protection, rate limiting, denial-of-service mitigation, schema enforcement | HTTP(S) requests, signatures, behavioral baselines, API schemas | Allow, block, challenge, or rate-limit decisions, web event stream | Network Security | AppSec Engineering, Platform Engineering |
| RED | Automated Attack Validation | Governance (cross-cutting) | Discovers candidate attack paths across code, cloud, identity, data, endpoint, and network, then safely tests whether they are exploitable in the tested conditions | Asset graph, findings, entitlements, reachability | Validated attack paths, exploitability evidence, prioritized worklist | Offensive Security | AppSec Engineering |
| GRN | Automated Remediation | Governance (cross-cutting) | Generates fixes as pull requests for code, IaC commits for configuration, and policy changes for runtime, then routes them to owners | Finding, code or configuration context, owner graph, fix templates | Pull request, IaC change, policy change, ticket with fix artifact | AppSec Platform | AI Platform, Platform Engineering |
| AOG | Asset and Ownership Graph | Governance (cross-cutting) | Authoritative registry joining repository to service to artifact to cloud resource to human owner and non-human identity owner, with a business-risk overlay | Source control, CI/CD, registries, cloud, identity, asset management, HR data | Live asset graph, ownership routing, business-risk overlay | Security Data Platform | IT Asset Management, AppSec Platform, Cloud Security |
| ASPM | Application Security Posture Management | Governance (cross-cutting) | Cross-plane correlation, prioritization (reachability, business risk, exploitability), remediation orchestration with service-level accounting, scorecards, evidence packs | Normalized findings, asset graph, runtime context, ticketing, identity | Prioritized risk records, routed remediation actions, scorecards, evidence packs | AppSec Engineering | GRC, AppSec Platform |
| AAO | AI Agent Orchestrator | Governance (cross-cutting) | Coordinates multi-step agent workflows across roles: sequencing remediation, proposing policy changes, drafting runbook steps, assembling evidence. Narrower agents (RED, GRN) do the work | Risk records, runbooks, policy templates, code and configuration context | Agent workflow runs, proposed changes, evidence assembly | AppSec Platform | AI Platform, AI Security |
| SIEM | Security Information and Event Management | Security operations | Centralized event store with correlation, detection rules, hunting, investigation | Events and detections from every plane, enrichment | Correlated alerts, incidents, hunt results | Security Operations (SOC) | Security Data Platform |
| SOAR | Security Orchestration, Automation and Response | Security operations | Playbook orchestration, automated response actions, case management, ticketing integration | Alerts, playbooks, integration catalog | Playbook runs, response actions, case lifecycle | Security Operations (SOC) | Incident Response |
| SDL | Security Data Lake | Governance (cross-cutting) | Stores raw telemetry, normalized findings, and immutable evidence. Enforces join keys, freshness, and access control. Feeds and receives from graph and posture | Events and findings from every control point, decisions from posture and response | Queryable normalized store, evidence records, freshness and coverage metrics | Security Data Platform | SOC, GRC, Privacy and Data Protection |

> **Gap closure.** SDL does not appear as a role in the source blueprint, although every source treats the data lake as the hub of the architecture. It is added so that the lake has a named operating owner and contracts. See [C-017](../docs/claim-register.md#c-017).

## Composite: AI Security Control Plane

The **AI security control plane** is not a single role. It is the composite of AGB (development side), AISPM (runtime side), the policy enforcement points that sit in front of models and tools (AI gateways, tool proxies), agent identity issued by Identity and Access Management, and AI telemetry landing in SDL. See [WHITEPAPER.md section 12](../WHITEPAPER.md#12-ai-security-control-plane-and-aisdlc) and [C-024](../docs/claim-register.md#c-024).

## Role-to-product evaluation test

A product fits a role when it can do all four of these using the contracts in [data-contracts.md](data-contracts.md):

1. Ingest a Finding that another role produced.
2. Write to the asset graph using a supplied `asset_id`.
3. Emit a Plane Event the security data lake can consume without custom parsing.
4. Return a Fix Instruction or Triage Decision in the shared shape.

See [D-01 in alternative-implementations.md](../docs/alternative-implementations.md#d-01-build-buy-or-extend-per-role) and [C-003](../docs/claim-register.md#c-003).
