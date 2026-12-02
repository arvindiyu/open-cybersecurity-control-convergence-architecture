# Validation Checklist

This checklist records the completeness, thoroughness, and accuracy review for version 0.1.0. Items marked **auto** are enforced by [validate_whitepaper.py](../scripts/validate_whitepaper.py). Items marked **review** were checked by hand.

## Completeness

| Check | Method | Result |
|---|---|---|
| Every source role is present (27) | review against Source A | Pass. 27 carried, plus SDL added |
| Every source control ID is present (65) | review against Source A | Pass. All IDs kept; DRR-01..03 map to SOC-01..03 |
| Every source authority row is present | review against Source A | Pass, in [WHITEPAPER.md section 6](../WHITEPAPER.md#6-control-authority-model) |
| Every source contract is present (6) | review against Source A | Pass. Root-Cause Alert added |
| Every source capability-matrix row is present | review against Source B | Pass, in [capability-coverage.md](../model/capability-coverage.md) |
| Every source consolidated alert is present (8) | review against Source C | Pass, in section 11 and WF-04 to WF-11 |
| Every source glossary term is defined or deliberately replaced | review against Source C | Pass. Provider-specific terms removed |
| Every role has a maturity ladder | review | Pass. 28 roles |
| Every role with an authority has controls | review | Pass after gap closure. Endpoint, identity, network, SaaS, and edge controls were added because their roles had none |
| Every control has a worked example that lists it | auto | Pass |
| Every claim has a worked example | auto | Pass |
| Every major whitepaper section has assumptions and alternatives where architectural choices exist | review | Pass |
| Every control family has assumptions, alternatives, and claims | auto | Pass |

### Domains added by the completeness review

Each of these was absent or under-specified in the sources:

- governance (exceptions, supplier risk, independent assurance)
- non-human identity lifecycle and agent delegation
- just-in-time privileged access
- agent trust boundaries, sandboxing, and egress
- data protection for security telemetry (redaction, retention, residency, lake access)
- evidence quality (chain of custody, freshness)
- testing (dynamic application testing, API abuse, adversarial AI testing, control efficacy)
- resilience (failure modes, break-glass, key compromise, tooling recovery)
- end-of-life software
- coverage and sensor health

## Accuracy corrections applied

| Source statement | Correction | Claim |
|---|---|---|
| "SBOM (OWASP ASVS)" | SBOM in SPDX or CycloneDX; ASVS is a verification standard | [C-012](claim-register.md#c-012) |
| "SSDF / SLSA compliance" and "maturity scoring" | Separate SSDF practice mapping and declared SLSA track level | [C-013](claim-register.md#c-013) |
| Posture platform as "runtime source of truth" | Observed state with coverage, freshness, and confidence | [C-010](claim-register.md#c-010) |
| Admission trigger "image pull (prod)" | Registry promotion and API-server create or update | [C-011](claim-register.md#c-011) |
| Attack validation "separates exploitable from non-exploitable" | Shows exploitability under tested conditions; cannot prove non-exploitability | [C-009](claim-register.md#c-009) |
| "Prompt-injection guardrails" as a preventive control | Defense in depth only | [C-021](claim-register.md#c-021) |
| MCP paired with the ambiguous acronym "ACP" | Model Context Protocol and Agent2Agent named in full; bare ACP never used | [C-023](claim-register.md#c-023) |
| Scale figures and service levels | Labeled illustrative | [C-035](claim-register.md#c-035), [C-036](claim-register.md#c-036) |
| "One authority per stage" as a rule | Design recommendation with a documented exception | [C-004](claim-register.md#c-004) |
| Reachability enum "unreachable" | "not-observed-reachable" | [C-038](claim-register.md#c-038) |
| Prevent, Detect, Respond presented alongside CSF | Distinguished from the CSF 2.0 Functions, with an approximate mapping | [C-032](claim-register.md#c-032) |
| Combined detection-and-response role in maturity ladder | Split into SIEM and SOAR | none |

## External sources

| Check | Result |
|---|---|
| Version numbers verified against publisher pages on 2026-12-01 | Done for SSDF, SP 800-218A, SP 800-61r3, ASVS 5.0.0, the 2025 and 2026 LLM Top 10, Agentic Top 10 2026, AISVS 1.0, SLSA v1.2, SPDX 3.0, CycloneDX 1.7, MCP 2026-07-28, A2A 1.0.0, and the announcement that the Agent Communication Protocol merged into A2A |
| Sources not re-verified | Marked **Cited** or **Unverified** in [references.md](references.md). The two ACM papers timed out |
| Conflicting information found | The OWASP LLM Top 10 list page shows the 2025 edition, while a separate resource page publishes the 2026 edition. Both are cited, and no 2026 ranking numbers are relied on |

## Neutrality

| Check | Method | Result |
|---|---|---|
| No organization or product names | auto | Pass |
| Cloud provider names only in references | auto | Pass |
| No current-state or coverage status values | review | Pass. The template is blank |
| No bare ambiguous acronyms | auto | Pass |

## Structural checks

| Check | Method | Result |
|---|---|---|
| Links and anchors resolve | auto | Pass |
| Control IDs unique; functions, tiers, and authorities valid | auto | Pass |
| Every role has a defined operating owner | auto | Pass |
| Diagram sources match embedded copies | auto | Pass |
| Every acronym is defined in the glossary | auto | Pass |
| Mermaid syntax parses | auto | Pass. All 29 diagrams parsed with the Mermaid 11 parser on 2026-12-02. Image rendering was not tested. Diagrams use only flowchart, sequence, and state diagram syntax |

## Known open items

- Confirm the functional-team ownership assignments with the adopting organization ([C-016](claim-register.md#c-016)).
- Re-verify the sources marked **Cited** and **Unverified** before external publication.
