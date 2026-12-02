# WF-15 Signal normalization and root-cause consolidation

**Controls exercised:** SDL-01, SDL-04, SDL-05, GOV-01, GOV-02, GOV-04, GOV-06, GOV-13, CICD-09, DPR-04
**Claims illustrated:** [C-003](../docs/claim-register.md#c-003), [C-006](../docs/claim-register.md#c-006), [C-007](../docs/claim-register.md#c-007), [C-015](../docs/claim-register.md#c-015), [C-016](../docs/claim-register.md#c-016), [C-017](../docs/claim-register.md#c-017), [C-018](../docs/claim-register.md#c-018), [C-019](../docs/claim-register.md#c-019), [C-036](../docs/claim-register.md#c-036)
**Scenario:** In one week, the payments service receives 15 records about one vulnerable dependency: 12 composition findings from three scanners, 2 container alerts, and 1 edge block event. These counts are illustrative.

## Flow

```mermaid
flowchart LR
  subgraph IN["Ingestion"]
    R1["12 composition findings"]
    R2["2 container alerts"]
    R3["1 edge block event"]
  end
  IN --> N["SDL-01: enforce join keys; reject records missing them"]
  N --> K["AOG stamps asset_id and owner_id"]
  K --> C["SDL-05 and GOV-04: cluster by component and asset"]
  C --> RCA["One Root-Cause Alert"]
  RCA --> RT["GOV-06: route to owner with service-level timer"]
  RT --> OUT["Owner merges one pull request; 15 records close"]
  OUT --> WB["SDL-04: outcome written back to lake"]
```

## Control objective

Change the owner's unit of work from findings to root causes.

## Applied location

Security data lake, asset graph, and posture layer.

## Trigger

Each new normalized record.

## Inputs

Findings and Plane Events carrying join keys and quality fields ([data-contracts.md](../model/data-contracts.md)), plus the asset graph (GOV-01) and the tagging contract (GOV-02).

## Authority decision

SDL accepts or rejects each record (SDL-01). ASPM forms the root cause (GOV-04) and routes it (GOV-06). Both authorities are listed in the published register (GOV-13).

## Contributors

Every emitting role. CSS publishes prioritized findings (CICD-09). AOG resolves ownership.

## Outputs

One Root-Cause Alert with links to all 15 raw records and one owner.

## Evidence

The correlation record, the routing decision, the service-level timer, and the closure verification, all written back to the lake (SDL-04).

## Owner action

The payments service owner merges one dependency upgrade. The security team runs the control; the owner does the fix ([C-015](../docs/claim-register.md#c-015)).

## Exception and failure path

Records that fail join-key resolution go to an "unattributed" queue, which counts against coverage (GOV-03, GOV-07). Orphaned-asset ownership is an open decision ([C-016](../docs/claim-register.md#c-016)). Wrong clusters are split by an analyst, and the split is recorded as a Triage Decision.

## Alternative implementation

Correlation inside a posture platform instead of the lake, or federated query. See [D-03](../docs/alternative-implementations.md#d-03-lake-first-event-bus-or-federated-query) and [D-05](../docs/alternative-implementations.md#d-05-standalone-correlation-or-posture-platform-extension). Access to the lake is least-privilege (DPR-04).

## Validation

Track the ratio of raw records to Root-Cause Alerts per owner per month. Sample clusters for precision.
