# WF-03 Build provenance, SBOM and AI-BOM, and deploy gate

**Controls exercised:** CICD-01, CICD-02, CICD-03, CICD-04, CICD-05, CICD-06, CICD-08, AI-02
**Claims illustrated:** [C-002](../docs/claim-register.md#c-002), [C-012](../docs/claim-register.md#c-012), [C-025](../docs/claim-register.md#c-025)
**Scenario:** A release build of the payments service that includes a fine-tuned model reference.

## Flow

```mermaid
flowchart LR
  JOB["Pipeline job starts"] --> SEC["PSS brokers short-lived credential"]
  SEC --> BUILD["Build"]
  BUILD --> PROV["Signed provenance at declared SLSA Build level"]
  BUILD --> BOM["SBOM in SPDX or CycloneDX, plus AI-BOM"]
  PROV --> GATE{"Deploy gate: findings, business risk, exceptions"}
  BOM --> GATE
  GATE -->|"allow"| DEPLOY["Promote artifact"]
  GATE -->|"deny"| OWNER["Route to owner via AOG"]
```

## Control objective

Builds are trustworthy and traceable, and releases are gated on risk.

## Applied location

The CI/CD pipeline.

## Trigger

Job start, then release build completion, then the deploy step.

## Inputs

Build inputs and steps, a secret reference, the dependency manifest, the model registry reference, findings, and the asset risk tier.

## Authority decision

PSS issues the deploy-gate verdict (CICD-08).

## Contributors

CSS (scans and reuse-or-rescan, CICD-02), AGB (AI-BOM content), ASPM (gate policy), AOG (owner lookup).

## Outputs

A short-lived credential (CICD-05). Signed provenance at a declared SLSA Build track level (CICD-03). An SBOM in SPDX or CycloneDX and an AI-BOM listing the model, dataset references, and prompts (CICD-04, AI-02). A gate verdict.

## Evidence

Attestations stored by digest, the broker audit log, and the gate decision record. The workflow drift check result is included (CICD-06).

## Owner action

If the gate denies, the service owner fixes the blocking finding or requests an exception.

## Exception and failure path

Break-glass deploy (RES-02) with after-the-fact review. If the provenance signer is unavailable, the build fails closed for production promotion.

## Alternative implementation

Build-platform-native provenance instead of a sidecar, which is harder for tenants to forge. See [D-07](../docs/alternative-implementations.md#d-07-platform-native-or-sidecar-enforcement).

## Validation

Verify the provenance against the declared level using the SLSA verification guidance ([R-13](../docs/references.md#r-13)). Confirm the SBOM validates against its format schema.
