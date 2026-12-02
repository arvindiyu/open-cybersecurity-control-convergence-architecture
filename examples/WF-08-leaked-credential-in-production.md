# WF-08 Leaked credential active in production

**Controls exercised:** SCM-05, SCM-07, CLD-09, IDN-05
**Claims illustrated:** [C-028](../docs/claim-register.md#c-028), [C-035](../docs/claim-register.md#c-035)
**Scenario:** A static cloud key for the checkout API was committed, copied to a public fork, and is still active, with unusual API calls from an unfamiliar network.

## Flow

```mermaid
flowchart LR
  S1["Secret scan finding"] --> J["Join on credential fingerprint and cloud principal"]
  S2["Public leak alert"] --> J
  S3["Cloud key use anomaly"] --> J
  S4["Endpoint or workload cloud alert"] --> J
  J --> RCA["Root cause: credential lifecycle failure"]
  RCA --> SOAR["SOAR: revoke and rotate now"]
  RCA --> GRN["GRN: pull request to move to workload identity"]
  SOAR --> EP["One evidence pack"]
  GRN --> EP
```

## Control objective

Exposed credentials are contained quickly, and the lifecycle failure that allowed them is fixed.

## Applied location

Source control, external sources, cloud runtime, and identity.

## Trigger

A leak alert (SCM-05) or a cloud detection (CLD-09), whichever arrives first.

## Inputs

The credential fingerprint (never the value), the non-human identity inventory (SCM-07), the cloud audit log, and the owner from AOG.

## Authority decision

CDR declares the incident. SOAR executes containment. ASPM owns the root-cause record.

## Contributors

TIC (leak source), CSS (repository finding), ITDR (identity anomaly), EDR (host context), AOG (key-owning team).

## Outputs

Revocation, rotation, history purge, and a pull request replacing the static key with workload identity.

## Evidence

Commit, credential fingerprint, cloud principal, and observed API calls, assembled into one evidence pack.

## Owner action

The checkout platform owner confirms rotation, merges the workload identity change, and reviews the API calls for impact.

## Exception and failure path

If rotation would break production, apply a deny policy scoped to the unfamiliar source while rotating. Illustrative target: contain now, fix within 24 hours ([C-035](../docs/claim-register.md#c-035)).

## Alternative implementation

Detection without automated revocation, so a human executes containment. Slower, but lower risk of disruption.

## Validation

Plant a canary credential in a public test location and measure time to detection and time to revocation.
