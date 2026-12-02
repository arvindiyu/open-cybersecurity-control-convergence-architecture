# WF-18 Exception and break-glass lifecycle

**Controls exercised:** GOV-11, RES-01, RES-02
**Claims illustrated:** [C-029](../docs/claim-register.md#c-029), [C-030](../docs/claim-register.md#c-030)
**Scenario:** A critical revenue fix must ship during an incident, but the deploy gate blocks it on an unrelated high-severity finding.

## Flow

```mermaid
stateDiagram-v2
  [*] --> Requested
  Requested --> Approved: owner and security approve with compensating control and expiry
  Requested --> Rejected
  Approved --> Active
  Active --> Expired: expiry reached
  Active --> Closed: finding fixed
  Expired --> Requested: renewal requires new approval
  Closed --> [*]
  Rejected --> [*]
```

## Control objective

Exceptions are explicit, time-bound, and compensated. Break-glass actions are reviewed.

## Applied location

Deploy gate, pull request gate, and admission.

## Trigger

A blocked change during an emergency, or a planned exception request.

## Inputs

The finding, the business rationale, the compensating control, and the requested expiry.

## Authority decision

ASPM records the exception (GOV-11). The accountable owner approves, with security sign-off above the risk threshold. PSS executes the break-glass deploy (RES-02).

## Contributors

GRC (policy), SOC (monitors the compensating control).

## Outputs

An exception record with an expiry. A break-glass Plane Event with outcome `override`.

## Evidence

The approval chain, the compensating control, the expiry, and the after-the-fact review outcome.

## Owner action

The owner fixes the finding before expiry or renews with new approval.

## Exception and failure path

Each gate's failure mode is published in advance (RES-01), so an outage does not force ad hoc exceptions ([C-029](../docs/claim-register.md#c-029)).

## Alternative implementation

Permanent risk acceptance without an expiry. This is not recommended ([C-030](../docs/claim-register.md#c-030)).

## Validation

No active exception lacks an expiry. Every break-glass event has a completed review within the set window.
