# Diagrams

These Mermaid sources are the single source of truth for every diagram in [WHITEPAPER.md](../WHITEPAPER.md). The whitepaper embeds each file verbatim, and [validate_whitepaper.py](../scripts/validate_whitepaper.py) fails if a copy drifts from its source.

| File | Shows | Whitepaper section |
|---|---|---|
| [01-reference-architecture.mmd](01-reference-architecture.mmd) | Control points, AI rail, normalization, lake, correlation, owner action, feedback | [4](../WHITEPAPER.md#4-reference-architecture) |
| [02-lifecycle-spine.mmd](02-lifecycle-spine.mmd) | Lifecycle stages, the AI stage, the governance layer | [5](../WHITEPAPER.md#5-lifecycle-spine-where-controls-live) |
| [03-authority-vs-contributors.mmd](03-authority-vs-contributors.mmd) | One authority with contributors; six observers of one attack | [6](../WHITEPAPER.md#6-control-authority-model) |
| [04-lake-graph-posture-loop.mmd](04-lake-graph-posture-loop.mmd) | Two-way loop between lake, graph, posture, and owner | [10](../WHITEPAPER.md#10-security-data-lake-asset-graph-and-posture-loop) |
| [05-signal-consolidation.mmd](05-signal-consolidation.mmd) | From raw findings to owner action | [11](../WHITEPAPER.md#11-signal-consolidation) |
| [06-ai-security-control-plane.mmd](06-ai-security-control-plane.mmd) | Development side, identity, runtime enforcement, posture, telemetry | [12](../WHITEPAPER.md#12-ai-security-control-plane-and-aisdlc) |
| [07-evidence-feedback-loop.mmd](07-evidence-feedback-loop.mmd) | Evidence, mapping, assurance, and control feedback | [17](../WHITEPAPER.md#17-evidence-assurance-and-feedback) |

Every worked example in [examples/](../examples/README.md) also has its own inline diagram.

**Rendering:** Mermaid renders in most Markdown previewers. To export images, use the Mermaid command-line renderer and write the output to `diagrams/rendered/`, which is git-ignored.
