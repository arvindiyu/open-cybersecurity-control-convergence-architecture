# WF-20 Agent-proposed remediation with approval

**Controls exercised:** DEV-03, CLD-08, GOV-09, AI-12, RES-05
**Claims illustrated:** [C-026](../docs/claim-register.md#c-026), [C-037](../docs/claim-register.md#c-037)
**Scenario:** The remediation agent proposes two changes: a low-risk storage-bucket logging fix, and a high-impact change narrowing a production IAM role.

## Flow

```mermaid
flowchart TB
  RCA["Root-Cause Alert"] --> FI["GRN composes Fix Instruction"]
  FI --> CLS{"Impact class"}
  CLS -->|"low"| AUTO["Auto-apply under approved playbook, with verification"]
  CLS -->|"high"| HUM["Pull request requires owner approval"]
  HUM --> MERGE["Merge and deploy"]
  AUTO --> MON["Monitor for regressions"]
  MERGE --> MON
  MON -->|"harm detected"| RB["Rollback"]
```

## Control objective

Automation speeds up remediation without making unreviewed high-impact changes.

## Applied location

Developer workflow, IaC repositories, and cloud runtime.

## Trigger

A Root-Cause Alert with a matching fix template.

## Inputs

The finding, code or configuration context, the owner, fix templates, and the impact classification.

## Authority decision

AAO enforces the approval gate (AI-12). The owner approves high-impact changes.

## Contributors

GRN (fix generation), CPP (low-risk drift auto-remediation, CLD-08), DWC (in-IDE delivery, DEV-03), ASPM (priority).

## Outputs

An auto-applied low-risk fix, a pull request for the high-impact fix, and verification results.

## Evidence

The Fix Instruction signed by the agent, the approval record, the verification, and a rollback reference.

## Owner action

The owner reviews and merges the IAM change.

## Exception and failure path

A failed verification triggers rollback (RES-05). Agent orchestration at scale is Experimental ([C-037](../docs/claim-register.md#c-037)), so autonomy starts at level 1 ([D-09](../docs/alternative-implementations.md#d-09-agent-autonomy-level)).

## Alternative implementation

Suggestions only (level 0), or broader autonomy after proven efficacy. See [D-09](../docs/alternative-implementations.md#d-09-agent-autonomy-level).

## Validation

Track the merge rate, rollback rate, and regressions of agent changes. Review the approval-gate logs each quarter.
