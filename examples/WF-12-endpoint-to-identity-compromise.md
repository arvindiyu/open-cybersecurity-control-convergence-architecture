# WF-12 Endpoint compromise with stolen session

**Controls exercised:** END-01, END-02, END-03, IDN-01, IDN-02, IDN-03, NET-04, MOB-04, SOC-01, SOC-03
**Claims illustrated:** [C-046](../docs/claim-register.md#c-046)
**Scenario:** An engineer's laptop runs an information stealer that evades prevention. Soon after, the engineer's session token is replayed from another location.

## Flow

```mermaid
sequenceDiagram
  participant EDR as EDR
  participant ITDR as ITDR
  participant SIEM as SIEM
  participant SOAR as SOAR
  EDR->>SIEM: Credential-theft behavior on laptop
  ITDR->>SIEM: Token replay from new location
  SIEM->>SOAR: Correlated incident on one user and device
  SOAR->>EDR: Isolate host
  SOAR->>ITDR: Revoke sessions and tokens, force re-authentication
  SOAR->>SOAR: Check access logs for actions taken with the token
```

## Control objective

Contain both the host and the identity together.

## Applied location

Laptop, identity provider, sessions, and the access edge.

## Trigger

An EDR detection (END-02) correlated with an ITDR detection (IDN-02).

## Inputs

Host telemetry, authentication and token telemetry, and device posture (MOB-04 for mobile devices; SASE device signals).

## Authority decision

EDR isolates the host (END-03). ITDR revokes sessions (IDN-03). SIEM correlates (SOC-01). SOAR orchestrates (SOC-03).

## Contributors

EPP (prevention telemetry, END-01), SASE (per-application access, NET-04), TIC (stealer indicators).

## Outputs

An isolated host, revoked sessions, re-authentication with phishing-resistant multi-factor authentication (IDN-01), and a list of actions taken with the stolen token.

## Evidence

Device, process, user, session, and the isolation and revocation actions.

## Owner action

The SOC runs the runbook. The engineer re-enrolls the device. Owners of affected applications review access performed with the token.

## Exception and failure path

Isolating the host without revoking sessions leaves stolen tokens usable ([C-046](../docs/claim-register.md#c-046)). The runbook treats the two steps as one unit.

## Alternative implementation

A single cross-domain detection platform instead of separate EDR and ITDR roles. The two decisions are still recorded separately.

## Validation

Run an adversary-emulation scenario (TEV-04) and measure time from detection to both containment actions.
