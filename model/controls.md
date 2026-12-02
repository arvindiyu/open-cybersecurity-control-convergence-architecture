# Control Catalog

Each control is an atomic, testable statement with a stable ID. For every control the catalog records:

- **Function**: Preventive (stops unsafe state before it propagates), Detective (surfaces risk, drift, or violation), or Responsive (blocks, routes, remediates, or contains).
- **Trigger**: the event that makes the control run.
- **Consumes / Produces**: inputs and outputs, including the evidence the control leaves behind.
- **Authority**: the single capability role that decides (see [roles.md](roles.md)). The operating owner is the operating owner of that role unless a note says otherwise.
- **Tier**: Required (table stakes today), Emerging (fast-maturing, plan for it), or Experimental (evaluate in a sandbox first). Tiers are a point-in-time judgment ([C-037](../docs/claim-register.md#c-037)).
- **Workflow**: a worked example in [examples/](../examples/README.md) that shows the control operating end to end.

Each family closes with its contributors, assumptions, alternative implementations, and claim references.

**Provenance markers**

- No marker: carried from the source canvases, wording neutralized.
- **(corrected)**: carried from the source but changed for accuracy. The claim register explains why.
- **(added)**: gap closure that no source canvas contained. The completeness review in [validation-checklist.md](../docs/validation-checklist.md) justifies each one.

Legacy IDs `DRR-01..03` from the source map to `SOC-01..03`.

## Standards alignment

Families map to external standards as informative references, not as certification claims ([C-013](../docs/claim-register.md#c-013), [C-032](../docs/claim-register.md#c-032)).

| Family | Informative references |
|---|---|
| DEV, SCM, CICD | SSDF practice groups PO, PS, PW ([R-01](../docs/references.md#r-01)); SAMM ([R-07](../docs/references.md#r-07)); SLSA Source and Build tracks ([R-13](../docs/references.md#r-13)) |
| CICD, REG | SLSA provenance ([R-13](../docs/references.md#r-13)); in-toto attestations ([R-16](../docs/references.md#r-16)); signature verification ([R-17](../docs/references.md#r-17)); SBOM formats ([R-14](../docs/references.md#r-14), [R-15](../docs/references.md#r-15)); Kubernetes admission ([R-18](../docs/references.md#r-18)) |
| VUL | SSDF Respond to Vulnerabilities ([R-01](../docs/references.md#r-01)); VEX in CycloneDX ([R-15](../docs/references.md#r-15)) |
| CLD | Kubernetes RBAC and service accounts ([R-19](../docs/references.md#r-19), [R-20](../docs/references.md#r-20)); workload identity ([R-21](../docs/references.md#r-21)) |
| API, EDGE, TEV | ASVS 5.0.0 ([R-08](../docs/references.md#r-08)); API Security Top 10 ([R-09](../docs/references.md#r-09)) |
| AI | SP 800-218A ([R-02](../docs/references.md#r-02)); AI RMF and Generative AI Profile ([R-03](../docs/references.md#r-03), [R-04](../docs/references.md#r-04)); LLM and Agentic Top 10 lists ([R-10](../docs/references.md#r-10), [R-11](../docs/references.md#r-11)); AISVS ([R-12](../docs/references.md#r-12)); MCP and A2A ([R-22](../docs/references.md#r-22), [R-23](../docs/references.md#r-23)); AI-BOM research ([R-25](../docs/references.md#r-25)); MCP threat research ([R-26](../docs/references.md#r-26)); prompt-injection benchmark ([R-27](../docs/references.md#r-27)) |
| GOV, SDL, DPR | CSF 2.0 Govern and Identify ([R-05](../docs/references.md#r-05)) |
| SOC, RES | SP 800-61r3 ([R-06](../docs/references.md#r-06)); CSF 2.0 Respond and Recover ([R-05](../docs/references.md#r-05)) |
| END, IDN, NET, SAAS, MOB | CSF 2.0 Protect and Detect ([R-05](../docs/references.md#r-05)) |

---

## DEV: Developer workstation

| ID | Control | Function | Trigger | Consumes | Produces / evidence | Authority | Tier | Workflow |
|---|---|---|---|---|---|---|---|---|
| DEV-01 | Pre-commit gate enforces the presence of required security artifacts (intent, guardrails, SBOM and AI-BOM manifests) | Preventive | `git commit` | Local repository files | Pass or block verdict; hook log with artifact hashes | DWC | Required | [WF-01] |
| DEV-02 | Local scan with engine parity to the central scan service (static analysis, IaC, composition analysis, secrets) | Detective | On save, pre-push | Local workspace | Findings in the normalized schema; local scan report | DWC | Required | [WF-01] |
| DEV-03 | AI-assisted fix proposed in the IDE | Responsive | Finding opened | Finding and code context | Patch proposal; Fix Instruction record | DWC | Emerging | [WF-20] |
| DEV-04 | Developer triage decisions sync back to the central platform | Responsive | Developer triage action | Triage decision | Status update; Triage Decision record | DWC | Required | [WF-01] |
| DEV-05 | Just-in-time training link per detection class | Responsive | Finding surfaced | Detection class | Training link in finding context; click-through telemetry | DWC | Required | [WF-01] |
| DEV-06 | AI coding-assistant policy: approved assistants, allowlisted tool servers, workspace data boundaries **(added)** | Preventive | Assistant or tool-server enablement | AI tool catalog, policy | Allow or deny; policy decision record | AGB | Emerging | [WF-10] |

**Contributors:** AGB (AI policy for IDE agents), GRN (delivers fixes to the IDE), CSS (engine parity), ASPM (pushes prioritized items).
**Assumptions:** [A-03](../docs/assumptions.md#a-03), [A-05](../docs/assumptions.md#a-05).
**Alternatives:** Enforce at the server-side pull request check only and treat local gates as advisory; this lowers developer friction but finds issues later. See [D-02](../docs/alternative-implementations.md#d-02-centralized-or-federated-enforcement).
**Claims:** [C-004](../docs/claim-register.md#c-004).

---

## SCM: Source control

| ID | Control | Function | Trigger | Consumes | Produces / evidence | Authority | Tier | Workflow |
|---|---|---|---|---|---|---|---|---|
| SCM-01 | Organization-wide source control integration installed once per organization boundary | Preventive | Organization creation | Administrator grant | Webhook coverage of every repository; install audit log | SCP | Required | [WF-02] |
| SCM-02 | Branch protection, code-ownership rules, and signed commits enforced **(corrected)** | Preventive | Repository creation or settings drift | Repository settings | Policy-compliant repository state; settings audit and drift report | SCP | Required | [WF-02] |
| SCM-03 | Repository events (archive, rename, transfer, delete) drive the finding lifecycle | Detective | Repository metadata event | Webhook event | Finding lifecycle update; event-to-update audit trail | SCP | Required | [WF-02] |
| SCM-04 | Commit or pull request triggers the full scan suite | Detective | Push; pull request open, sync, or reopen | Commit reference | Scan request to CSS; pull request check with report link | SCP | Required | [WF-02] |
| SCM-05 | Code-leak detection beyond the organization boundary | Detective | Continuous | External feeds, paste sites, public mirrors | Leak findings with source | TIC | Emerging | [WF-08] |
| SCM-06 | Pull request blocked on severity policy violation | Responsive | Pull request check failure | Policy, finding severity, asset risk | Blocking pull request status; check record | SCP | Required | [WF-02] |
| SCM-07 | Non-human identities detected and inventoried as first-class assets | Detective | Commit and scheduled | Repository and CI/CD configuration | Non-human identity inventory and risk findings | CSS | Emerging | [WF-08] |

**Contributors:** CSS (engines), TIC (external leak feed), AGB (AI-BOM check), ASPM (risk-prioritized checks), RED (reachability annotation).
**Assumptions:** [A-03](../docs/assumptions.md#a-03).
**Alternatives:** Per-repository opt-in integration (maturity level 1). It is cheaper to start but leaves coverage gaps that cannot be measured. See [D-02](../docs/alternative-implementations.md#d-02-centralized-or-federated-enforcement).
**Claims:** [C-004](../docs/claim-register.md#c-004), [C-028](../docs/claim-register.md#c-028).
**Note:** AI change-impact analysis also runs at the pull request but keeps its source ID, `AI-07`.

---

## CICD: Build and pipeline

| ID | Control | Function | Trigger | Consumes | Produces / evidence | Authority | Tier | Workflow |
|---|---|---|---|---|---|---|---|---|
| CICD-01 | Per-type scan queues with concurrency isolation | Preventive | Scan request | Scan type, repository | Job placed in the correct queue; queue metrics | CSS | Required | [WF-03] |
| CICD-02 | Reuse-or-rescan decision at the deploy step | Detective | Pipeline deploy | Latest commit, last scan | Reuse or fresh scan; decision record | PSS | Required | [WF-03] |
| CICD-03 | Build provenance emitted per build at a declared SLSA Build track level **(corrected)** | Detective | Build completion | Build inputs and steps | Signed provenance attestation | PSS | Emerging | [WF-03] |
| CICD-04 | SBOM (SPDX or CycloneDX) and AI-BOM emitted and attested per release **(corrected)** | Detective | Release build | Build manifest, AI artifacts | Signed SBOM and AI-BOM in the artifact store | PSS | Emerging | [WF-03] |
| CICD-05 | Secrets brokered into pipeline jobs as short-lived credentials, never stored | Preventive | Job start | Secret reference, workload identity | Short-lived credential; broker audit log | PSS | Required | [WF-03] |
| CICD-06 | Workflow drift, pinned third-party actions, and runner posture policy | Detective | Workflow change | Workflow diff | Policy verdict and drift alert | PSS | Emerging | [WF-03] |
| CICD-07 | Build-farm runtime anomaly detection (lateral movement, package substitution) | Detective | Continuous during builds | Runner telemetry | Anomaly alerts with runner trace | PSS | Experimental | [WF-21] |
| CICD-08 | Deploy gate keyed to severity and business risk | Responsive | Deploy step | Findings, asset risk, exceptions | Deploy-gate verdict; gate decision record | PSS | Required | [WF-03] |
| CICD-09 | Prioritized findings published to posture management | Responsive | Scan completion | Findings, code context | Publish event; ingest record | CSS | Emerging | [WF-15] |
| CICD-10 | Pipeline kill switch on supply-chain anomaly | Responsive | Anomaly or compromise signal | Anomaly alert, playbook | Paused pipelines; action log | PSS | Emerging | [WF-21] |

**Contributors:** CSS (scan execution), AGB (AI-BOM attestation), APIS (specification-driven API tests), ASPM (gating policy), AOG (owner lookup when a gate breaks).
**Assumptions:** [A-07](../docs/assumptions.md#a-07), [A-13](../docs/assumptions.md#a-13).
**Alternatives:** Emit provenance from the build platform itself rather than a sidecar. This is stronger, because the tenant cannot forge it, but depends on platform support. See [D-07](../docs/alternative-implementations.md#d-07-platform-native-or-sidecar-enforcement).
**Claims:** [C-012](../docs/claim-register.md#c-012), [C-013](../docs/claim-register.md#c-013), [C-025](../docs/claim-register.md#c-025), [C-029](../docs/claim-register.md#c-029).

---

## REG: Artifact and registry admission

| ID | Control | Function | Trigger | Consumes | Produces / evidence | Authority | Tier | Workflow |
|---|---|---|---|---|---|---|---|---|
| REG-01 | Signed artifacts required for production admission | Preventive | Registry promotion; workload create or update at the Kubernetes API server **(corrected)** | Digest, signature, trust policy | Admit or deny; admission decision log | AAC | Required | [WF-04] |
| REG-02 | Attestation verification (provenance, SBOM, scan results) at admission | Preventive | Same as REG-01 **(corrected)** | Digest, attestations, policy | Verified or rejected; verification record | AAC | Emerging | [WF-04] |
| REG-03 | Image vulnerability and malware scan at push and on a schedule | Detective | Push; schedule | Image | Findings with risk score | CSS | Required | [WF-04] |
| REG-04 | Approved hardened base-image catalog mandated | Preventive | Base-image selection | Build file, IaC | Allowed or blocked base; catalog reference | AAC | Emerging | [WF-04] |
| REG-05 | Drift detection versus the last attested build | Detective | Image or workload change | Current digest versus last attestation | Drift alert; diff record | AAC | Emerging | [WF-04] |
| REG-06 | Vulnerable artifacts quarantined from production promotion, with remediation tickets routed to the owning repository | Responsive | Severe finding on an artifact | Artifact risk score, owner | Quarantine action; ticket; audit log | AAC | Emerging | [WF-04] |
| REG-07 | Virtual machine image inventory and posture | Detective | Continuous | Image metadata | Inventory and posture findings | CPP | Required | [WF-17] |

**Contributors:** CSS (image vulnerability report), PSS (provenance and SBOM), CPP (prior runtime signal), ASPM (policy source).
**Assumptions:** [A-09](../docs/assumptions.md#a-09).
**Alternatives:** Enforce only at registry promotion and skip cluster admission. This is simpler but misses images pulled from other registries. See [D-07](../docs/alternative-implementations.md#d-07-platform-native-or-sidecar-enforcement).
**Claims:** [C-011](../docs/claim-register.md#c-011), [C-039](../docs/claim-register.md#c-039).

---

## VUL: Vulnerability and component lifecycle **(added family)**

| ID | Control | Function | Trigger | Consumes | Produces / evidence | Authority | Tier | Workflow |
|---|---|---|---|---|---|---|---|---|
| VUL-01 | Unified vulnerability record: vulnerability joined to asset, owner, reachability, and service-level target | Detective | Every new or changed finding | Findings, asset graph, reachability | One risk record per asset and root cause | ASPM | Emerging | [WF-05] |
| VUL-02 | End-of-life and end-of-support software detected, with a retirement plan per owner | Detective | Continuous; vendor lifecycle feed | SBOM inventory, image inventory, lifecycle data | End-of-life findings with retirement plan and due date | ASPM | Emerging | [WF-17] |
| VUL-03 | Estate-wide exposure query for a newly disclosed component | Responsive | Advisory or exploitation report | SBOM inventory, asset graph, exposure context | Affected-asset list with owners and exposure | ASPM | Required | [WF-11] |
| VUL-04 | Exploitability statements (VEX or equivalent) recorded with evidence and expiry | Responsive | Not-affected or not-exploitable decision | Triage decision, evidence | Signed statement; Triage Decision record | ASPM | Emerging | [WF-05] |

**Contributors:** CSS, CPP (runtime reachability), RED (exploitability evidence), TIC (exploitation intelligence), AOG.
**Assumptions:** [A-12](../docs/assumptions.md#a-12).
**Alternatives:** Keep vulnerability management in a dedicated tool and feed ASPM read-only. See [D-05](../docs/alternative-implementations.md#d-05-standalone-correlation-or-posture-platform-extension).
**Claims:** [C-034](../docs/claim-register.md#c-034), [C-038](../docs/claim-register.md#c-038), [C-040](../docs/claim-register.md#c-040).

---

## CLD: Cloud and Kubernetes

| ID | Control | Function | Trigger | Consumes | Produces / evidence | Authority | Tier | Workflow |
|---|---|---|---|---|---|---|---|---|
| CLD-01 | IaC policy gated at the pull request | Preventive | IaC change pull request | IaC plan, policy | Pass or block; policy decision record | CSS | Required | [WF-06] |
| CLD-02 | Cloud entitlement least-privilege baselines (CIEM) with an access-review loop | Preventive | Continuous | Identity and entitlement data, last-use telemetry | Excess-permission findings; entitlement diff | CPP | Required | [WF-06] |
| CLD-03 | Network segmentation, private endpoints, and edge policy in IaC | Preventive | IaC apply | Network configuration | Policy-compliant network state; drift report | NGFW | Required | [WF-09] |
| CLD-04 | Cloud posture (CSPM), workload protection (CWPP), Kubernetes posture | Detective | Continuous | Cloud and workload telemetry | Posture and runtime findings | CPP | Required | [WF-06] |
| CLD-05 | Data classification and exposure (DSPM) | Detective | Continuous | Data store scans | Classification and exposure findings | CPP | Emerging | [WF-13] |
| CLD-06 | Runtime reachability and exploitability context attached to findings | Detective | Continuous | Workload traces, dependency graph | Reachability annotation with confidence | CPP | Emerging | [WF-05] |
| CLD-07 | Toxic-combination alerts (identity, data, and exposure) | Detective | Continuous | Cross-finding graph | Combination alerts | CPP | Emerging | [WF-07] |
| CLD-08 | Auto-remediation for low-risk drift | Responsive | Drift detected | Drift, approved playbook | Remediation action with verification | CPP | Emerging | [WF-20] |
| CLD-09 | Cloud detection and response | Detective | Continuous | Runtime and identity telemetry | Live detections with lineage | CDR | Emerging | [WF-08] |
| CLD-10 | External attack-surface discovery reconciled with internal inventory | Detective | Continuous | Internet, DNS, certificate scans | External inventory, exposures, reconciliation deltas | ASM | Emerging | [WF-11] |
| CLD-11 | Organization guardrails: landing zones and organization-level preventive policies **(added)** | Preventive | Account creation; policy change | Organization structure, policy | Enforced guardrails; policy audit | CPP | Required | [WF-06] |
| CLD-12 | Kubernetes RBAC and workload identity scoped per service account and namespace **(added)** | Preventive | Manifest or binding change | Manifests, role bindings, cloud role trust | Effective-permission report; policy verdict | CPP | Required | [WF-07] |

**Contributors:** CSS (IaC findings before deploy), AOG (owner attribution), ASPM (code-to-cloud lineage), ITDR (identity context), AISPM (AI infrastructure overlay).
**Operating owner note:** CLD-11 is run by Cloud Platform. CLD-03 is co-owned by Cloud Platform and Network Security.
**Assumptions:** [A-01](../docs/assumptions.md#a-01).
**Alternatives:** Split posture across cloud-native provider tools per cloud instead of one cross-cloud platform. See [D-01](../docs/alternative-implementations.md#d-01-build-buy-or-extend-per-role).
**Claims:** [C-008](../docs/claim-register.md#c-008), [C-010](../docs/claim-register.md#c-010), [C-027](../docs/claim-register.md#c-027).

---

## API and EDGE: API security and inline web protection

| ID | Control | Function | Trigger | Consumes | Produces / evidence | Authority | Tier | Workflow |
|---|---|---|---|---|---|---|---|---|
| API-01 | API discovery from gateways and traffic, including model and tool APIs | Detective | Continuous | Gateway logs, traffic mirror | API inventory entry | APIS | Emerging | [WF-09] |
| API-02 | API-aware runtime policy (authorization context, schema) | Preventive | Per request | API request | Allow, deny, or rate-limit; policy decision log | APIS | Emerging | [WF-09] |
| API-03 | API security testing from specifications | Detective | Build | Specification, endpoint | API test findings | APIS | Emerging | [WF-09] |
| API-04 | Business-logic abuse and behavioral detection **(added)** | Detective | Continuous | API traffic baselines | Behavioral detections | APIS | Emerging | [WF-09] |
| EDGE-01 | Inline filtering of common web attacks and virtual patching **(added)** | Preventive | Per request | Request, signatures | Block or allow; web event | WAAP | Required | [WF-09] |
| EDGE-02 | Bot management and credential-stuffing or account-takeover protection **(added)** | Preventive | Per request | Behavioral baselines, reputation | Challenge or block; event | WAAP | Required | [WF-09] |
| EDGE-03 | Rate limiting and denial-of-service mitigation **(added)** | Preventive | Traffic threshold | Traffic volume | Rate limit or shed; event | WAAP | Required | [WF-11] |
| EDGE-04 | Temporary edge rules carry an expiry and a link to the durable code or policy fix **(added)** | Responsive | Virtual patch deployed | Edge rule, root-cause record | Expiring rule linked to a fix; closure evidence | WAAP | Required | [WF-09] |

**Contributors:** WAAP and APIS partner (WAAP asks "is this request malicious?"; APIS asks "should this caller perform this action?"), AGB (tool and model API linkage), CPP (sensitive data behind the API), CDR, SIEM.
**Assumptions:** [A-07](../docs/assumptions.md#a-07).
**Alternatives:** API protection delivered by the gateway or service mesh instead of a dedicated layer. See [D-07](../docs/alternative-implementations.md#d-07-platform-native-or-sidecar-enforcement).
**Claims:** [C-005](../docs/claim-register.md#c-005), [C-020](../docs/claim-register.md#c-020).

---

## MOB: Mobile

| ID | Control | Function | Trigger | Consumes | Produces / evidence | Authority | Tier | Workflow |
|---|---|---|---|---|---|---|---|---|
| MOB-01 | Mobile static testing for iOS and Android | Detective | Commit, pull request, build | Mobile repository | Mobile findings | MSL | Emerging | [WF-14] |
| MOB-02 | Mobile dynamic testing on emulators | Detective | Build | App build, test suite | Runtime findings; emulator run report | MSL | Emerging | [WF-14] |
| MOB-03 | Mobile threat defense on managed devices | Detective | Continuous | Device telemetry | Threat events | MSL | Required | [WF-14] |
| MOB-04 | Device management and posture | Preventive | Enrollment and continuous | Device state | Posture verdict | MSL | Required | [WF-12] |
| MOB-05 | Store-release attestation linking the binary to source, build, and test evidence **(added)** | Preventive | Store submission | Build provenance, test reports | Release attestation | MSL | Emerging | [WF-14] |

**Operating owner note:** Endpoint Engineering runs MOB-03 and MOB-04 and supplies their signals to MSL as context.
**Assumptions:** [A-01](../docs/assumptions.md#a-01).
**Alternatives:** Periodic third-party mobile assessments instead of pipeline testing (maturity level 1).
**Claims:** [C-044](../docs/claim-register.md#c-044).

---

## END and IDN: Endpoint and identity **(added families)**

| ID | Control | Function | Trigger | Consumes | Produces / evidence | Authority | Tier | Workflow |
|---|---|---|---|---|---|---|---|---|
| END-01 | Endpoint prevention on every managed laptop, server, and workload host | Preventive | Process, file, network event | Events, prevention content | Block or quarantine; verdict log | EPP | Required | [WF-12] |
| END-02 | Endpoint behavioral detection and hunting telemetry | Detective | Continuous | Sensor telemetry | Detections, timelines | EDR | Required | [WF-12] |
| END-03 | Remote host isolation and response | Responsive | Confirmed detection | Detection, playbook | Isolation action; response record | EDR | Required | [WF-12] |
| END-04 | Sensor coverage and health measured against the asset inventory | Detective | Continuous | Sensor heartbeat, asset graph | Coverage gaps, unhealthy sensors | EDR | Required | [WF-16] |
| IDN-01 | Phishing-resistant multi-factor authentication for workforce and privileged access | Preventive | Authentication | Identity, authenticator | Allow or step-up; authentication log | ITDR | Required | [WF-12] |
| IDN-02 | Authentication anomaly and credential-attack detection | Detective | Continuous | Authentication and token telemetry | Identity detections | ITDR | Required | [WF-12] |
| IDN-03 | Session and token revocation with forced re-authentication | Responsive | Confirmed identity threat | Detection, playbook | Revoked sessions; response record | ITDR | Required | [WF-12] |
| IDN-04 | Just-in-time privileged access with approval and session recording | Preventive | Privileged access request | Request, approval policy | Time-bound grant; audit record | ITDR | Emerging | [WF-07] |
| IDN-05 | Non-human identity lifecycle: owner, issuance, short-lived credentials, rotation, decommission | Preventive | Identity creation; schedule | Non-human identity inventory, owner graph | Rotation and expiry evidence | ITDR | Emerging | [WF-08] |

**Operating owner note:** Identity and Access Management runs IDN-01, IDN-04, and IDN-05. ITDR is listed as authority because the identity detection stage decides when those controls fail.
**Contributors:** CPP (CIEM posture), SASE (session context), SIEM, TIC (credential leak feed), AOG (non-human identity owners).
**Assumptions:** [A-04](../docs/assumptions.md#a-04).
**Alternatives:** Combine endpoint prevention and detection in one agent (common), but keep them as two roles with two decision records.
**Claims:** [C-027](../docs/claim-register.md#c-027), [C-028](../docs/claim-register.md#c-028), [C-046](../docs/claim-register.md#c-046).

---

## NET and SAAS: Network, access edge, and SaaS **(added families)**

| ID | Control | Function | Trigger | Consumes | Produces / evidence | Authority | Tier | Workflow |
|---|---|---|---|---|---|---|---|---|
| NET-01 | Application-aware perimeter inspection and intrusion prevention | Preventive | Per flow | Traffic, signatures | Allow, deny, inspect; intrusion events | NGFW | Required | [WF-11] |
| NET-02 | East-west segmentation for virtual machine and Kubernetes workloads | Preventive | Policy change; continuous | Flows, segmentation policy | Enforced segments; flow logs | NGFW | Required | [WF-09] |
| NET-03 | Egress control and DNS filtering, including destinations for model services | Preventive | Outbound connection | Destination, allowlist | Allow or deny; egress log | NGFW | Required | [WF-10] |
| NET-04 | Per-application identity-based access (ZTNA) replacing implicit network trust | Preventive | Session request | Identity, device posture, application policy | Session decision; access log | SASE | Required | [WF-12] |
| NET-05 | Secure web gateway for user web traffic | Preventive | Web request | URL, category, content | Allow, block, isolate; web log | SASE | Required | [WF-13] |
| SAAS-01 | Sanctioned and unsanctioned SaaS discovery | Detective | Continuous | Proxy and API telemetry | SaaS inventory | CASB | Required | [WF-13] |
| SAAS-02 | Third-party OAuth application and integration risk review | Detective | OAuth grant | Grant scopes, publisher, data reach | Risk finding; revoke recommendation | CASB | Emerging | [WF-13] |
| SAAS-03 | Data loss prevention on SaaS and web data flows | Preventive | Upload, share, or download | Content, classification | Allow, block, or quarantine; verdict | CASB | Emerging | [WF-13] |

**Contributors:** ITDR, EDR (device posture), CPP (DSPM linkage), SIEM.
**Assumptions:** [A-06](../docs/assumptions.md#a-06).
**Alternatives:** Distributed host firewalls and service-mesh policy instead of central network enforcement. See [D-02](../docs/alternative-implementations.md#d-02-centralized-or-federated-enforcement).
**Claims:** [C-045](../docs/claim-register.md#c-045).

---

## DPR: Data protection and privacy **(added family)**

| ID | Control | Function | Trigger | Consumes | Produces / evidence | Authority | Tier | Workflow |
|---|---|---|---|---|---|---|---|---|
| DPR-01 | Endpoint and cloud data loss prevention signals joined to asset owners | Detective | Data loss prevention event | Verdict, asset graph | Owner-routed data events | CASB | Emerging | [WF-13] |
| DPR-02 | Redaction of secrets and personal data in prompts, tool calls, and security telemetry before storage | Preventive | Ingestion | Raw telemetry, classifiers | Redacted record; redaction log | SDL | Emerging | [WF-10] |
| DPR-03 | Retention and residency policy per security data class | Preventive | Ingestion; schedule | Data class, jurisdiction | Retention enforcement evidence | SDL | Required | [WF-19] |
| DPR-04 | Least-privilege access to the security data lake, with access logging | Preventive | Query or export | Principal, data class | Allow or deny; access log | SDL | Required | [WF-15] |

**Operating owner note:** Privacy and Data Protection sets the policy for DPR-02 and DPR-03. Security Data Platform runs the enforcement.
**Assumptions:** [A-06](../docs/assumptions.md#a-06).
**Alternatives:** Federated query over source tools instead of copying data into a lake, which reduces residency exposure. See [D-03](../docs/alternative-implementations.md#d-03-lake-first-event-bus-or-federated-query).
**Claims:** [C-043](../docs/claim-register.md#c-043).

---

## AI: AI security control plane

| ID | Control | Function | Trigger | Consumes | Produces / evidence | Authority | Tier | Workflow |
|---|---|---|---|---|---|---|---|---|
| AI-01 | AI use inventory across source control, CI/CD, runtime, and developer tooling | Detective | Continuous | Repositories, runtime egress, tool catalog | AI inventory snapshot | AGB | Emerging | [WF-10] |
| AI-02 | AI-BOM for models, prompts, fine-tunes, datasets, and agent tools, kept as code | Detective | Commit and release | Repository AI artifacts, model registry | Signed AI-BOM | AGB | Emerging | [WF-03] |
| AI-03 | Model and application vulnerability evaluation before release | Detective | Model or application release | Model, evaluation suite | Evaluation findings | AGB | Experimental | [WF-10] |
| AI-04 | AI governance: model registry and use policy | Preventive | Model use request | Use request, policy | Allow, require review, or deny; decision record | AGB | Emerging | [WF-10] |
| AI-05 | Runtime input and output guardrails at an AI gateway, as defense in depth **(corrected)** | Preventive | Per model call | Prompt, retrieved context, output | Filtered, flagged, or blocked call; gateway log | AGB | Experimental | [WF-10] |
| AI-06 | Shadow-AI discovery from egress and the sanctioned catalog | Detective | Continuous | Egress flows, catalog | Unsanctioned-AI findings | AISPM | Emerging | [WF-10] |
| AI-07 | AI change-impact analysis on pull requests (blast radius, regression risk, posture delta) | Detective | Pull request open | Diff, asset graph, finding history | Analysis attached to the pull request | ASPM | Experimental | [WF-02] |
| AI-08 | Model and agent identity: every agent registered with an owner and its own non-human identity **(added)** | Preventive | Agent deployment | Agent manifest, owner | Registered agent identity | AISPM | Emerging | [WF-10] |
| AI-09 | Tool-server allowlist with per-tool authorization and least-privilege scopes for Model Context Protocol (MCP) servers **(added)** | Preventive | Tool registration; per tool call | Tool manifest, scopes, user consent | Allow or deny; tool-call log | AGB | Emerging | [WF-10] |
| AI-10 | Agent-to-agent trust: authenticated peers, verified agent descriptors, bounded delegation **(added)** | Preventive | Agent-to-agent session | Agent descriptor, credentials, delegation policy | Session decision; delegation record | AISPM | Experimental | [WF-10] |
| AI-11 | Agent sandboxing and egress constraints for code-executing or tool-using agents **(added)** | Preventive | Agent execution | Sandbox policy, egress allowlist | Constrained execution; violation events | AISPM | Emerging | [WF-10] |
| AI-12 | Human approval for high-impact agent actions; every agent change is reversible **(added)** | Preventive | Agent proposes a write, deploy, or permission change | Proposed action, impact class | Approval record; rollback reference | AAO | Required | [WF-20] |
| AI-13 | AI runtime posture and behavior detection for models, services, and agents **(added)** | Detective | Continuous | AI telemetry, tool-call flows | AI posture findings, behavior alerts | AISPM | Emerging | [WF-10] |
| AI-14 | Adversarial AI testing (prompt injection, tool misuse, data exfiltration) before and after release **(added)** | Detective | Release; schedule | Test corpus, agent under test | Adversarial test report | RED | Emerging | [WF-10] |
| AI-15 | AI threat readiness exercise for frontier-model attack scenarios | Responsive | Schedule | Scenarios, telemetry inventory | Exercise findings, detection gaps | SOAR | Experimental | [WF-11] |
| AI-16 | AI telemetry (prompts, tool calls, policy decisions) logged to the security data lake with redaction **(added)** | Detective | Per call | Gateway and agent logs | Normalized Plane Events | SDL | Emerging | [WF-10] |

**Contributors:** DWC (IDE enforcement), SCP (AI-BOM on pull requests), PSS (AI-BOM attestation), CPP (AI infrastructure posture), APIS (AI-linked APIs), EDR (OS-level agent activity), CDR (cloud AI threat context), Identity and Access Management (agent identities).
**Assumptions:** [A-08](../docs/assumptions.md#a-08), [A-11](../docs/assumptions.md#a-11).
**Alternatives:** Distributed policy in each agent framework instead of a central gateway. See [D-06](../docs/alternative-implementations.md#d-06-central-ai-gateway-or-distributed-ai-policy).
**Claims:** [C-021](../docs/claim-register.md#c-021), [C-022](../docs/claim-register.md#c-022), [C-023](../docs/claim-register.md#c-023), [C-024](../docs/claim-register.md#c-024), [C-025](../docs/claim-register.md#c-025), [C-026](../docs/claim-register.md#c-026), [C-048](../docs/claim-register.md#c-048).
**Note:** The source `AI-03` "LLM vulnerability scanning" is broadened to model and application evaluation. `AI-15` comes from the source capability matrix ("AI threat readiness") rather than the source control catalog.

---

## GOV: Governance, ownership, and posture

| ID | Control | Function | Trigger | Consumes | Produces / evidence | Authority | Tier | Workflow |
|---|---|---|---|---|---|---|---|---|
| GOV-01 | Authoritative asset graph from repository to service to artifact to cloud resource to owner, including non-human identities | Detective | Continuous | Source control, CI/CD, registries, cloud, identity, asset management | Live graph; snapshot and diff | AOG | Required | [WF-15] |
| GOV-02 | Tagging contract enforced at IaC, registry, and cloud | Preventive | IaC apply; push | Resource metadata | Compliance and drift report | AOG | Required | [WF-15] |
| GOV-03 | Orphan-asset detection (deployed without an owner) | Detective | Continuous | Asset graph | Orphan findings with age | AOG | Required | [WF-16] |
| GOV-04 | Cross-plane finding correlation into root-cause records | Detective | Every new finding | Findings, asset graph, runtime context | Root-Cause Alert; correlation record | ASPM | Emerging | [WF-15] |
| GOV-05 | Prioritization by reachability, business risk, and exploitability, with stated rationale | Detective | Every new risk record | Risk record, context | Priority score with rationale | ASPM | Emerging | [WF-05] |
| GOV-06 | Owner-routed remediation with service-level accounting | Responsive | Prioritized record | Owner, service-level policy | Ticket, pull request, or runbook action; timer record | ASPM | Required | [WF-15] |
| GOV-07 | Control coverage telemetry per stage and business unit | Detective | Continuous | Coverage signals per control | Coverage snapshot per period | ASPM | Required | [WF-16] |
| GOV-08 | Release evidence pack | Responsive | Release | Findings, attestations, decisions | Signed evidence pack | ASPM | Emerging | [WF-19] |
| GOV-09 | Agent layer coordinates pull requests, policy changes, and runbook steps | Responsive | Risk record event | Risk graph, templates | Agent action record | AAO | Experimental | [WF-20] |
| GOV-10 | Practice coverage mapped to SSDF practices and declared SLSA track levels per application **(corrected)** | Detective | Continuous | Coverage and practice signals | Mapping scorecard per period | ASPM | Emerging | [WF-19] |
| GOV-11 | Exceptions and risk acceptances are time-bound, approved by the accountable owner, and paired with compensating controls **(added)** | Responsive | Exception request | Finding, rationale, compensating control | Exception record with expiry | ASPM | Required | [WF-18] |
| GOV-12 | Supplier and third-party software risk assessed and monitored **(added)** | Detective | Onboarding; renewal; supplier incident | Supplier attestations, SBOMs, incidents | Supplier risk record | ASPM | Required | [WF-13] |
| GOV-13 | Control authority register: one decision authority per lifecycle stage, reviewed periodically **(added)** | Preventive | Architecture change; annual review | Role assignments | Published authority register | ASPM | Required | [WF-15] |
| GOV-14 | Executive scorecards: mean time to remediate, risk burn-down, coverage | Responsive | Period close | Risk records, coverage | Scorecard | ASPM | Required | [WF-16] |
| GOV-15 | Independent assurance of control operation (internal audit or third party) **(added)** | Detective | Audit cycle | Evidence packs, samples | Assurance report | ASPM | Emerging | [WF-19] |
| GOV-16 | Business-risk overlay (critical applications, regulated data) on the asset graph | Preventive | Classification change | Business service registry, data classification | Risk tier per asset | AOG | Required | [WF-05] |

**Operating owner note:** GRC runs GOV-11, GOV-12, and GOV-15. ASPM is listed as authority because it holds the records.
**Assumptions:** [A-04](../docs/assumptions.md#a-04), [A-10](../docs/assumptions.md#a-10), [A-12](../docs/assumptions.md#a-12).
**Alternatives:** Graph owned by an asset-management platform rather than a security-owned graph. See [D-04](../docs/alternative-implementations.md#d-04-security-owned-graph-or-platform-anchored-graph).
**Claims:** [C-006](../docs/claim-register.md#c-006), [C-030](../docs/claim-register.md#c-030), [C-031](../docs/claim-register.md#c-031), [C-041](../docs/claim-register.md#c-041), [C-042](../docs/claim-register.md#c-042).

---

## SDL: Security data lake **(added family)**

| ID | Control | Function | Trigger | Consumes | Produces / evidence | Authority | Tier | Workflow |
|---|---|---|---|---|---|---|---|---|
| SDL-01 | Normalization contract enforced at ingestion (required join keys) | Preventive | Ingestion | Source events | Normalized record or rejection; schema violations | SDL | Required | [WF-15] |
| SDL-02 | Immutable evidence store with chain of custody (hash, signer, time, retention) | Preventive | Evidence write | Evidence objects | Tamper-evident record | SDL | Required | [WF-19] |
| SDL-03 | Freshness and completeness objectives per source | Detective | Continuous | Ingestion metrics | Stale-source and gap alerts | SDL | Required | [WF-16] |
| SDL-04 | Two-way synchronization between the lake and the asset graph and posture layer | Detective | Continuous | Lake records, graph, decisions | Updated graph; decisions written back to the lake | SDL | Emerging | [WF-15] |
| SDL-05 | Root-cause clustering that produces Root-Cause Alerts | Detective | New normalized finding | Normalized findings, graph | Root-Cause Alert | ASPM | Emerging | [WF-15] |

**Contributors:** every control point emits; AOG supplies keys; ASPM and SIEM consume and write back.
**Assumptions:** [A-02](../docs/assumptions.md#a-02), [A-06](../docs/assumptions.md#a-06).
**Alternatives:** An event bus with stream processing, or federated query without a central copy. See [D-03](../docs/alternative-implementations.md#d-03-lake-first-event-bus-or-federated-query).
**Claims:** [C-017](../docs/claim-register.md#c-017), [C-018](../docs/claim-register.md#c-018), [C-019](../docs/claim-register.md#c-019).

---

## SOC: Security operations

| ID | Control | Function | Trigger | Consumes | Produces / evidence | Authority | Tier | Workflow |
|---|---|---|---|---|---|---|---|---|
| SOC-01 | Normalized event aggregation and correlation (legacy DRR-01) | Detective | Continuous | Events from all planes | Queryable store; retention metric | SIEM | Required | [WF-12] |
| SOC-02 | Incident response orchestration (legacy DRR-02) | Responsive | Alert or incident | Alert, playbook | Playbook run; incident record | SOAR | Emerging | [WF-11] |
| SOC-03 | Runbook codified per detection class (legacy DRR-03) | Responsive | New detection class | Detection, response steps | Versioned runbook with run history | SOAR | Required | [WF-12] |
| SOC-04 | Hypothesis-driven threat hunting across planes **(added)** | Detective | Intelligence or schedule | Lake data, intelligence | Hunt report; new detections | SIEM | Emerging | [WF-11] |
| SOC-05 | Zero-day response playbook: inventory, contain, patch, hunt, validate, report **(added)** | Responsive | Exploited-vulnerability advisory | Advisory, exposure query | Incident record; evidence pack | SOAR | Required | [WF-11] |
| SOC-06 | Post-incident learning updates detections, controls, and runbooks **(added)** | Responsive | Incident closure | Incident timeline | Control and detection changes | SOAR | Required | [WF-11] |

**Operating owner note:** Incident Response runs SOC-05 and SOC-06.
**Assumptions:** [A-02](../docs/assumptions.md#a-02).
**Alternatives:** A SIEM that queries the security data lake directly instead of holding its own store. See [D-03](../docs/alternative-implementations.md#d-03-lake-first-event-bus-or-federated-query).
**Claims:** [C-033](../docs/claim-register.md#c-033), [C-034](../docs/claim-register.md#c-034).

---

## RES and TEV: Resilience and testing **(added families)**

| ID | Control | Function | Trigger | Consumes | Produces / evidence | Authority | Tier | Workflow |
|---|---|---|---|---|---|---|---|---|
| RES-01 | Every enforcing gate declares fail-open or fail-closed behavior and the reason | Preventive | Gate design change | Gate inventory | Published failure-mode register | ASPM | Required | [WF-18] |
| RES-02 | Break-glass deployment with mandatory after-the-fact review | Responsive | Emergency override | Override request | Override record; review outcome | PSS | Required | [WF-18] |
| RES-03 | Signing-key and trust-root compromise recovery: revoke, rotate, re-sign, re-attest | Responsive | Key compromise | Key inventory, artifact list | Rotation and re-attestation evidence | PSS | Emerging | [WF-21] |
| RES-04 | Recovery objectives and degraded-mode plans for security tooling | Preventive | Annual review; tooling outage | Tool inventory, dependencies | Recovery plan; test record | SOAR | Emerging | [WF-16] |
| RES-05 | Rollback for agent-made and automated changes | Responsive | Failed or harmful change | Change record | Rollback record | AAO | Required | [WF-20] |
| TEV-01 | Dynamic application testing against running applications | Detective | Release; schedule | Running application | Dynamic test findings | CSS | Emerging | [WF-09] |
| TEV-02 | Automated attack-path validation that demotes but never deletes findings | Detective | New high-risk record | Candidate path | Exploitability evidence within tested conditions | RED | Emerging | [WF-09] |
| TEV-03 | Periodic penetration testing and red-team exercises | Detective | Schedule | Scope | Test report | RED | Required | [WF-09] |
| TEV-04 | Detection and control efficacy testing (simulated adversary behavior) | Detective | Schedule; control change | Test scenarios | Efficacy report; detection gaps | RED | Emerging | [WF-16] |

**Operating owner note:** Platform Engineering runs RES-02 and RES-03. Offensive Security runs TEV-02 through TEV-04.
**Assumptions:** [A-11](../docs/assumptions.md#a-11).
**Alternatives:** Contracted testing instead of in-house automation. See [D-01](../docs/alternative-implementations.md#d-01-build-buy-or-extend-per-role).
**Claims:** [C-009](../docs/claim-register.md#c-009), [C-014](../docs/claim-register.md#c-014), [C-029](../docs/claim-register.md#c-029), [C-047](../docs/claim-register.md#c-047).

[WF-01]: ../examples/WF-01-precommit-gate.md
[WF-02]: ../examples/WF-02-pull-request-policy-gate.md
[WF-03]: ../examples/WF-03-build-provenance-and-deploy-gate.md
[WF-04]: ../examples/WF-04-container-image-admission.md
[WF-05]: ../examples/WF-05-reachable-vulnerable-component.md
[WF-06]: ../examples/WF-06-shared-iac-module-privilege.md
[WF-07]: ../examples/WF-07-kubernetes-workload-identity.md
[WF-08]: ../examples/WF-08-leaked-credential-in-production.md
[WF-09]: ../examples/WF-09-internet-reachable-injection.md
[WF-10]: ../examples/WF-10-unregistered-ai-agent.md
[WF-11]: ../examples/WF-11-zero-day-response.md
[WF-12]: ../examples/WF-12-endpoint-to-identity-compromise.md
[WF-13]: ../examples/WF-13-risky-saas-integration.md
[WF-14]: ../examples/WF-14-mobile-app-release.md
[WF-15]: ../examples/WF-15-signal-consolidation.md
[WF-16]: ../examples/WF-16-coverage-and-sensor-health.md
[WF-17]: ../examples/WF-17-end-of-life-software.md
[WF-18]: ../examples/WF-18-exception-lifecycle.md
[WF-19]: ../examples/WF-19-release-evidence-pack.md
[WF-20]: ../examples/WF-20-agent-proposed-remediation.md
[WF-21]: ../examples/WF-21-signing-key-compromise.md
