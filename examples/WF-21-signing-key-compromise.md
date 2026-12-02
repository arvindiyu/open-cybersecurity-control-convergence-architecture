# WF-21 Signing-key compromise recovery

**Controls exercised:** RES-03, CICD-07, CICD-10
**Claims illustrated:** [C-047](../docs/claim-register.md#c-047)
**Scenario:** Build-farm anomaly detection shows a runner reading signing material outside a signing step.

## Flow

```mermaid
flowchart LR
  AN["CICD-07 runner anomaly"] --> KS["CICD-10 pipeline kill switch"]
  KS --> REV["Revoke key; update trust policy"]
  REV --> ID["Identify artifacts signed during exposure window"]
  ID --> RS["Rebuild, re-sign, re-attest"]
  RS --> ADM["Admission rejects artifacts signed by the old key"]
  ADM --> PACK["Incident evidence pack"]
```

## Control objective

Recover trust in artifacts after signing material is exposed.

## Applied location

Build farm, signing service, registries, and admission.

## Trigger

A runner anomaly (CICD-07), or a confirmed key exposure.

## Inputs

The key inventory, the signing log, the artifact list by key and time window, and admission trust policy.

## Authority decision

PSS pauses pipelines (CICD-10) and runs the recovery playbook (RES-03).

## Contributors

AAC (trust policy update), SOAR (incident), CDR and EDR (runner forensics).

## Outputs

A revoked key, updated trust policy, and re-signed and re-attested artifacts.

## Evidence

The revocation record, the affected artifact list, and the re-attestation records.

## Owner action

Service owners redeploy re-signed artifacts if they are not redeployed automatically.

## Exception and failure path

Keyless or short-lived signing reduces the exposure window but still requires a trust-policy and transparency-log review ([R-17](../docs/references.md#r-17)).

## Alternative implementation

Hardware-backed signing keys with signing isolated from build runners. This lowers the likelihood but does not remove the need for a recovery path.

## Validation

Rehearse a key rotation once a year and measure the time to the last re-attested production artifact.
