# WF-17 End-of-life software retirement

**Controls exercised:** VUL-02, REG-07
**Claims illustrated:** [C-040](../docs/claim-register.md#c-040)
**Scenario:** A language runtime used by 22 services and a virtual machine base image used by 9 hosts reach end of support next quarter. These counts are illustrative.

## Flow

```mermaid
flowchart LR
  LC["Lifecycle data: end-of-support dates"] --> M["Match against SBOM and image inventory"]
  M --> L["Affected assets with owners"]
  L --> PLAN["Retirement plan per owner with due date"]
  PLAN --> TRACK["Tracked like vulnerabilities, with service levels"]
  TRACK --> X["Exception with compensating controls if the date slips"]
```

## Control objective

No production software runs past end of support without an approved plan.

## Applied location

Governance layer, using build and image inventories.

## Trigger

Lifecycle data shows an end-of-support date within the planning window.

## Inputs

SBOM inventory, the virtual machine image inventory (REG-07), and lifecycle data.

## Authority decision

ASPM raises end-of-life findings with due dates (VUL-02).

## Contributors

AOG (owners), Platform Engineering (approved replacement runtimes and images).

## Outputs

One retirement plan per owner, not one finding per host.

## Evidence

The plan, its progress, and exceptions.

## Owner action

Each service owner upgrades the runtime or migrates hosts before the date.

## Exception and failure path

When a date slips, an exception records the compensating controls, for example isolation (NET-02) or extended support (GOV-11).

## Alternative implementation

Wait for vulnerabilities to be published against the unsupported version. This is reactive, because vulnerabilities in unsupported software may never be patched ([C-040](../docs/claim-register.md#c-040)).

## Validation

Monthly report of assets running software within 90 days of end of support, each with a plan.
