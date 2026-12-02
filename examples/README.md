# Worked Control Workflows

Each workflow shows controls operating end to end, using a fixed template:

> Control objective → Applied location → Trigger → Inputs → Authority decision → Contributors → Outputs → Evidence → Owner action → Exception and failure path → Alternative implementation → Validation

Every workflow includes a diagram, lists the controls it exercises, and lists the claims it illustrates. Asset names, counts, and service-level targets are illustrative ([C-035](../docs/claim-register.md#c-035), [C-036](../docs/claim-register.md#c-036)).

| ID | Workflow | Stage | Main controls |
|---|---|---|---|
| [WF-01](WF-01-precommit-gate.md) | Pre-commit secret and artifact gate | Developer | DEV-01, DEV-02, DEV-04, DEV-05 |
| [WF-02](WF-02-pull-request-policy-gate.md) | Pull request policy gate and finding lifecycle | Source | SCM-01..04, SCM-06, AI-07 |
| [WF-03](WF-03-build-provenance-and-deploy-gate.md) | Build provenance, SBOM and AI-BOM, deploy gate | Build | CICD-01..06, CICD-08, AI-02 |
| [WF-04](WF-04-container-image-admission.md) | Container image admission and drift | Artifact | REG-01..06 |
| [WF-05](WF-05-reachable-vulnerable-component.md) | Reachable vulnerable component | Cross-cutting | VUL-01, VUL-04, CLD-06, GOV-05, GOV-16 |
| [WF-06](WF-06-shared-iac-module-privilege.md) | Shared IaC module grants excessive access | Cloud | CLD-01, CLD-02, CLD-04, CLD-11 |
| [WF-07](WF-07-kubernetes-workload-identity.md) | Kubernetes service account reaches privileged cloud permissions | Cloud and identity | CLD-07, CLD-12, IDN-04 |
| [WF-08](WF-08-leaked-credential-in-production.md) | Leaked credential active in production | Source to runtime | SCM-05, SCM-07, CLD-09, IDN-05 |
| [WF-09](WF-09-internet-reachable-injection.md) | Internet-reachable SQL injection chain | Edge and API | API-01..04, EDGE-01, EDGE-02, EDGE-04, CLD-03, NET-02, TEV-01..03 |
| [WF-10](WF-10-unregistered-ai-agent.md) | Unregistered AI agent with tool calls | AI systems | AI-01, AI-03..06, AI-08..11, AI-13, AI-14, AI-16, DEV-06, NET-03, DPR-02 |
| [WF-11](WF-11-zero-day-response.md) | Zero-day response across the estate | Security operations | VUL-03, SOC-02, SOC-04..06, CLD-10, EDGE-03, NET-01, AI-15 |
| [WF-12](WF-12-endpoint-to-identity-compromise.md) | Endpoint compromise with stolen session | Endpoint and identity | END-01..03, IDN-01..03, NET-04, MOB-04, SOC-01, SOC-03 |
| [WF-13](WF-13-risky-saas-integration.md) | Risky SaaS OAuth integration | SaaS | SAAS-01..03, NET-05, CLD-05, DPR-01, GOV-12 |
| [WF-14](WF-14-mobile-app-release.md) | Mobile app release | Developer to endpoint | MOB-01..03, MOB-05 |
| [WF-15](WF-15-signal-consolidation.md) | Signal normalization and root-cause consolidation | Governance | SDL-01, SDL-04, SDL-05, GOV-01, GOV-02, GOV-04, GOV-06, GOV-13, CICD-09, DPR-04 |
| [WF-16](WF-16-coverage-and-sensor-health.md) | Coverage and sensor-health degradation | Governance | GOV-03, GOV-07, GOV-14, END-04, SDL-03, RES-04, TEV-04 |
| [WF-17](WF-17-end-of-life-software.md) | End-of-life software retirement | Cross-cutting | VUL-02, REG-07 |
| [WF-18](WF-18-exception-lifecycle.md) | Exception and break-glass lifecycle | Governance | GOV-11, RES-01, RES-02 |
| [WF-19](WF-19-release-evidence-pack.md) | Release evidence pack | Governance | GOV-08, GOV-10, GOV-15, SDL-02, DPR-03 |
| [WF-20](WF-20-agent-proposed-remediation.md) | Agent-proposed remediation with approval | Governance | DEV-03, CLD-08, GOV-09, AI-12, RES-05 |
| [WF-21](WF-21-signing-key-compromise.md) | Signing-key compromise recovery | Build and artifact | RES-03, CICD-07, CICD-10 |
