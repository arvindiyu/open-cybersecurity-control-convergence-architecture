# Glossary

## Capability roles

| Term | Meaning |
|---|---|
| AAC | Artifact Admission Controller |
| AAO | AI Agent Orchestrator |
| AGB | AI Governance and BOM Plane |
| AISPM | AI Security Posture Management |
| AOG | Asset and Ownership Graph |
| APIS | API Security Layer |
| ASM | Attack Surface Management |
| ASPM | Application Security Posture Management |
| CASB | Cloud Access Security Broker |
| CDR | Cloud Detection and Response |
| CPP | Cloud Posture Platform |
| CSS | Code Scan-as-a-Service |
| DWC | Developer Workstation Companion |
| EDR | Endpoint Detection and Response |
| EPP | Endpoint Protection Platform |
| GRN | Automated Remediation (the "green" agent) |
| ITDR | Identity Threat Detection and Response |
| MSL | Mobile Security Layer |
| NGFW | Next-Generation Firewall; used here as the Network Security Plane role |
| PSS | Pipeline Security Sidecar |
| RED | Automated Attack Validation (the "red" agent) |
| SASE | Secure Access Service Edge |
| SCP | Source Control Control Plane |
| SDL | Security Data Lake |
| SIEM | Security Information and Event Management |
| SOAR | Security Orchestration, Automation and Response |
| TIC | Threat Intelligence and Code Leak Monitor |
| WAAP | Web Application and API Protection |

## Control families

| Term | Meaning |
|---|---|
| DEV | Developer workstation controls |
| SCM | Source control management controls |
| CICD | Build and pipeline controls |
| REG | Artifact and registry admission controls |
| VUL | Vulnerability and component lifecycle controls |
| CLD | Cloud and Kubernetes controls |
| API | API security controls |
| EDGE | Inline web protection controls |
| MOB | Mobile controls |
| END | Endpoint controls |
| IDN | Identity controls |
| NET | Network and access-edge controls |
| SAAS | SaaS controls |
| DPR | Data protection and privacy controls |
| AI | AI security control plane controls |
| GOV | Governance, ownership, and posture controls |
| SOC | Security operations controls (legacy DRR) |
| DRR | Detection, Response, Recovery (legacy family name in the source) |
| RES | Resilience controls |
| TEV | Testing, evaluation, verification, and validation controls |

## Engineering, cloud, and posture

| Term | Meaning |
|---|---|
| AI | Artificial intelligence |
| AI-BOM | AI bill of materials: models, prompts, fine-tunes, datasets, agent tools |
| API | Application programming interface |
| BOM | Bill of materials |
| CI/CD | Continuous integration and continuous delivery |
| CIEM | Cloud Infrastructure Entitlement Management |
| CLI | Command-line interface |
| CSPM | Cloud Security Posture Management |
| CVE | Common Vulnerabilities and Exposures identifier |
| CWPP | Cloud Workload Protection Platform |
| DAST | Dynamic Application Security Testing |
| DNS | Domain Name System |
| DSPM | Data Security Posture Management |
| HR | Human resources |
| HTTP, HTTPS | Hypertext Transfer Protocol (Secure) |
| IaC | Infrastructure as code |
| IT | Information technology |
| IAM | Identity and access management |
| IDE | Integrated development environment |
| IOC | Indicator of compromise |
| IR | Incident response |
| JIT | Just-in-time (access) |
| K8s | Kubernetes |
| LLM | Large language model |
| MAST | Mobile application security testing |
| MDM | Mobile device management |
| ML-BOM | Machine learning bill of materials (CycloneDX term) |
| MTD | Mobile threat defense |
| NHI | Non-human identity: service accounts, tokens, workload and agent identities |
| OAuth | Open Authorization delegation protocol |
| OS | Operating system |
| PAM | Privileged access management |
| PR | Pull request |
| RBAC | Role-based access control |
| SaaS | Software as a service |
| SAST | Static Application Security Testing |
| SBOM | Software bill of materials (SPDX or CycloneDX) |
| SCA | Software composition analysis |
| SQL | Structured Query Language |
| SSPM | SaaS Security Posture Management |
| SWG | Secure web gateway |
| TLS | Transport Layer Security |
| ULID | Universally unique lexicographically sortable identifier |
| VEX | Vulnerability Exploitability eXchange |
| VPN | Virtual private network |
| ZTNA | Zero Trust Network Access |

## AI, protocols, and governance

| Term | Meaning |
|---|---|
| A2A | Agent2Agent Protocol: agent-to-agent communication and delegation ([R-23](references.md#r-23)) |
| ACP | **Ambiguous; never use bare.** Either Agent Communication Protocol (merged into A2A in 2025, [R-24](references.md#r-24)) or "agent control plane" (an architecture term) |
| AI security control plane | Cross-plane governance, identity, policy, telemetry, and response for AI models, agents, tools, and data. A composite, not a product ([C-024](claim-register.md#c-024)) |
| AI RMF | NIST AI Risk Management Framework ([R-03](references.md#r-03)) |
| AISDLC | AI Secure Development Life Cycle. A shorthand used in this paper, not a standardized term. Maps to SSDF, SP 800-218A, and AI RMF |
| AISVS | OWASP Artificial Intelligence Security Verification Standard ([R-12](references.md#r-12)) |
| ASVS | OWASP Application Security Verification Standard ([R-08](references.md#r-08)) |
| CC BY-SA 4.0 | Creative Commons Attribution-ShareAlike 4.0 International, the license for this repository's content ([LICENSE](../LICENSE)) |
| MIT License | Permissive software license used for this repository's code ([LICENSE-CODE](../LICENSE-CODE)) |
| CSF | NIST Cybersecurity Framework ([R-05](references.md#r-05)) |
| GRC | Governance, risk, and compliance |
| MCP | Model Context Protocol: connects model hosts to servers exposing tools, resources, and prompts ([R-22](references.md#r-22)) |
| NIST | National Institute of Standards and Technology |
| OWASP | Open Worldwide Application Security Project |
| RMF | Risk Management Framework |
| SAMM | OWASP Software Assurance Maturity Model ([R-07](references.md#r-07)) |
| SLSA | Supply-chain Levels for Software Artifacts ([R-13](references.md#r-13)) |
| SPDX | Software Package Data Exchange (ISO/IEC 5962) ([R-14](references.md#r-14)) |
| SSDF | Secure Software Development Framework ([R-01](references.md#r-01)) |
| PO, PS, PW, RV | SSDF practice groups: Prepare the Organization, Protect the Software, Produce Well-Secured Software, Respond to Vulnerabilities |
| TEVV | Testing, evaluation, verification, and validation |

## Operations

| Term | Meaning |
|---|---|
| MTTR | Mean time to remediate |
| RPO | Recovery point objective |
| RTO | Recovery time objective |
| SLA | Service-level agreement |
| SLO | Service-level objective |
| SOC | Security operations center |
