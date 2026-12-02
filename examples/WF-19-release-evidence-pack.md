# WF-19 Release evidence pack

**Controls exercised:** GOV-08, GOV-10, GOV-15, SDL-02, DPR-03
**Claims illustrated:** [C-013](../docs/claim-register.md#c-013), [C-031](../docs/claim-register.md#c-031), [C-032](../docs/claim-register.md#c-032)
**Scenario:** An auditor asks for evidence of secure development for release 4.2 of the payments service.

## Flow

```mermaid
flowchart LR
  E1["Provenance and SBOM attestations"] --> PACK["Evidence Pack"]
  E2["Gate and admission decisions"] --> PACK
  E3["Findings state and exceptions"] --> PACK
  E4["Triage Decisions"] --> PACK
  PACK --> MAP["Mappings: SSDF practices, declared SLSA level, CSF 2.0 outcomes"]
  MAP --> AUD["Independent assurance"]
```

## Control objective

Audit evidence is assembled from normal operation, with chain of custody.

## Applied location

Governance layer and the evidence store.

## Trigger

A release, or an audit request.

## Inputs

Attestations, decisions, findings state, and exceptions stored immutably (SDL-02).

## Authority decision

ASPM assembles and signs the pack (GOV-08).

## Contributors

PSS, AAC, CPP, SIEM, AOG (scope resolution).

## Outputs

A signed Evidence Pack with framework mappings (GOV-10).

## Evidence

The pack itself, with hashes, signer, and timestamps. Retention follows the data class (DPR-03).

## Owner action

None for the service owner if controls ran normally. That is the point ([C-031](../docs/claim-register.md#c-031)).

## Exception and failure path

Gaps such as a missing attestation appear in the pack as gaps, not omissions. The mapping states a declared SLSA Build level, for example "Build L2", and never "SLSA compliant" ([C-013](../docs/claim-register.md#c-013)). Control functions are mapped to CSF 2.0 Functions approximately ([C-032](../docs/claim-register.md#c-032)).

## Alternative implementation

Manual evidence collection per audit. Slow, and evidence quality varies.

## Validation

An independent reviewer samples packs each quarter (GOV-15) and verifies hashes against the evidence store.
