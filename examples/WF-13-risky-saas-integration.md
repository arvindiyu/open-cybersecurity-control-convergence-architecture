# WF-13 Risky SaaS OAuth integration

**Controls exercised:** SAAS-01, SAAS-02, SAAS-03, NET-05, CLD-05, DPR-01, GOV-12
**Claims illustrated:** [C-042](../docs/claim-register.md#c-042), [C-045](../docs/claim-register.md#c-045)
**Scenario:** A user grants a third-party note-taking application broad read access to the document workspace, which holds files classified as regulated.

## Flow

```mermaid
flowchart LR
  G["OAuth grant event"] --> R["CASB risk review: scopes, publisher, data reach"]
  D["Data classification: regulated files in scope"] --> R
  R --> RCA["Root-Cause Alert to workspace owner"]
  RCA --> REV["Revoke grant or approve with reduced scopes"]
  REV --> SUP["Supplier risk record created or updated"]
```

## Control objective

Third-party SaaS integrations get only the data access they need, from vetted suppliers.

## Applied location

SaaS tenant, access edge, and supplier management.

## Trigger

An OAuth grant (SAAS-02), or discovery of an unsanctioned application (SAAS-01).

## Inputs

Grant scopes, publisher reputation, data classification (CLD-05), and data loss prevention verdicts (SAAS-03, DPR-01).

## Authority decision

CASB issues the risk finding and recommends revocation.

## Contributors

ITDR (grant anomalies), SASE (web gateway, NET-05), Privacy and Data Protection, GRC (supplier risk, GOV-12).

## Outputs

A revocation or a reduced-scope approval, and a supplier risk record.

## Evidence

The grant event, scopes, data in reach, the decision, and the supplier record.

## Owner action

The workspace owner revokes the grant or re-approves it with minimal scopes. GRC reviews the supplier.

## Exception and failure path

Business-critical integrations are approved through an exception record with an expiry (GOV-11).

## Alternative implementation

Admin-consent-only policy for all third-party applications. This is stronger but slows adoption.

## Validation

Review the inventory of grants with high-risk scopes monthly and confirm that each has an approval or exception.
