# Data Contracts

Lock these schemas before buying or building. Every role that emits or consumes data speaks them. With stable contracts, replacing a product becomes a connector change, not an architecture change ([C-003](../docs/claim-register.md#c-003)). Field types are logical. Pick a serialization (JSON Schema, Protocol Buffers, or a lakehouse table format) per [D-03](../docs/alternative-implementations.md#d-03-lake-first-event-bus-or-federated-query).

## Join keys (required on every record)

These keys make a code finding, a build record, a cloud workload, an edge event, and an owner provably refer to the same subject ([C-019](../docs/claim-register.md#c-019)).

| Key | Meaning | Issued by |
|---|---|---|
| `asset_id` | Stable canonical asset identifier, unchanged across rebuilds | AOG |
| `owner_id` | Resolved accountable owner: a human team, or a non-human identity owner | AOG |
| `control_id` | Control that produced or decided the record (from [controls.md](controls.md)) | Emitting role |
| `applied_at` | Lifecycle stage where the control ran (spine stage name) | Emitting role |
| `observed_at` | Time the condition was observed (not ingestion time) | Emitting role |
| `evidence_ref` | Pointer to the immutable evidence object | SDL |
| `root_cause_id` | Cluster identifier assigned when records share a root cause | ASPM |

Every record also carries **quality fields**: `source_coverage` (the fraction of the asset class that the source can observe), `freshness` (age of the observation), and `confidence` (low, medium, or high, with a method). Runtime and posture signals are observed state, not ground truth ([C-010](../docs/claim-register.md#c-010)).

## Contracts

```mermaid
flowchart LR
  F["Finding"] --> TD["Triage Decision"]
  F --> RCA["Root-Cause Alert"]
  AN["Asset Node"] --> F
  AN --> RCA
  RCA --> FI["Fix Instruction"]
  PE["Plane Event"] --> RCA
  TD --> EP["Evidence Pack"]
  FI --> EP
  PE --> EP
```

### Finding

The unit of risk. Every scanning, detection, and posture role emits findings in this shape.

| Field | Type | Note |
|---|---|---|
| `id` | string (sortable unique ID) | Stable across triage and revisions |
| `type` | enum | `sast`, `sca`, `iac`, `secret`, `container`, `cloud`, `runtime`, `api`, `mobile`, `ai`, `leak`, `asm`, `identity`, `endpoint`, `saas`, `eol` |
| `severity` | enum and score | Critical, high, medium, low, info, plus a numeric score with its scoring system named |
| `location` | object | Repository, reference, path, and line; or account, resource, and region; or host, process, and user |
| `asset_id`, `owner_id`, `control_id`, `applied_at`, `observed_at` | join keys | Required |
| `reachability` | enum, score, and method | `validated-exploitable`, `reachable`, `not-observed-reachable`, `unknown`. Never record "unreachable" as proof of safety ([C-038](../docs/claim-register.md#c-038)) |
| `evidence` | list of references | Snippets, attestation references, telemetry links |
| `status` | enum | `open`, `in-triage`, `verified`, `not-exploitable`, `accepted`, `fixed`, `expired` |
| `source` | object | Engine, version, scan or run ID |
| `quality` | object | `source_coverage`, `freshness`, `confidence` |

### Triage Decision

An append-only record of human or agent decisions on a finding. It drives audit and learning.

| Field | Type | Note |
|---|---|---|
| `id`, `finding_id` | string | |
| `decision` | enum | `verified`, `not-exploitable`, `accepted`, `deferred` |
| `justification` | string | A minimum length is enforced when the decision is not `verified` |
| `decided_by` | object | Principal type (human or agent), principal ID, role |
| `decided_at` | timestamp | |
| `expires_at` | timestamp | Required for `accepted` and `deferred` ([C-030](../docs/claim-register.md#c-030)) |
| `evidence_refs` | list | |

### Fix Instruction

How a remediation agent or posture platform hands a remediation to the workstation or source control role.

| Field | Type | Note |
|---|---|---|
| `id`, `root_cause_id` | string | One fix per root cause, not per finding |
| `patch_proposal` | object | Diff, target paths, justification |
| `target` | object | Repository, branch, pull request policy |
| `verification` | object | Rescan or validation plan after merge |
| `owner_routing` | object | Required approvers and service-level window |
| `impact_class` | enum | `low`, `high`. High requires human approval ([C-026](../docs/claim-register.md#c-026)) |
| `rollback` | object | How to revert |
| `agent_signature` | string | Signed by the producing agent, for provenance |

### Asset Node

The graph node that ties code to runtime to ownership. Every other contract references `asset_id`.

| Field | Type | Note |
|---|---|---|
| `id` | string | Stable canonical ID |
| `type` | enum | `repo`, `service`, `artifact`, `workload`, `cloud-resource`, `api`, `model`, `agent`, `tool-server`, `dataset`, `saas-app`, `endpoint`, `nhi`, `human-team` |
| `owner_human` | string | Resolved from the HR or identity source |
| `owner_nhi` | string | Non-human identity principal, where applicable |
| `business_risk` | enum | `critical`, `regulated`, `standard`, `low` |
| `tags` | map | Enforced tagging contract |
| `relations` | list of edges | `contains`, `builds`, `deploys-to`, `calls`, `reads`, `assumes-identity`, `delegates-to` |
| `quality` | object | Freshness of each relation |

### Plane Event

The event that control points emit for every decision. The security data lake and SIEM consume it.

| Field | Type | Note |
|---|---|---|
| `id` | string | |
| `event_type` | enum | `scan.*`, `pr.*`, `build.*`, `admission.*`, `runtime.*`, `edge.*`, `endpoint.*`, `identity.*`, `ai.*`, `agent.*` |
| `applied_at`, `asset_id`, `control_id`, `observed_at` | join keys | |
| `principal` | object | Human or non-human identity; for agents, include the delegating principal |
| `outcome` | enum | `allow`, `deny`, `alert`, `noop`, `override` |
| `context` | object | Structured payload per event type |

### Root-Cause Alert (added)

The owner-facing unit. It groups many raw signals into one actionable record. The source canvases describe this shape in prose ("one PR, ticket, or response run per root cause"). It is formalized here as a contract ([C-007](../docs/claim-register.md#c-007)).

| Field | Type | Note |
|---|---|---|
| `root_cause_id` | string | |
| `title` | string | Plain-language statement of the condition |
| `raw_signal_refs` | list | Findings and Plane Events that were grouped |
| `root_cause` | string | Why the condition exists (process or design failure, not the symptom) |
| `owner_id` | string | One accountable owner, with optional supporting owners |
| `action` | object | Pull request, ticket, block, isolate, or response run |
| `evidence_chain` | list | Ordered lineage, for example commit to digest to workload to observed event |
| `service_level` | object | Contain-by and fix-by targets (organization-defined; [C-035](../docs/claim-register.md#c-035)) |
| `state` | enum | `ready-for-owner`, `needs-decision`, `monitor`, `in-progress`, `closed` |

### Evidence Pack

A per-release or per-incident audit bundle. Its structure stays stable across frameworks, and a mapping layer translates it per framework.

| Field | Type | Note |
|---|---|---|
| `id` | string | |
| `scope` | object | Application, release or incident, time range |
| `controls_covered` | list | Control IDs |
| `attestations` | list | Provenance, SBOM, AI-BOM, admission decisions |
| `findings_state` | object | Open and closed by severity; time to remediate |
| `exceptions` | list | Active exceptions with expiry |
| `framework_mappings` | list | For example SSDF practices, declared SLSA levels, CSF 2.0 outcomes. These are mappings, not certifications ([C-013](../docs/claim-register.md#c-013)) |
| `custody` | object | Hashes, signer, timestamps ([C-031](../docs/claim-register.md#c-031)) |

Worked examples: [WF-15](../examples/WF-15-signal-consolidation.md) (Root-Cause Alert), [WF-19](../examples/WF-19-release-evidence-pack.md) (Evidence Pack), [WF-20](../examples/WF-20-agent-proposed-remediation.md) (Fix Instruction).
