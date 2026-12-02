# WF-11 Zero-day response across the estate

**Controls exercised:** VUL-03, SOC-02, SOC-04, SOC-05, SOC-06, CLD-10, EDGE-03, NET-01, AI-15
**Claims illustrated:** [C-033](../docs/claim-register.md#c-033), [C-034](../docs/claim-register.md#c-034)
**Scenario:** An actively exploited vulnerability is disclosed in a widely used server component.

## Flow

```mermaid
flowchart TB
  ADV["Advisory and exploitation intelligence"] --> Q["Exposure query: SBOM inventory joined to asset graph"]
  Q --> EXP["Affected assets ranked by internet exposure"]
  EXP --> CON["Contain: edge rules, segmentation, intrusion signatures"]
  EXP --> HUNT["Hunt for exploitation"]
  CON --> PATCH["Patch or rebuild per owner"]
  HUNT --> PATCH
  PATCH --> VAL["Validate closure"]
  VAL --> PACK["One evidence pack"]
  PACK --> LEARN["Lessons: new detections and controls"]
```

## Control objective

Find every affected asset within hours, contain exposure, patch, hunt, validate, and learn.

## Applied location

Every stage, coordinated from security operations.

## Trigger

An advisory or a credible exploitation report.

## Inputs

Advisory, indicators of compromise, the SBOM inventory, the asset graph, the external attack surface (CLD-10), and edge and runtime telemetry.

## Authority decision

SOAR runs the zero-day playbook (SOC-05). An incident response lead is accountable.

## Contributors

ASPM (exposure query, VUL-03), TIC, ASM, WAAP (temporary rules, EDGE-03), NGFW (intrusion signatures, NET-01), SIEM (hunt, SOC-04), and every affected service owner.

## Outputs

An affected-asset list with owners, containment actions, patch status per asset, and hunt results.

## Evidence

Advisory, component versions, asset graph, exposure, observed activity, and mitigation status, all in one evidence pack.

## Owner action

Each affected service owner patches or rebuilds within the target window. Illustrative targets: contain within 4 hours and mitigate within 24 hours.

## Exception and failure path

Assets without an SBOM are found through runtime and image inventory. Gaps are recorded as coverage findings (GOV-07). Vendor-supplied software follows supplier contacts (GOV-12).

## Alternative implementation

Manual inventory spreadsheets. This works for small estates but is slow and incomplete at scale ([C-034](../docs/claim-register.md#c-034)).

## Validation

Run the playbook as a tabletop exercise each quarter with a historical vulnerability (AI-15 extends this to AI-specific scenarios), and measure time to complete the affected-asset list. Post-incident review updates controls (SOC-06, [C-033](../docs/claim-register.md#c-033)).
