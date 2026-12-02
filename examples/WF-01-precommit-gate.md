# WF-01 Pre-commit secret and artifact gate

**Controls exercised:** DEV-01, DEV-02, DEV-04, DEV-05
**Claims illustrated:** [C-004](../docs/claim-register.md#c-004)
**Scenario:** A developer adds a cloud access key to a configuration file in the checkout service and runs `git commit`.

## Flow

```mermaid
sequenceDiagram
  participant D as Developer
  participant DWC as DWC pre-commit hook
  participant SDL as Security data lake
  D->>DWC: git commit
  DWC->>DWC: Local secrets scan and artifact presence check
  DWC-->>D: Blocked: credential pattern in config file, plus training link
  D->>DWC: Removes key, switches to workload identity reference
  DWC-->>D: Pass
  DWC->>SDL: Plane Event scan.precommit with outcome and artifact hashes
```

## Control objective

Stop secrets and changes missing required security artifacts before code leaves the workstation.

## Applied location

Developer workstation: IDE, CLI, and pre-commit hook.

## Trigger

`git commit`.

## Inputs

Staged files. Required artifacts: the intent file, guardrails file, and SBOM or AI-BOM manifest.

## Authority decision

DWC blocks the commit because a high-confidence credential pattern was found.

## Contributors

CSS supplies a rule pack identical to the central scan (DEV-02 parity). ASPM supplies the severity policy.

## Outputs

A block verdict with the file and line. A just-in-time training link (DEV-05).

## Evidence

A Plane Event `scan.precommit` with outcome `deny`, then `allow` after the fix, plus artifact hashes. No secret value is stored ([DPR-02](../model/controls.md#dpr-data-protection-and-privacy-added-family)).

## Owner action

The developer removes the key and replaces it with a workload identity reference. If the developer believes the finding is a false positive, they record a Triage Decision (DEV-04), which syncs to the central platform.

## Exception and failure path

Hooks can be bypassed locally (`--no-verify`). The pull request check (WF-02) is the backstop. If the scanner crashes, the hook fails open with a warning, which is declared under RES-01.

## Alternative implementation

Server-side pull request scanning only, with no local hook. This lowers friction but finds the problem later. See [D-02](../docs/alternative-implementations.md#d-02-centralized-or-federated-enforcement).

## Validation

Commit a canary credential in a test repository. Expect a block locally and a matching finding at the pull request if the hook is bypassed.
