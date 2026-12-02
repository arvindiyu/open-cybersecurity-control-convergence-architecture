# WF-04 Container image admission and drift

**Controls exercised:** REG-01, REG-02, REG-03, REG-04, REG-05, REG-06
**Claims illustrated:** [C-011](../docs/claim-register.md#c-011), [C-039](../docs/claim-register.md#c-039)
**Scenario:** The inventory service runs a digest built from a stale base image with a reachable critical vulnerability.

## Flow

```mermaid
sequenceDiagram
  participant REG as Registry
  participant AAC as AAC admission policy
  participant API as Kubernetes API server
  participant OWN as Service owner
  REG->>AAC: Push scan finds critical vulnerability in base layer
  AAC->>REG: Quarantine digest from production promotion
  AAC->>OWN: Ticket to owning repository
  OWN->>REG: Rebuild from approved base, new signed and attested digest
  API->>AAC: Deployment update request with new digest
  AAC->>AAC: Verify signature, provenance, SBOM, scan attestation
  AAC-->>API: Admit
  AAC->>AAC: Drift check: running digest matches last attestation
```

## Control objective

Only signed, attested, policy-compliant artifacts run in production.

## Applied location

Registry promotion, and workload create or update at the Kubernetes API server.

## Trigger

Image push, a scheduled rescan, and a deployment create or update request.

## Inputs

Digest, signature, provenance, SBOM and scan attestations, approved base-image catalog, and trust policy.

## Authority decision

AAC admits or denies (REG-01, REG-02) and quarantines (REG-06). A valid signature alone is not enough. Provenance and policy attestations must also verify ([C-039](../docs/claim-register.md#c-039)).

## Contributors

CSS (image scan, REG-03), PSS (provenance and SBOM), CPP (whether the workload is internet-exposed), ASPM (policy).

## Outputs

A quarantine action, a remediation ticket, an admission verdict, and a drift alert if a running digest diverges (REG-05).

## Evidence

The admission decision log, the verification record, and the quarantine audit log, all joined by digest and `asset_id`.

## Owner action

Rebuild from the patched approved base (REG-04), regenerate the SBOM, sign and attest, redeploy, and remove the old digest.

## Exception and failure path

Pods already running are not re-evaluated by admission ([C-011](../docs/claim-register.md#c-011)), so drift detection and CPP runtime findings cover them. If the policy engine is unavailable, the admission webhook's failure policy must be set deliberately and documented (RES-01).

## Alternative implementation

Registry-promotion enforcement only, without cluster admission. See [D-07](../docs/alternative-implementations.md#d-07-platform-native-or-sidecar-enforcement).

## Validation

Attempt to deploy an unsigned digest and a signed digest without provenance. Both must be denied.
