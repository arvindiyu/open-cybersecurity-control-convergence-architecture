# Source Crosswalk

This repository synthesizes three internal working canvases. The canvases themselves stay outside the repository. They contain organization-specific current state and product names, which were removed under the neutrality rules below.

## Sources

| ID | Source | What it contributed |
|---|---|---|
| Source A | Control blueprint canvas: reference architecture, capability roles, control authority map, control catalog, data contracts, maturity ladder, signal consolidation funnel, whiteboard tiers and prompts | 27 roles, 65 controls, the authority register, 6 contracts, a maturity ladder for 16 roles plus a combined detection-and-response row, before-and-after consolidation examples, decision prompts |
| Source B | AppSec control map canvas: lifecycle spine of six planes with preventive, detective, and responsive controls per plane; four-pane posture platform model; capability matrix across nine domains; forward posture | Plane-level controls, four-pane model (AI development lifecycle, AI code risk, supply chain, risk posture), roughly 55 capability rows, forward-posture verbs |
| Source C | One-page enterprise control map: lifecycle control map, architecture diagram, consolidated alerts, glossary | Ten lifecycle layers with applied location, authority, lake signal, and owner action; the two-way lake-to-graph-and-posture loop; the AI security control plane rail; eight consolidated alert patterns; join keys; glossary |

## Mapping

| Source element | Destination in this repository | Treatment |
|---|---|---|
| A: roles (27) | [model/roles.md](../model/roles.md) | Neutralized. One accountable operating owner selected per role. SDL role added ([C-017](claim-register.md#c-017)) |
| A: control catalog (65) | [model/controls.md](../model/controls.md) | All IDs kept. DRR renamed SOC. Accuracy corrections marked "(corrected)". 67 additions marked "(added)" |
| A: authority map (27 decision points) | [WHITEPAPER.md section 6](../WHITEPAPER.md#6-control-authority-model) | Neutralized. SDL row added |
| A: data contracts (6) | [model/data-contracts.md](../model/data-contracts.md) | Join keys and quality fields added. Root-Cause Alert contract added. Reachability enum corrected |
| A: maturity ladder | [model/maturity.md](../model/maturity.md) | DRR split into SIEM and SOAR. Missing roles added |
| A: consolidation funnel and before-and-after rows | [WHITEPAPER.md section 11](../WHITEPAPER.md#11-signal-consolidation), [examples/](../examples/README.md) | Volumes labeled illustrative. Product names removed |
| A: whiteboard tiers and prompts | [WHITEPAPER.md sections 16 and 18](../WHITEPAPER.md#16-implementation-one-possible-path) | Labeled as judgment ([C-037](claim-register.md#c-037)) |
| A: organization current-state slide | Not carried | Organization-specific. Replaced by the blank [capability coverage template](../model/capability-coverage.md) |
| B: plane controls | [model/controls.md](../model/controls.md) | Merged into families. Unique items added (pipeline kill switch CICD-10, organization guardrails CLD-11, business-risk overlay GOV-16, executive scorecards GOV-14) |
| B: four-pane posture model | [WHITEPAPER.md section 12](../WHITEPAPER.md#12-ai-security-control-plane-and-aisdlc), ASPM and AGB roles | Pane content distributed to roles and controls. The pane names describe one possible product shape, not roles |
| B: capability matrix | [model/capability-coverage.md](../model/capability-coverage.md) | Status values removed. Rows kept and extended |
| B: "SBOM (OWASP ASVS)" | CICD-04 | Corrected ([C-012](claim-register.md#c-012)) |
| B: "~2k concurrent pods", "100+ connectors" | Claim register only | Labeled illustrative ([C-036](claim-register.md#c-036)) |
| C: lifecycle control map | [WHITEPAPER.md section 5](../WHITEPAPER.md#5-lifecycle-spine-where-controls-live) | "Current tool" column removed. Authority column neutralized |
| C: architecture diagram | [diagrams/01-reference-architecture.mmd](../diagrams/01-reference-architecture.mmd) | Redrawn in Mermaid. Two-way lake loop kept without product names |
| C: consolidated alerts (8) | [WHITEPAPER.md section 11](../WHITEPAPER.md#11-signal-consolidation), WF-04 through WF-11 | Asset names generalized. Service levels labeled illustrative |
| C: MCP paired with the ambiguous acronym "ACP" | AI-09, AI-10, glossary | Disambiguated ([C-023](claim-register.md#c-023)) |
| C: provider-specific Kubernetes identity example | [WF-07](../examples/WF-07-kubernetes-workload-identity.md) | Generalized to workload identity; provider implementations cited in [R-21](references.md#r-21) |
| C: glossary | [docs/glossary.md](glossary.md) | Extended. Provider-specific acronyms removed |

## Neutrality rules applied

1. No organization names and no product or vendor names in the body. Cloud provider names appear only in [references.md](references.md), as evidence that a pattern exists across providers.
2. "Current tool" and coverage-status columns were removed.
3. Product-specific capability names were replaced by role names. For example, a named code-security platform became CSS, SCP, and DWC; a named posture platform became CPP, CDR, and AISPM; a named web firewall became WAAP.
4. Example asset names were generalized, for example "checkout service" and "shared IAM module".

[validate_whitepaper.py](../scripts/validate_whitepaper.py) enforces these rules.
