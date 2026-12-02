# WF-05 Reachable vulnerable component

**Controls exercised:** VUL-01, VUL-04, CLD-06, GOV-05, GOV-16
**Claims illustrated:** [C-038](../docs/claim-register.md#c-038)
**Scenario:** A transitive logging component with a critical vulnerability appears in three scanners' output for the payments API. Runtime context shows the vulnerable code path is loaded in a service handling payment data.

## Flow

```mermaid
flowchart LR
  F1["Scanner 1 finding"] --> J["Join on asset_id and component"]
  F2["Scanner 2 finding"] --> J
  F3["Container scan finding"] --> J
  J --> R["One risk record"]
  CTX["Runtime context: path loaded, internet-exposed"] --> R
  BR["Business risk: regulated data"] --> R
  R --> P["Priority with rationale"]
  P --> FIX["One dependency upgrade pull request"]
  R -.->|"other services: not observed reachable"| DEM["Demoted, kept for drift"]
```

## Control objective

One record per vulnerable component per asset, prioritized by reachability, exposure, and business risk.

## Applied location

Governance layer, using build and runtime signals.

## Trigger

A new composition-analysis finding.

## Inputs

Findings from several scanners, SBOM lineage, runtime reachability with stated confidence (CLD-06), and the business-risk tier (GOV-16).

## Authority decision

ASPM sets the priority with a written rationale (GOV-05).

## Contributors

CSS, CPP (reachability), RED (optional validation), AOG (owner).

## Outputs

One unified risk record (VUL-01) and one Root-Cause Alert routed to the payments service owner.

## Evidence

Lockfile, SBOM component, observed call path, artifact digest, and data relationship.

## Owner action

Upgrade or replace the direct dependency, rebuild and attest, then confirm the path is closed after deploy.

## Exception and failure path

For services where the path was not observed, the record is demoted, not closed ([C-038](../docs/claim-register.md#c-038)). If the team asserts "not affected", it records an exploitability statement with evidence and an expiry (VUL-04).

## Alternative implementation

Dedicated vulnerability management feeding ASPM read-only. See [D-05](../docs/alternative-implementations.md#d-05-standalone-correlation-or-posture-platform-extension).

## Validation

Count distinct records before and after the join for the same component. Confirm that the demoted records still exist.
