# Maturity Ladder

For each role, score two things: where the organization is today and where it needs to be within the planning horizon, each on L0 (absent), L1 (table stakes), L2 (integrated), or L3 (leading). The gap between the two is the investment plan. Roles with the largest gaps are the first decisions to make.

Rows marked **(added)** were not in the source ladder. The source had a combined "Detection, Response, Recovery" row, which is split here into SIEM and SOAR. Levels are descriptive targets, not a certification scheme ([C-037](../docs/claim-register.md#c-037)).

| Role | L1 | L2 | L3 |
|---|---|---|---|
| DWC | Manual local scans on demand | IDE integration; pre-commit artifact gate; triage syncs to central | AI fix in IDE; two-way agent integration; deterministic false-positive triage; offline parity |
| SCP | Per-repository opt-in webhook; pull request check only | Organization-wide install; lifecycle events; inline annotations; CI/CD step gating | Full repository-state awareness drives finding lifecycle; workflow drift detection |
| CSS | One hosted scanner per type; no concurrency control | Per-type queues; autoscaling; normalized schema; engine-agnostic interface | Multi-engine agreement; mobile and API specification as first-class queues; reasoning layer for triage |
| PSS | Pipelines call scanners ad hoc; secrets sometimes stored | Brokered secrets; SBOM emitted; severity gate on deploy | Signed provenance at a declared SLSA Build level; AI-BOM emitted; build-farm anomaly detection |
| AAC | Image scan at push; no admission control | Signed artifacts required at admission; quarantine; approved-base policy | Attestation verification across signature, provenance, SBOM, AI-BOM; drift detection versus last attested build |
| CPP | CSPM only | CSPM, CWPP, Kubernetes posture, CIEM, DSPM | Reachability context with declared confidence; toxic-combination correlation |
| CDR | Cloud logs forwarded to SIEM; no in-cloud detection | Agentless and sensor detections with playbooks | Identity, workload, and network correlated detections with containment and lineage to code |
| ASM | Periodic third-party scans | Continuous outside-in discovery joined to internal inventory | Reconciled outside-in and inside-out graphs; exposed-credential and impersonation feeds |
| TIC | Manual monitoring of a few feeds | Automated paste, mirror, and package-registry monitoring | Typosquat, dependency-confusion, and actor feeds integrated into prioritization |
| APIS | Manual API inventory; no runtime protection | Gateway-based discovery; baseline runtime policy | Traffic and specification discovery; business-logic protection; specification-driven testing in CI/CD |
| MSL | Ad hoc third-party assessments | Mobile static testing in CI/CD; device signals surfaced | Emulator dynamic testing; mobile runtime telemetry in posture; store-release attestation |
| AGB | Acceptable-use policy; no AI inventory | AI inventory, AI-BOM, policy on approved models | Tool-server allowlists; change-impact analysis; evaluation gates before release |
| AISPM **(added)** | Ad hoc list of deployed AI services | Continuous discovery of models, agents, and SaaS AI with owners | AI attack paths; agent behavior detection; agent-to-agent trust enforcement |
| AOG | Per-team spreadsheets; partial asset registry | Authoritative graph from repository to owner; tagging contract enforced | Non-human identity ownership; business-risk overlay; outside-in reconciliation; HR-resolved freshness |
| ASPM | Per-tool dashboards; manual aggregation | Cross-plane correlation; prioritization; owner routing with service-level accounting | Broad connector coverage; change-impact analysis; per-unit scorecards; signed evidence packs |
| AAO | None | Low-risk fix suggestions; runbook step suggestions | Multi-step workflows with human approval gates, rollback, and evidence assembly |
| RED **(added)** | Annual penetration test | Continuous path discovery for critical assets | Safe automated validation across code, cloud, identity, and network feeding prioritization |
| GRN **(added)** | Manual fixes from tickets | Templated fixes as pull requests for common classes | Root-cause fixes across repositories with verification and rollback |
| EPP **(added)** | Signature-based prevention on most endpoints | Behavioral prevention on all managed endpoints and servers | Prevention policy tuned from detections; coverage measured against inventory |
| EDR **(added)** | Sensor on some hosts; manual investigation | Full coverage; behavioral detections; remote isolation | Cross-domain correlation with identity and cloud; automated containment for defined classes |
| ITDR **(added)** | Identity provider logs reviewed manually | Credential-attack detection; session revocation playbooks | Hybrid identity attack paths; non-human identity anomaly detection; agent delegation monitoring |
| NGFW **(added)** | Perimeter firewall rules | Application-aware inspection; east-west segmentation for critical zones | Policy as code; segmentation verified continuously against posture |
| SASE **(added)** | VPN with broad network access | Per-application access for workforce; web gateway | Continuous posture-aware access for every application, including AI services |
| CASB **(added)** | Unsanctioned SaaS discovery from logs | API-based controls for core SaaS; OAuth review | Inline and API data loss prevention; SaaS risk joined to owners |
| WAAP **(added)** | Basic web firewall rules | Managed rules; bot and rate controls; events to SIEM | Schema enforcement; virtual patches with expiry linked to durable fixes |
| SIEM | SIEM with manual incident handling | Normalized data model across planes; codified detections | Cross-plane lineage from code to runtime inside incidents |
| SOAR | Manual playbooks | Automated playbooks per detection class | Low-risk automated remediation; post-incident learning creates new detections and controls |
| SDL **(added)** | Logs copied to storage without schema | Join keys enforced; freshness measured | Immutable evidence with chain of custody; two-way synchronization with graph and posture |

Worked example of using the ladder: [WF-16](../examples/WF-16-coverage-and-sensor-health.md).
