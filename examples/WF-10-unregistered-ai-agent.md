# WF-10 Unregistered AI agent with tool calls

**Controls exercised:** AI-01, AI-03, AI-04, AI-05, AI-06, AI-08, AI-09, AI-10, AI-11, AI-13, AI-14, AI-16, DEV-06, NET-03, DPR-02
**Claims illustrated:** [C-021](../docs/claim-register.md#c-021), [C-022](../docs/claim-register.md#c-022), [C-023](../docs/claim-register.md#c-023), [C-024](../docs/claim-register.md#c-024), [C-043](../docs/claim-register.md#c-043)
**Scenario:** A non-production developer-assistant service calls an external model, connects to an unapproved Model Context Protocol server, and delegates a task to an external agent over Agent2Agent. None of this is in the approved service record.

## Flow

```mermaid
flowchart LR
  B["AI-BOM policy failure in build"] --> J["Join on asset_id and agent identity"]
  T["Tool-call telemetry: unapproved tool server"] --> J
  G["Egress to unsanctioned model endpoint"] --> J
  D["Agent2Agent delegation to unknown peer"] --> J
  J --> RCA["Root cause: AI dependency, agent identity, and destinations not registered"]
  RCA --> REG["Register model and agent identity"]
  RCA --> POL["Apply tool allowlist and delegation limits"]
  RCA --> EG["Constrain egress and sandbox"]
```

## Control objective

AI models, agents, and tools are registered, owned, constrained, and observed.

## Applied location

AI development, the model registry, agent runtime, tool servers, and agent-to-agent links.

## Trigger

An AI-BOM policy failure in the build, or a shadow-AI egress finding (AI-06).

## Inputs

AI-BOM, model registry, tool-call logs, egress logs, the API inventory, and the agent descriptor.

## Authority decision

AISPM owns the runtime finding. AGB owns the policy verdict (AI-04) and the tool allowlist (AI-09).

## Contributors

CPP (AI infrastructure), APIS (AI APIs), EDR (OS-level agent activity), NGFW (egress, NET-03), Identity and Access Management (agent identity), SDL (telemetry, AI-16).

## Outputs

A Root-Cause Alert in state "Needs decision", routed to the developer productivity owner.

## Evidence

Build dependency, agent identity, tool call, destination, and data classification. Prompts and tool payloads are redacted before storage (DPR-02, [C-043](../docs/claim-register.md#c-043)).

## Owner action

Register the model and agent with a non-human identity (AI-08). Allowlist the tool server with per-tool scopes (AI-09). Restrict delegation to authenticated peers (AI-10). Sandbox execution and constrain egress (AI-11). Document data handling.

## Exception and failure path

Gateway guardrails (AI-05) reduce prompt-injection risk but are not relied on alone ([C-021](../docs/claim-register.md#c-021)). If the owner does not decide within the illustrative 14 days, egress is blocked by default.

## Alternative implementation

Distributed policy in each agent framework instead of a central gateway and tool proxy. See [D-06](../docs/alternative-implementations.md#d-06-central-ai-gateway-or-distributed-ai-policy). Coding-assistant tool servers on workstations are governed by DEV-06.

## Validation

Run adversarial tests for prompt injection through tool output and for data exfiltration through tool calls (AI-14), plus evaluation before release (AI-03). Confirm that unapproved tool servers and unknown agent peers are denied. Confirm AISPM inventory matches the registry (AI-01, AI-13).

**Vocabulary note:** this workflow names protocols in full: Model Context Protocol for model-to-tool and Agent2Agent for agent-to-agent. The bare acronym "ACP" is never used ([C-022](../docs/claim-register.md#c-022), [C-023](../docs/claim-register.md#c-023)).
