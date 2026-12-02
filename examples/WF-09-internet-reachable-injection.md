# WF-09 Internet-reachable SQL injection chain

**Controls exercised:** API-01, API-02, API-03, API-04, EDGE-01, EDGE-02, EDGE-04, CLD-03, NET-02, TEV-01, TEV-02, TEV-03
**Claims illustrated:** [C-004](../docs/claim-register.md#c-004), [C-005](../docs/claim-register.md#c-005), [C-009](../docs/claim-register.md#c-009), [C-020](../docs/claim-register.md#c-020)
**Scenario:** A legacy order service exposes a public API with an unparameterized query. The web edge blocks injection attempts, the API layer sees anomalous calls, and a host sensor sees an unusual database process.

## Flow

```mermaid
flowchart LR
  W["WAAP blocks payload"] --> J["Join on asset_id"]
  A["APIS behavioral anomaly"] --> J
  C["CSS static finding"] --> J
  X["CPP exposure: public route to workload to database"] --> J
  E["EDR database process anomaly"] --> J
  J --> RCA["Root cause: unparameterized query reachable from edge"]
  RCA --> FIX["Pull request: parameterize query"]
  RCA --> VP["Edge rule kept with expiry, linked to fix"]
  FIX --> VAL["RED validates path closed after deploy"]
```

## Control objective

Block malicious requests now and remove the vulnerability durably.

## Applied location

Web edge, API gateway, application code, and runtime.

## Trigger

An edge block event (EDGE-01) correlated with an API anomaly (API-04).

## Inputs

Request logs, API inventory (API-01), static finding, exposure path, and host process events.

## Authority decision

WAAP decides on each request. APIS is the API system of record. ASPM owns the root-cause record. Each has one authority ([C-004](../docs/claim-register.md#c-004)).

## Contributors

CSS, CPP, EDR, SIEM, RED, and NGFW for segmentation between the service and the database (CLD-03, NET-02).

## Outputs

One Root-Cause Alert, one code-fix pull request, and an edge rule carrying an expiry and the fix link (EDGE-04).

## Evidence

Code location, public route, workload, database relationship, and blocked requests.

## Owner action

The order-service owner parameterizes the query. AppSec reviews. After deploy, RED retests the path (TEV-02).

## Exception and failure path

If the fix slips, the edge rule is extended by an exception record (GOV-11), not silently. A RED result of "not exploitable" demotes the record but does not close it ([C-009](../docs/claim-register.md#c-009)).

## Alternative implementation

API protection in the gateway or service mesh instead of a dedicated layer. See [D-07](../docs/alternative-implementations.md#d-07-platform-native-or-sidecar-enforcement).

## Validation

Dynamic testing (TEV-01) and specification-driven API tests (API-03) pass after the fix. Periodic penetration testing (TEV-03) samples similar legacy endpoints. The edge rule's expiry date is tracked.
