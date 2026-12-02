# WF-02 Pull request policy gate and finding lifecycle

**Controls exercised:** SCM-01, SCM-02, SCM-03, SCM-04, SCM-06, AI-07
**Claims illustrated:** [C-004](../docs/claim-register.md#c-004), [C-048](../docs/claim-register.md#c-048)
**Scenario:** A pull request to the order service introduces a high-severity injection finding. Later, the repository is archived.

## Flow

```mermaid
flowchart LR
  PR["Pull request opened"] --> SCP["SCP receives webhook"]
  SCP --> CSS["CSS runs scan suite"]
  CSS --> POL{"Severity policy and asset risk"}
  POL -->|"violation"| BLOCK["Blocking check with annotation"]
  POL -->|"pass"| MERGE["Mergeable"]
  ARCH["Repository archived"] --> LIFE["SCP updates finding lifecycle"]
  BLOCK --> EV[("Plane Event pr.check")]
  LIFE --> EV
```

## Control objective

Every repository is covered, and changes that violate policy do not merge.

## Applied location

Source control webhooks, pull request checks, and repository settings.

## Trigger

Pull request opened or synchronized. Repository archived, renamed, or transferred.

## Inputs

Commit reference, repository metadata, severity policy, and the asset's business-risk tier from AOG.

## Authority decision

SCP sets the pull request check to blocking (SCM-06). ASPM supplies the policy but does not decide.

## Contributors

CSS (scan engines), ASPM (policy), RED (optional reachability annotation), AGB (AI-BOM check), and AI-07 (optional change-impact note, Experimental).

## Outputs

A blocking check with an inline annotation and a link to the full report. When the repository is archived, its findings move to `expired` with the reason recorded (SCM-03).

## Evidence

Plane Events `pr.check` and `scm.repo.archived`, plus a settings audit for branch protection and code-ownership rules (SCM-02).

## Owner action

The developer parameterizes the query and pushes again. The check passes.

## Exception and failure path

A time-bound exception through GOV-11 ([WF-18](WF-18-exception-lifecycle.md)) lets the change merge with a compensating control. If the scan service is unavailable, the check is fail-closed for critical-tier assets and fail-open with alerting for the rest (RES-01).

## Alternative implementation

Per-repository opt-in integration (maturity level 1). It is quicker to start but leaves unmeasured gaps.

## Validation

Measure webhook coverage across all repositories (SCM-01). Run a seeded vulnerable pull request and confirm the block. Archive a test repository and confirm the lifecycle update.
