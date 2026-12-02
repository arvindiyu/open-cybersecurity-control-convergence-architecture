# References

Verification status as of 2026-12-01:

- **Verified**: the page was fetched in this review and the version or fact used was confirmed on it.
- **Cited**: an earlier accuracy audit of the source material cited the source. The URL is recorded, but the page was not re-fetched in this review.
- **Unverified**: the fetch failed or the detail cannot be confirmed. Do not rely on it without checking.

Recheck AI protocol and AI security sources before adoption, because they changed several times during 2025 and 2026 ([A-13](assumptions.md#a-13)).

Cloud provider names appear only in this file, as evidence that a pattern exists across providers. The architecture does not depend on any one provider.

## Frameworks and practices

### R-01

NIST SP 800-218, *Secure Software Development Framework (SSDF) Version 1.1*. Practice groups: Prepare the Organization (PO), Protect the Software (PS), Produce Well-Secured Software (PW), Respond to Vulnerabilities (RV). <https://csrc.nist.gov/pubs/sp/800/218/final>. **Verified** (project page confirms v1.1 is final and lists the four groups).

### R-02

NIST SP 800-218A, *Secure Software Development Practices for Generative AI and Dual-Use Foundation Models: An SSDF Community Profile*. <https://csrc.nist.gov/pubs/sp/800/218/a/final>. **Verified** (SSDF project page confirms it is final).

### R-03

NIST AI 100-1, *Artificial Intelligence Risk Management Framework (AI RMF 1.0)*. Functions: Govern, Map, Measure, Manage. <https://www.nist.gov/itl/ai-risk-management-framework>. **Cited**.

### R-04

NIST AI 600-1, *AI RMF: Generative Artificial Intelligence Profile*. <https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence-profile>. **Cited**.

### R-05

NIST CSWP 29, *The NIST Cybersecurity Framework (CSF) 2.0*. Functions: Govern, Identify, Protect, Detect, Respond, Recover. <https://www.nist.gov/publications/nist-cybersecurity-framework-csf-20>. **Cited**.

### R-06

NIST SP 800-61 Revision 3, *Incident Response Recommendations and Considerations for Cybersecurity Risk Management: A CSF 2.0 Community Profile*. Published April 2025; supersedes Revision 2. <https://csrc.nist.gov/pubs/sp/800/61/r3/final>. **Verified**.

### R-07

OWASP Software Assurance Maturity Model (SAMM) v2. <https://owaspsamm.org/model/>. **Cited**.

## Verification standards and risk lists

### R-08

OWASP Application Security Verification Standard (ASVS) 5.0.0, published 30 May 2025. A verification standard for application security requirements. It is not an SBOM format. <https://owasp.org/www-project-application-security-verification-standard/>. **Verified**.

### R-09

OWASP API Security Project (API Security Top 10). <https://owasp.org/projects/api-security-project>. **Cited**.

### R-10

OWASP Top 10 for LLM Applications 2026, published 2026-08-03. <https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/>. **Verified** (resource page). The 2025 edition lists "LLM01:2025 Prompt Injection" and "LLM06:2025 Excessive Agency" (<https://genai.owasp.org/llm-top-10/>), **Verified**. This paper does not rely on 2026 ranking numbers.

### R-11

OWASP Top 10 for Agentic Applications for 2026, published 2025-12-09. <https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/>. **Verified**.

### R-12

OWASP Artificial Intelligence Security Verification Standard (AISVS) 1.0. Its chapters include orchestration and agentic security, MCP security, and supply chain security for models. <https://owasp.org/www-project-artificial-intelligence-security-verification-standard-aisvs-docs/>. **Verified**.

## Supply chain

### R-13

SLSA specification v1.2 (Approved). Defines a Build track and a Source track with levels, plus recommended attestation formats (provenance, verification summary). <https://slsa.dev/spec/v1.2/>. **Verified**.

### R-14

SPDX: ISO/IEC 5962:2021. Version 3.0 is the current document series, and the 3.0.1 release includes AI and Dataset profiles. <https://spdx.dev/use/specifications/> (**Verified**: lists 3.0 as current). 3.0.1 PDF: <https://spdx.dev/wp-content/uploads/sites/31/2024/12/SPDX-3.0.1-1.pdf> (**Cited**).

### R-15

CycloneDX 1.7, released 2025-10-21, standardized as ECMA-424. It represents software, services, machine learning models, VEX, and declarations of conformance. <https://cyclonedx.org/specification/overview/>. **Verified**. ML-BOM guide: <https://cyclonedx.org/guides/OWASP_CycloneDX-Authoritative-Guide-to-AI-ML-BOM-en.pdf> (**Cited**).

### R-16

in-toto attestation specifications. <https://in-toto.io/docs/specs/>. **Cited**.

### R-17

Sigstore: verifying signatures and attestations. <https://docs.sigstore.dev/cosign/verifying/>. **Cited**.

## Kubernetes and workload identity

### R-18

Kubernetes, *Admission Control*. Admission controllers intercept requests to the Kubernetes API server after authentication and authorization, before persistence. They apply to create, update, and delete operations, not to image pulls by nodes. <https://kubernetes.io/docs/reference/access-authn-authz/admission-controllers/>. **Cited**.

### R-19

Kubernetes, *Using RBAC Authorization*. <https://kubernetes.io/docs/reference/access-authn-authz/rbac/>. **Cited**.

### R-20

Kubernetes, *Service Accounts*. <https://kubernetes.io/docs/concepts/security/service-accounts/>. **Cited**.

### R-21

Workload identity binding a Kubernetes service account to a short-lived cloud credential, as implemented by multiple providers:

- AWS, IAM roles for service accounts: <https://docs.aws.amazon.com/eks/latest/userguide/iam-roles-for-service-accounts.html> (**Cited**)
- AWS, EKS Pod Identity: <https://docs.aws.amazon.com/eks/latest/userguide/pod-identities.html> (**Cited**)
- Google Cloud, Workload Identity Federation for GKE: <https://cloud.google.com/kubernetes-engine/docs/concepts/workload-identity> (**Unverified URL**)
- Microsoft Azure, AKS workload identity: <https://learn.microsoft.com/en-us/azure/aks/workload-identity-overview> (**Unverified URL**)

## AI protocols

### R-22

Model Context Protocol specification, version 2026-07-28 (latest). The specification requires that hosts obtain explicit user consent before invoking tools or exposing user data, and it defines authorization for HTTP transports. <https://modelcontextprotocol.io/specification/2026-07-28>. **Verified**. Authorization section: <https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2026-07-28/basic/authorization/index.mdx> (**Cited**).

### R-23

Agent2Agent (A2A) Protocol specification, latest released version 1.0.0. <https://a2a-protocol.org/latest/specification/>. **Verified**. *A2A and MCP* explains that MCP connects an agent to tools and resources while A2A connects agents to each other, and that the two are complementary: <https://a2a-protocol.org/latest/topics/a2a-and-mcp/>. **Verified**.

### R-24

LF AI & Data, *ACP Joins Forces with A2A* (2025-08-29). The Agent Communication Protocol, launched in March 2025, is merging into A2A, and active development of the Agent Communication Protocol is winding down. <https://lfaidata.foundation/communityblog/2025/08/29/acp-joins-forces-with-a2a-under-the-linux-foundations-lf-ai-data/>. **Verified**.

## Research

### R-25

*What We Know about AIBOMs*, ACM. <https://dl.acm.org/doi/10.1145/3786773>. **Unverified** (fetch timed out; cited by the earlier audit).

### R-26

MCP threat landscape, ACM. <https://dl.acm.org/doi/full/10.1145/3796519>. **Unverified** (fetch timed out; cited by the earlier audit).

### R-27

*AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents*, NeurIPS 2024 Datasets and Benchmarks Track. <https://proceedings.neurips.cc/paper_files/paper/2024/file/97091a5177d8dc64b1da8bf3e1f6fb54-Paper-Datasets_and_Benchmarks_Track.pdf>. **Cited**.

## Source material

### R-28

Three internal working canvases (Sources A, B, and C) are described in [source-crosswalk.md](source-crosswalk.md). They are not included in this repository.
