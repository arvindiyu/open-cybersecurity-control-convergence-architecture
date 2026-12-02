# WF-06 Shared IaC module grants excessive production access

**Controls exercised:** CLD-01, CLD-02, CLD-04, CLD-11
**Claims illustrated:** [C-001](../docs/claim-register.md#c-001), [C-008](../docs/claim-register.md#c-008)
**Scenario:** A shared IAM module creates the same over-privileged production role in 38 consuming services (an illustrative count). Entitlement analysis raises one finding per service.

## Flow

```mermaid
flowchart TB
  M["Shared IAM module"] --> S1["Service 1 role"]
  M --> S2["Service 2 role"]
  M --> SN["... Service 38 role"]
  S1 --> E["38 entitlement findings"]
  S2 --> E
  SN --> E
  E --> RC["Root cause: module grants unused actions"]
  RC --> PR["One pull request to module, owner: platform team"]
  PR --> RD["Consumers redeploy; findings close"]
```

## Control objective

Cloud entitlements stay least-privilege, fixed at the source rather than per instance.

## Applied location

IaC module repository and cloud accounts.

## Trigger

Continuous entitlement analysis (CLD-02).

## Inputs

Role definitions, last-use telemetry, the IaC module lineage from AOG, and the data-access path.

## Authority decision

CPP raises the entitlement findings. ASPM clusters them by module lineage, and the Root-Cause Alert goes to the module owner.

## Contributors

CSS (IaC policy at pull request, CLD-01), AOG (module-to-service lineage), CDR (observed use).

## Outputs

One Root-Cause Alert and one pull request removing unused actions.

## Evidence

Module commit, role instances, data path, and last-use telemetry.

## Owner action

The module owner merges the pull request. Consuming services pick up the change on their next deploy, and their findings close.

## Exception and failure path

Consumers pinned to old module versions stay open and are routed to their own owners. An organization guardrail (CLD-11) can deny the riskiest actions in the meantime.

## Alternative implementation

Per-service remediation with no module lineage. This is simpler but multiplies effort ([C-008](../docs/claim-register.md#c-008)).

## Validation

After the merge, confirm the number of open entitlement findings with this root cause falls to the number of pinned consumers.
