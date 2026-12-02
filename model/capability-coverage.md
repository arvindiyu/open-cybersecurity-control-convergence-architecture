# Capability Coverage Assessment Template

This template is a neutral version of the source capability matrix. The source recorded one organization's current state as Strong, Partial, or Gap per capability. Here the status columns are blank, so any organization can complete them.

## How to use

1. For each row, record coverage as `Strong`, `Partial`, `Gap`, or `N/A`.
2. Record how the capability is delivered today: in-house build, commercial product, managed service, or none. Do not record product names in this repository.
3. Record the forward action as `Keep`, `Expand`, `Add`, or `Close gap`. These are the four forward-posture verbs used in the source.
4. Every `Gap` on a Required-tier control in [controls.md](controls.md) becomes an open decision.

## Coverage matrix

| Domain | Capability | Lifecycle stage | Roles | Controls | Coverage | Delivered by | Forward action |
|---|---|---|---|---|---|---|---|
| Application security | Static analysis | Developer, Source, Build | CSS, DWC | DEV-02, SCM-04 | | | |
| Application security | Composition analysis and SBOM | Developer, Source, Build | CSS, PSS | CICD-04, VUL-01 | | | |
| Application security | IaC scanning | Source, Build | CSS | CLD-01 | | | |
| Application security | Secrets detection | Developer, Source, Build | CSS, DWC | DEV-02, SCM-07 | | | |
| Application security | Dynamic application testing | Build, Runtime | CSS | TEV-01 | | | |
| Application security | Posture management and correlation | Governance | ASPM | GOV-04, GOV-05, GOV-06 | | | |
| Application security | AI-assisted remediation | Developer, Source | GRN, DWC | DEV-03, GOV-09 | | | |
| Application security | Non-human identity detection | Source, Build, Cloud | CSS, AOG | SCM-07, IDN-05 | | | |
| Application security | Change-impact analysis on pull requests | Source | ASPM | AI-07 | | | |
| Supply chain | Code-leak detection | External | TIC | SCM-05 | | | |
| Supply chain | CI/CD posture and integrity | Build | PSS | CICD-06 | | | |
| Supply chain | Build-farm runtime anomaly detection | Build | PSS | CICD-07 | | | |
| Supply chain | Build provenance and attestation | Build, Artifact | PSS, AAC | CICD-03, REG-02 | | | |
| Supply chain | AI-BOM emission and attestation | Source, Build, Artifact | AGB, PSS | AI-02, CICD-04 | | | |
| Supply chain | Artifact signing and verification | Artifact | AAC | REG-01 | | | |
| Supply chain | SSDF practice and SLSA level mapping | Governance | ASPM | GOV-10 | | | |
| Supply chain | Supplier risk | Governance | ASPM | GOV-12 | | | |
| Container and Kubernetes | Image vulnerability and malware scanning | Artifact | CSS | REG-03 | | | |
| Container and Kubernetes | Approved hardened base images | Artifact | AAC | REG-04 | | | |
| Container and Kubernetes | Kubernetes posture | Cloud | CPP | CLD-04 | | | |
| Container and Kubernetes | Kubernetes RBAC and workload identity | Cloud, Runtime | CPP | CLD-12 | | | |
| Container and Kubernetes | Kubernetes runtime protection | Runtime | CPP, CDR | CLD-04, CLD-09 | | | |
| Cloud | CSPM | Cloud | CPP | CLD-04 | | | |
| Cloud | CWPP | Cloud, Runtime | CPP | CLD-04 | | | |
| Cloud | CIEM | Cloud | CPP | CLD-02 | | | |
| Cloud | Toxic-combination correlation | Cloud | CPP | CLD-07 | | | |
| Cloud | Organization guardrails | Cloud | CPP | CLD-11 | | | |
| Cloud | External attack surface | External | ASM | CLD-10 | | | |
| Cloud | Unified vulnerability management | Governance | ASPM | VUL-01 | | | |
| Cloud | End-of-life software management | Governance | ASPM | VUL-02 | | | |
| API security | API discovery and inventory | Edge and API | APIS | API-01 | | | |
| API security | API runtime protection | Edge and API | APIS, WAAP | API-02, EDGE-04 | | | |
| API security | Specification-driven API testing | Build | APIS | API-03 | | | |
| Edge | Inline web protection and virtual patching | Edge and API | WAAP | EDGE-01, EDGE-04 | | | |
| Edge | Bot and account-takeover protection | Edge and API | WAAP | EDGE-02 | | | |
| AI security | AI use inventory | All | AGB, AISPM | AI-01, AI-06 | | | |
| AI security | AI-BOM | Source, Build | AGB | AI-02 | | | |
| AI security | Model and application evaluation | Build | AGB | AI-03, AI-14 | | | |
| AI security | AI governance and model registry | All | AGB | AI-04 | | | |
| AI security | Runtime guardrails (defense in depth) | AI runtime | AGB | AI-05 | | | |
| AI security | Agent identity and tool authorization | AI runtime | AISPM, AGB | AI-08, AI-09, AI-10 | | | |
| AI security | Agent sandboxing and egress | AI runtime | AISPM, NGFW | AI-11, NET-03 | | | |
| AI security | AI threat readiness | Security operations | SOAR | AI-15 | | | |
| Data security | DSPM | Cloud | CPP | CLD-05 | | | |
| Data security | Data loss prevention (cloud, SaaS, endpoint) | SaaS, Endpoint | CASB | SAAS-03, DPR-01 | | | |
| Data security | Telemetry redaction, retention, residency | Governance | SDL | DPR-02, DPR-03 | | | |
| Mobile | Mobile static testing | Source, Build | MSL | MOB-01 | | | |
| Mobile | Mobile dynamic testing | Build | MSL | MOB-02 | | | |
| Mobile | Mobile threat defense | Endpoint | MSL | MOB-03 | | | |
| Mobile | Device management and posture | Endpoint | MSL | MOB-04 | | | |
| Endpoint and identity | Endpoint prevention | Endpoint | EPP | END-01 | | | |
| Endpoint and identity | Endpoint detection and response | Endpoint | EDR | END-02, END-03 | | | |
| Endpoint and identity | Identity threat detection and response | Identity | ITDR | IDN-02, IDN-03 | | | |
| Endpoint and identity | Privileged and just-in-time access | Identity | ITDR | IDN-04 | | | |
| Network and SaaS | Segmentation and egress control | Runtime, Edge | NGFW | NET-02, NET-03 | | | |
| Network and SaaS | Per-application access and web gateway | Endpoint, Edge | SASE | NET-04, NET-05 | | | |
| Network and SaaS | SaaS discovery and OAuth risk | SaaS | CASB | SAAS-01, SAAS-02 | | | |
| Detection and response | SIEM and event aggregation | Security operations | SIEM | SOC-01 | | | |
| Detection and response | Cloud detection and response | Runtime | CDR | CLD-09 | | | |
| Detection and response | Response orchestration | Security operations | SOAR | SOC-02, SOC-03 | | | |
| Detection and response | Zero-day response | Security operations | SOAR | SOC-05, VUL-03 | | | |
| Detection and response | Connector coverage across sources and sinks | Governance | ASPM, SDL | SDL-01 | | | |
| Detection and response | Asset attribution and ownership | Governance | AOG | GOV-01 | | | |
| Detection and response | Evidence packs | Governance | ASPM | GOV-08 | | | |
| Resilience and testing | Gate failure modes and break-glass | Build, Artifact | ASPM, PSS | RES-01, RES-02 | | | |
| Resilience and testing | Attack validation and red teaming | Governance | RED | TEV-02, TEV-03 | | | |
| Resilience and testing | Control efficacy testing | Governance | RED | TEV-04 | | | |

Worked example: [WF-16](../examples/WF-16-coverage-and-sensor-health.md).
