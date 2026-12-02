# Claim Register

Every substantive claim in this repository is listed here. Fields:

- **Type**: Source Fact, Normative Control, Design Recommendation, Example, Open Decision, or Unverified (defined in [WHITEPAPER.md](../WHITEPAPER.md#how-to-read-this-paper)).
- **Provenance**: Sources A, B, and C are the internal canvases described in [source-crosswalk.md](source-crosswalk.md) and [R-28](references.md#r-28). `R-xx` entries are listed in [references.md](references.md).
- **Confidence**: High (directly supported), Medium (supported with interpretation), or Low (judgment or weak evidence).
- **Limit**: a known counterexample or boundary condition.
- **Example**: a worked workflow that shows the claim in operation.
- **Treatment**: how the claim was changed from the source, if at all.

---

### C-001

- **Claim:** Capability roles are vendor-shaped, not product-shaped. One product may cover several roles, and several products may serve one role.
- **Type:** Design Recommendation
- **Provenance:** Sources A and C
- **Confidence:** High
- **Assumptions:** [A-07](assumptions.md#a-07)
- **Limit:** Some products bundle roles so tightly that their data cannot be separated per role. Evaluate the contracts, not the marketing.
- **Example:** [WF-06](../examples/WF-06-shared-iac-module-privilege.md)
- **Treatment:** Carried as stated.

### C-002

- **Claim:** A role is fully specified by what it does, where it lives in the lifecycle, what it consumes, what it produces, and which functional team owns the operating burden.
- **Type:** Design Recommendation
- **Provenance:** Source A (role schema); user-defined scope
- **Confidence:** High
- **Assumptions:** none
- **Limit:** Non-functional properties (latency, availability) also matter when selecting products.
- **Example:** [WF-03](../examples/WF-03-build-provenance-and-deploy-gate.md)
- **Treatment:** Carried as stated.

### C-003

- **Claim:** Stable data contracts turn product substitution into a connector change rather than a re-architecture.
- **Type:** Design Recommendation
- **Provenance:** Source A
- **Confidence:** Medium
- **Assumptions:** [A-07](assumptions.md#a-07)
- **Limit:** Contracts reduce lock-in but do not remove migration cost. History, tuning, and workflows still have to move.
- **Example:** [WF-15](../examples/WF-15-signal-consolidation.md)
- **Treatment:** Softened from "swapping a product becomes a connector change".

### C-004

- **Claim:** Each lifecycle decision point should have exactly one control authority. Other roles contribute context, telemetry, or secondary detection.
- **Type:** Design Recommendation
- **Provenance:** Sources A and C
- **Confidence:** Medium
- **Assumptions:** [A-10](assumptions.md#a-10)
- **Limit:** Defense-in-depth sometimes calls for two independent blocking controls, for example edge and application. In that case document a precedence order. See [D-02](alternative-implementations.md#d-02-centralized-or-federated-enforcement).
- **Example:** [WF-09](../examples/WF-09-internet-reachable-injection.md)
- **Treatment:** Labeled as a design recommendation; the source presented it as a rule.

### C-005

- **Claim:** When one authority exists, multiple roles observing the same attack become corroboration rather than noise.
- **Type:** Design Recommendation
- **Provenance:** Source A
- **Confidence:** Medium
- **Assumptions:** [A-02](assumptions.md#a-02)
- **Limit:** This holds only if the observations can be joined by `asset_id`.
- **Example:** [WF-09](../examples/WF-09-internet-reachable-injection.md)
- **Treatment:** Carried as stated.

### C-006

- **Claim:** Without an asset and ownership graph, findings continue to be produced but are not remediated at scale.
- **Type:** Design Recommendation
- **Provenance:** Sources A and B
- **Confidence:** Medium
- **Assumptions:** [A-04](assumptions.md#a-04)
- **Limit:** Small organizations with few services can route manually.
- **Example:** [WF-15](../examples/WF-15-signal-consolidation.md)
- **Treatment:** Carried as stated.

### C-007

- **Claim:** Consolidating raw signals into one Root-Cause Alert per cause reduces owner-facing work from many findings to few actions.
- **Type:** Design Recommendation
- **Provenance:** Sources A and C
- **Confidence:** Medium
- **Assumptions:** [A-05](assumptions.md#a-05), [A-14](assumptions.md#a-14)
- **Limit:** The size of the reduction depends on data quality. Wrong clustering can hide distinct problems, so clusters must keep links to their raw signals.
- **Example:** [WF-15](../examples/WF-15-signal-consolidation.md)
- **Treatment:** The Root-Cause Alert contract is formalized from prose.

### C-008

- **Claim:** One root-cause fix, such as a change to a shared IaC module, can close many downstream findings.
- **Type:** Example
- **Provenance:** Sources A and C (shared module across roughly 38 to 40 services)
- **Confidence:** Medium
- **Assumptions:** [A-14](assumptions.md#a-14)
- **Limit:** Downstream findings close only after the consumers redeploy, and some consumers may pin old versions.
- **Example:** [WF-06](../examples/WF-06-shared-iac-module-privilege.md)
- **Treatment:** Counts are presented as illustrative.

### C-009

- **Claim:** Attack validation can show that a path is exploitable under tested conditions. It cannot prove that a finding is not exploitable. Unvalidated findings are demoted, not deleted.
- **Type:** Normative Control
- **Provenance:** Source A (demote, not delete); accuracy audit
- **Confidence:** High
- **Assumptions:** none
- **Limit:** Test coverage, environment differences, and attacker creativity bound every validation.
- **Example:** [WF-09](../examples/WF-09-internet-reachable-injection.md)
- **Treatment:** Corrected. The source implied validation separates exploitable from non-exploitable risk.

### C-010

- **Claim:** Runtime and posture signals are observed state with limited coverage, freshness, and confidence, not ground truth. Every record should declare these.
- **Type:** Design Recommendation
- **Provenance:** Accuracy audit; Source A described the posture platform as the "runtime source of truth"
- **Confidence:** High
- **Assumptions:** none
- **Limit:** Requiring quality fields adds ingestion work.
- **Example:** [WF-16](../examples/WF-16-coverage-and-sensor-health.md)
- **Treatment:** Corrected from "source of truth".

### C-011

- **Claim:** Kubernetes admission controllers act on API-server requests (create, update, delete), not on image pulls by nodes. Artifact admission therefore runs at registry promotion and workload admission.
- **Type:** Source Fact
- **Provenance:** [R-18](references.md#r-18)
- **Confidence:** High
- **Assumptions:** [A-09](assumptions.md#a-09)
- **Limit:** Images already running are not re-evaluated by admission. Drift detection (REG-05) covers them.
- **Example:** [WF-04](../examples/WF-04-container-image-admission.md)
- **Treatment:** Corrected. The source trigger was "image pull (prod)".

### C-012

- **Claim:** SBOMs are produced in SPDX or CycloneDX. OWASP ASVS is a verification standard, not an SBOM format.
- **Type:** Source Fact
- **Provenance:** [R-08](references.md#r-08), [R-14](references.md#r-14), [R-15](references.md#r-15)
- **Confidence:** High
- **Assumptions:** none
- **Limit:** none
- **Example:** [WF-03](../examples/WF-03-build-provenance-and-deploy-gate.md)
- **Treatment:** Corrected. Source B said "SBOM (OWASP ASVS)".

### C-013

- **Claim:** SSDF practices and SLSA levels are mapped separately. Claims should name a declared SLSA track and level per artifact, never general "SLSA compliance".
- **Type:** Normative Control
- **Provenance:** [R-01](references.md#r-01), [R-13](references.md#r-13)
- **Confidence:** High
- **Assumptions:** [A-13](assumptions.md#a-13)
- **Limit:** none
- **Example:** [WF-19](../examples/WF-19-release-evidence-pack.md)
- **Treatment:** Corrected from "SSDF / SLSA compliance" and "maturity scoring".

### C-014

- **Claim:** When one product serves many roles, its outage or compromise fails those roles together. Each role's failure mode should be declared independently.
- **Type:** Design Recommendation
- **Provenance:** Source A (decision prompt on supplier failure)
- **Confidence:** Medium
- **Assumptions:** none
- **Limit:** Multi-product designs have their own integration failure modes.
- **Example:** [WF-16](../examples/WF-16-coverage-and-sensor-health.md)
- **Treatment:** Generalized from the prompt.

### C-015

- **Claim:** The operating burden (running the control) and the remediation burden (fixing what it finds) belong to different owners. The second belongs to the asset owner resolved by the graph.
- **Type:** Design Recommendation
- **Provenance:** Sources A and C (owner action column)
- **Confidence:** Medium
- **Assumptions:** [A-05](assumptions.md#a-05)
- **Limit:** Some fixes (organization-wide policy, shared platform components) belong to platform teams, who are then the asset owner.
- **Example:** [WF-15](../examples/WF-15-signal-consolidation.md)
- **Treatment:** Made explicit.

### C-016

- **Claim:** The functional-team ownership assignments are recommendations. Each organization must confirm them, including who holds orphaned assets.
- **Type:** Open Decision
- **Provenance:** Source A (owner fields listed several teams)
- **Confidence:** Medium
- **Assumptions:** none
- **Limit:** none
- **Example:** [WF-15](../examples/WF-15-signal-consolidation.md)
- **Treatment:** One accountable team selected per role; supporting teams kept.

### C-017

- **Claim:** The security data lake needs a named role and operating owner.
- **Type:** Design Recommendation
- **Provenance:** Source C (lake as hub); completeness review
- **Confidence:** Medium
- **Assumptions:** [A-02](assumptions.md#a-02)
- **Limit:** In a federated-query design the "lake" is logical, but the role still exists.
- **Example:** [WF-15](../examples/WF-15-signal-consolidation.md)
- **Treatment:** Added.

### C-018

- **Claim:** The lake runs a two-way loop with the asset graph and the posture layer: signals in, decisions and root causes back.
- **Type:** Design Recommendation
- **Provenance:** Source C (two-way arrow between lake and graph plus posture)
- **Confidence:** Medium
- **Assumptions:** [A-02](assumptions.md#a-02)
- **Limit:** Write-back requires conflict rules when the lake and the posture layer disagree.
- **Example:** [WF-15](../examples/WF-15-signal-consolidation.md)
- **Treatment:** Carried, with the product name removed.

### C-019

- **Claim:** Every record needs a minimum join-key set: `asset_id`, `owner_id`, `control_id`, `applied_at`, `observed_at`, `evidence_ref`, `root_cause_id`.
- **Type:** Design Recommendation
- **Provenance:** Source C
- **Confidence:** Medium
- **Assumptions:** [A-04](assumptions.md#a-04)
- **Limit:** `root_cause_id` is assigned after correlation, so it is empty at first ingestion.
- **Example:** [WF-15](../examples/WF-15-signal-consolidation.md)
- **Treatment:** Carried, with quality fields added.

### C-020

- **Claim:** Temporary edge rules (virtual patches) must carry an expiry and a link to the durable code or policy fix.
- **Type:** Design Recommendation
- **Provenance:** Source C ("block now; create durable code or policy fix")
- **Confidence:** High
- **Assumptions:** none
- **Limit:** Some edge rules are permanent by design (bot management); they are exempt.
- **Example:** [WF-09](../examples/WF-09-internet-reachable-injection.md)
- **Treatment:** Formalized as EDGE-04.

### C-021

- **Claim:** Prompt-injection guardrails at an AI gateway are defense in depth. They reduce risk but do not eliminate it, so they must be paired with least-privilege tools, sandboxing, and approval for high-impact actions.
- **Type:** Normative Control
- **Provenance:** [R-10](references.md#r-10), [R-27](references.md#r-27); accuracy audit
- **Confidence:** High
- **Assumptions:** none
- **Limit:** none
- **Example:** [WF-10](../examples/WF-10-unregistered-ai-agent.md)
- **Treatment:** Corrected. The source listed "prompt-injection guardrails" as a preventive control without qualification.

### C-022

- **Claim:** MCP connects models and agents to tools and resources. A2A connects agents to each other. They are complementary, and neither is a complete enterprise authorization model.
- **Type:** Source Fact
- **Provenance:** [R-22](references.md#r-22), [R-23](references.md#r-23), [R-26](references.md#r-26)
- **Confidence:** High
- **Assumptions:** [A-13](assumptions.md#a-13)
- **Limit:** Protocol versions change. Recheck before adoption.
- **Example:** [WF-10](../examples/WF-10-unregistered-ai-agent.md)
- **Treatment:** Added for disambiguation.

### C-023

- **Claim:** "ACP" is ambiguous. The Agent Communication Protocol merged into A2A in August 2025, and "agent control plane" is an architecture term. Never use the bare acronym.
- **Type:** Source Fact
- **Provenance:** [R-24](references.md#r-24); Source C glossary flagged the ambiguity
- **Confidence:** High
- **Assumptions:** none
- **Limit:** none
- **Example:** [WF-10](../examples/WF-10-unregistered-ai-agent.md)
- **Treatment:** The source text paired MCP with the ambiguous acronym; both are now written as full names.

### C-024

- **Claim:** The AI security control plane is a composite of development-side governance, runtime posture, policy enforcement points, agent identity, and telemetry. It is not a single product or role.
- **Type:** Design Recommendation
- **Provenance:** Sources A and C
- **Confidence:** Medium
- **Assumptions:** [A-08](assumptions.md#a-08)
- **Limit:** none
- **Example:** [WF-10](../examples/WF-10-unregistered-ai-agent.md)
- **Treatment:** Carried and made explicit.

### C-025

- **Claim:** An AI-BOM can be represented in CycloneDX (machine learning BOM) or in SPDX 3.0 with its AI and Dataset profiles.
- **Type:** Source Fact
- **Provenance:** [R-14](references.md#r-14), [R-15](references.md#r-15), [R-25](references.md#r-25)
- **Confidence:** High
- **Assumptions:** none
- **Limit:** Prompts and agent tool definitions are not uniformly modeled across formats. Extensions may be needed.
- **Example:** [WF-03](../examples/WF-03-build-provenance-and-deploy-gate.md)
- **Treatment:** Added.

### C-026

- **Claim:** Agents that change code, configuration, or permissions require human approval for high-impact actions, and every change must be reversible.
- **Type:** Normative Control
- **Provenance:** [R-10](references.md#r-10) (excessive agency), [R-11](references.md#r-11); Source A ("sandbox before granting write access to prod")
- **Confidence:** High
- **Assumptions:** [A-11](assumptions.md#a-11)
- **Limit:** Approval fatigue is a real risk. Classify impact so that low-risk changes do not need approval.
- **Example:** [WF-20](../examples/WF-20-agent-proposed-remediation.md)
- **Treatment:** Added as AI-12 and RES-05.

### C-027

- **Claim:** Short-lived workload identity federated to the cloud should replace static cloud keys for workloads.
- **Type:** Normative Control
- **Provenance:** [R-19](references.md#r-19), [R-20](references.md#r-20), [R-21](references.md#r-21)
- **Confidence:** High
- **Assumptions:** [A-01](assumptions.md#a-01)
- **Limit:** Some legacy workloads cannot federate. Use a broker with rotation.
- **Example:** [WF-07](../examples/WF-07-kubernetes-workload-identity.md)
- **Treatment:** Generalized from one provider's mechanism.

### C-028

- **Claim:** Non-human identities (service accounts, tokens, agent identities) are first-class assets with owners and lifecycles.
- **Type:** Design Recommendation
- **Provenance:** Sources A and B
- **Confidence:** High
- **Assumptions:** [A-04](assumptions.md#a-04)
- **Limit:** none
- **Example:** [WF-08](../examples/WF-08-leaked-credential-in-production.md)
- **Treatment:** Extended to agents.

### C-029

- **Claim:** Every enforcing gate declares fail-open or fail-closed behavior and a break-glass path with after-the-fact review.
- **Type:** Design Recommendation
- **Provenance:** Completeness review
- **Confidence:** Medium
- **Assumptions:** none
- **Limit:** none
- **Example:** [WF-18](../examples/WF-18-exception-lifecycle.md)
- **Treatment:** Added.

### C-030

- **Claim:** Exceptions and risk acceptances are time-bound, approved by the accountable owner, and paired with compensating controls.
- **Type:** Normative Control
- **Provenance:** [R-05](references.md#r-05) (Govern function); Source C ("time-bound exception")
- **Confidence:** High
- **Assumptions:** [A-10](assumptions.md#a-10)
- **Limit:** none
- **Example:** [WF-18](../examples/WF-18-exception-lifecycle.md)
- **Treatment:** Formalized as GOV-11.

### C-031

- **Claim:** Evidence should be a byproduct of normal control operation, stored with chain of custody (hash, signer, time, retention).
- **Type:** Design Recommendation
- **Provenance:** Source A
- **Confidence:** High
- **Assumptions:** [A-06](assumptions.md#a-06)
- **Limit:** none
- **Example:** [WF-19](../examples/WF-19-release-evidence-pack.md)
- **Treatment:** Chain of custody added.

### C-032

- **Claim:** Preventive, Detective, and Responsive form a control-function taxonomy. They are not the CSF 2.0 Functions, and the mapping is approximate.
- **Type:** Source Fact
- **Provenance:** [R-05](references.md#r-05)
- **Confidence:** High
- **Assumptions:** none
- **Limit:** none
- **Example:** [WF-19](../examples/WF-19-release-evidence-pack.md)
- **Treatment:** Added for accuracy.

### C-033

- **Claim:** Incident response is part of risk management throughout the lifecycle. Lessons learned feed new detections, controls, and runbooks.
- **Type:** Normative Control
- **Provenance:** [R-06](references.md#r-06)
- **Confidence:** High
- **Assumptions:** none
- **Limit:** none
- **Example:** [WF-11](../examples/WF-11-zero-day-response.md)
- **Treatment:** Added as SOC-06.

### C-034

- **Claim:** Zero-day response depends on a queryable SBOM inventory joined to the asset graph and exposure context.
- **Type:** Design Recommendation
- **Provenance:** Source C (zero-day alert)
- **Confidence:** High
- **Assumptions:** [A-02](assumptions.md#a-02)
- **Limit:** SBOM completeness varies, and vendor-supplied software may lack an SBOM.
- **Example:** [WF-11](../examples/WF-11-zero-day-response.md)
- **Treatment:** Formalized as VUL-03 and SOC-05.

### C-035

- **Claim:** Service-level targets such as 4 hours, 24 hours, 72 hours, 7 days, and 14 days are illustrative. Each organization sets its own.
- **Type:** Example
- **Provenance:** Source C
- **Confidence:** High
- **Assumptions:** [A-14](assumptions.md#a-14)
- **Limit:** none
- **Example:** [WF-08](../examples/WF-08-leaked-credential-in-production.md)
- **Treatment:** Labeled as examples.

### C-036

- **Claim:** Scale figures in the sources, such as "tens of thousands to tens", "100+ connectors", and "about 2,000 concurrent scan workers", are illustrative, not measurements.
- **Type:** Example
- **Provenance:** Sources A and B
- **Confidence:** High
- **Assumptions:** [A-14](assumptions.md#a-14)
- **Limit:** none
- **Example:** [WF-15](../examples/WF-15-signal-consolidation.md)
- **Treatment:** Labeled as examples; the worker count was removed from the body.

### C-037

- **Claim:** The Required, Emerging, and Experimental tiers reflect the source authors' judgment at the time of writing and should be reassessed at least annually.
- **Type:** Unverified
- **Provenance:** Source A
- **Confidence:** Low
- **Assumptions:** [A-13](assumptions.md#a-13)
- **Limit:** none
- **Example:** [WF-20](../examples/WF-20-agent-proposed-remediation.md)
- **Treatment:** Labeled as judgment.

### C-038

- **Claim:** Reachability lowers priority, but "not observed reachable" is not proof of safety. Keep such findings for drift detection.
- **Type:** Design Recommendation
- **Provenance:** Source A (demote, not delete); accuracy audit
- **Confidence:** High
- **Assumptions:** none
- **Limit:** none
- **Example:** [WF-05](../examples/WF-05-reachable-vulnerable-component.md)
- **Treatment:** Reachability enum changed to avoid the word "unreachable".

### C-039

- **Claim:** A valid signature proves who signed an artifact, not that the artifact is safe. Admission should also verify provenance and policy attestations.
- **Type:** Normative Control
- **Provenance:** [R-13](references.md#r-13), [R-16](references.md#r-16), [R-17](references.md#r-17)
- **Confidence:** High
- **Assumptions:** none
- **Limit:** none
- **Example:** [WF-04](../examples/WF-04-container-image-admission.md)
- **Treatment:** Added.

### C-040

- **Claim:** End-of-life software is a vulnerability-management class that needs owner retirement plans, not only tracking of known vulnerabilities.
- **Type:** Design Recommendation
- **Provenance:** Completeness review (end-of-life processes were raised during source discussions)
- **Confidence:** Medium
- **Assumptions:** none
- **Limit:** none
- **Example:** [WF-17](../examples/WF-17-end-of-life-software.md)
- **Treatment:** Added as VUL-02.

### C-041

- **Claim:** Coverage and sensor-health telemetry is a control in its own right. Silent loss of coverage is worse than a known gap.
- **Type:** Design Recommendation
- **Provenance:** Source A (GOV-07); completeness review (platform health processes)
- **Confidence:** High
- **Assumptions:** none
- **Limit:** none
- **Example:** [WF-16](../examples/WF-16-coverage-and-sensor-health.md)
- **Treatment:** Extended to sensors and ingestion.

### C-042

- **Claim:** Supplier and third-party software risk is a governance control.
- **Type:** Normative Control
- **Provenance:** [R-01](references.md#r-01), [R-05](references.md#r-05)
- **Confidence:** High
- **Assumptions:** none
- **Limit:** none
- **Example:** [WF-13](../examples/WF-13-risky-saas-integration.md)
- **Treatment:** Added as GOV-12.

### C-043

- **Claim:** The security data lake concentrates sensitive data and needs redaction, retention, residency, and least-privilege access controls.
- **Type:** Design Recommendation
- **Provenance:** Completeness review
- **Confidence:** High
- **Assumptions:** [A-06](assumptions.md#a-06)
- **Limit:** none
- **Example:** [WF-10](../examples/WF-10-unregistered-ai-agent.md)
- **Treatment:** Added as DPR-02 to DPR-04.

### C-044

- **Claim:** A mobile store release can be tied to source, build, and test evidence through a release attestation.
- **Type:** Example
- **Provenance:** Source A (maturity level 3, "app-store release attestation")
- **Confidence:** Medium
- **Assumptions:** none
- **Limit:** Store processes re-sign binaries. The attestation must bind to a digest that can be verified after store processing.
- **Example:** [WF-14](../examples/WF-14-mobile-app-release.md)
- **Treatment:** Formalized as MOB-05.

### C-045

- **Claim:** Third-party OAuth grants to SaaS tenants are both an identity path and a data-exfiltration path.
- **Type:** Design Recommendation
- **Provenance:** Source A (CASB: OAuth application risk)
- **Confidence:** High
- **Assumptions:** none
- **Limit:** none
- **Example:** [WF-13](../examples/WF-13-risky-saas-integration.md)
- **Treatment:** Carried.

### C-046

- **Claim:** Endpoint and identity response must be coordinated. Isolating a host without revoking the user's sessions leaves stolen tokens usable.
- **Type:** Design Recommendation
- **Provenance:** Source A (EDR and ITDR contributors)
- **Confidence:** High
- **Assumptions:** none
- **Limit:** none
- **Example:** [WF-12](../examples/WF-12-endpoint-to-identity-compromise.md)
- **Treatment:** Made explicit.

### C-047

- **Claim:** Signing-key compromise requires a prepared path to revoke, rotate, re-sign, and re-attest artifacts.
- **Type:** Design Recommendation
- **Provenance:** Completeness review
- **Confidence:** Medium
- **Assumptions:** none
- **Limit:** none
- **Example:** [WF-21](../examples/WF-21-signing-key-compromise.md)
- **Treatment:** Added as RES-03.

### C-048

- **Claim:** AI change-impact analysis on pull requests is promising but unproven at enterprise scale.
- **Type:** Unverified
- **Provenance:** Source A (Experimental tier)
- **Confidence:** Low
- **Assumptions:** none
- **Limit:** none
- **Example:** [WF-02](../examples/WF-02-pull-request-policy-gate.md)
- **Treatment:** Kept as Experimental.
