# WF-16 Coverage and sensor-health degradation

**Controls exercised:** GOV-03, GOV-07, GOV-14, END-04, SDL-03, RES-04, TEV-04
**Claims illustrated:** [C-010](../docs/claim-register.md#c-010), [C-014](../docs/claim-register.md#c-014), [C-041](../docs/claim-register.md#c-041)
**Scenario:** After a platform upgrade, the cloud posture connector for two accounts stops returning data, and a set of new servers is deployed without endpoint sensors. No alerts fire, because no data arrives.

## Flow

```mermaid
flowchart LR
  INV["Asset inventory from graph"] --> CMP{"Compare with sources reporting"}
  SRC["Per-source ingestion metrics"] --> CMP
  CMP -->|"stale connector"| A1["SDL-03 freshness alert"]
  CMP -->|"hosts without sensor"| A2["END-04 coverage gap"]
  CMP -->|"assets without owner"| A3["GOV-03 orphan finding"]
  A1 --> OWN["Route to operating owner of the control"]
  A2 --> OWN
  A3 --> OWN
  OWN --> SC["GOV-14 scorecard shows coverage per stage"]
```

## Control objective

Detect silent loss of coverage as quickly as a detection.

## Applied location

Governance layer, reading the inventory and ingestion metrics.

## Trigger

A freshness objective breached (SDL-03) or an inventory mismatch.

## Inputs

The asset graph, sensor heartbeats, and per-source ingestion counts.

## Authority decision

SDL raises freshness alerts. EDR raises sensor-coverage gaps. ASPM publishes coverage (GOV-07).

## Contributors

AOG (inventory), every connector owner.

## Outputs

Alerts routed to the operating owner of the affected control, not to asset owners.

## Evidence

Coverage snapshots per period, plus records of when each gap opened and closed.

## Owner action

Cloud Security repairs the connector. Endpoint Engineering deploys sensors.

## Exception and failure path

When one platform serves several roles, its outage removes several kinds of coverage at once ([C-014](../docs/claim-register.md#c-014)). Degraded-mode plans (RES-04) state which compensating telemetry to use.

## Alternative implementation

Coverage reviews in a periodic audit instead of continuous telemetry. Cheaper, but gaps persist for months.

## Validation

Disable a test connector and confirm the freshness alert fires within its objective. Score maturity with [model/maturity.md](../model/maturity.md). Confirm with adversary emulation that detections fire on covered hosts (TEV-04).
