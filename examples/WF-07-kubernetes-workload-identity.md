# WF-07 Kubernetes service account reaches privileged cloud permissions

**Controls exercised:** CLD-07, CLD-12, IDN-04
**Claims illustrated:** [C-027](../docs/claim-register.md#c-027)
**Scenario:** In the production catalog cluster, a service account is bound to a wildcard cluster role, and its workload identity maps to a cloud role with broad data access.

## Flow

```mermaid
flowchart LR
  MAN["Deployment manifest"] --> SA["Service account"]
  SA --> RB["Role binding: wildcard cluster role"]
  SA --> WI["Workload identity: cloud role"]
  WI --> PERM["Broad data permissions"]
  RB --> TOX{"Toxic combination: exposed workload, broad identity, sensitive data"}
  PERM --> TOX
  TOX --> RCA["Root-Cause Alert to platform and service owners"]
  RCA --> FIX["Scope RBAC per namespace; scope cloud role; redeploy"]
```

## Control objective

Each workload has only the cluster and cloud permissions its service contract requires.

## Applied location

Kubernetes RBAC, workload identity binding, and the cloud IAM role.

## Trigger

A manifest or binding change, plus continuous posture analysis.

## Inputs

Manifests, role bindings, the cloud role trust policy, the cloud audit log, and the effective-permission calculation.

## Authority decision

CPP raises the toxic-combination alert (CLD-07) and the scoping finding (CLD-12).

## Contributors

ITDR (identity anomaly context), CDR (observed API calls), CSS (IaC policy), AOG (owners for both the cluster and the service).

## Outputs

One Root-Cause Alert with two owners: the cloud platform owner for the binding, and the catalog service owner for the workload.

## Evidence

Manifest, service account, role binding, cloud principal, and observed API calls.

## Owner action

Scope RBAC to the namespace and the role to required actions. Redeploy, then validate effective permissions and recent use. Human administrator access to the cluster goes through just-in-time grants (IDN-04).

## Exception and failure path

If a legacy workload cannot use workload identity, use brokered short-lived credentials with rotation (IDN-05).

## Alternative implementation

Cloud providers implement workload identity differently, but the pattern is the same: bind a service account to a short-lived cloud credential ([R-21](../docs/references.md#r-21)).

## Validation

Run an effective-permission query for the service account before and after the change, and confirm that the remaining permissions match observed use.
