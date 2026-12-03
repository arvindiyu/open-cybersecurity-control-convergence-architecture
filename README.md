# Control Map Whitepaper
# Open Cybersecurity Control Convergence Architecture

A vendor-neutral control architecture for code, cloud, endpoint, identity, SaaS, and AI security. It focuses on **controls**: what each one does, where it lives in the lifecycle, what it consumes, what it produces, and which functional team owns the operating burden.

Roles are vendor-shaped, not product-shaped. One product may cover several roles, and several products may serve one role.

## Start here

1. **[WHITEPAPER.md](WHITEPAPER.md)**: the narrative, with architecture diagrams, assumptions, and alternatives in every major section.
2. **[model/](model/)**: the normalized model.
   - [roles.md](model/roles.md): 28 capability roles
   - [controls.md](model/controls.md): 132 controls with stable IDs
   - [data-contracts.md](model/data-contracts.md): seven contracts and join keys
   - [maturity.md](model/maturity.md): L1 to L3 per role
   - [capability-coverage.md](model/capability-coverage.md): blank current-state template
3. **[examples/](examples/README.md)**: 21 worked control workflows, each with a diagram.
4. **[docs/](docs/)**: the accuracy apparatus.
   - [claim register](docs/claim-register.md)
   - [references](docs/references.md), with verification status
   - [source crosswalk](docs/source-crosswalk.md)
   - [assumptions](docs/assumptions.md)
   - [alternative implementations](docs/alternative-implementations.md)
   - [glossary](docs/glossary.md)
   - [validation checklist](docs/validation-checklist.md)
5. **[diagrams/](diagrams/README.md)**: Mermaid sources for every whitepaper diagram.

## Validate

```bash
python3 scripts/validate_whitepaper.py
```

The script uses only the Python standard library (3.9 or later). It checks:

- relative links and heading anchors
- control IDs, functions, tiers, and authority roles
- that every control's worked example lists it
- claim, assumption, decision, and reference IDs
- that diagrams are in sync with their sources
- that every acronym is defined
- that no organization or product names appear

## Conventions

- **Claims** carry an ID (`C-001`) and one of six types: Source Fact, Normative Control, Design Recommendation, Example, Open Decision, or Unverified.
- **Controls** keep the source IDs. Changes are marked **(corrected)**, and gap closures are marked **(added)**.
- **No organization or product names.** Cloud provider names appear only in [docs/references.md](docs/references.md), as evidence that a pattern exists across providers.
- **Numbers are illustrative** unless stated otherwise.

## Status

Version 0.1.0, working draft dated 2026-12-01. This is a local repository with no remote configured.

## License

This work is licensed under the [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/) (CC BY 4.0). The full legal code is in [LICENSE](LICENSE). You may share and adapt the material for any purpose, provided you give appropriate credit, link to the license, and indicate whether changes were made.
