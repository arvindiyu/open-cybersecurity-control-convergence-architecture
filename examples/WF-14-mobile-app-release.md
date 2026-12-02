# WF-14 Mobile app release

**Controls exercised:** MOB-01, MOB-02, MOB-03, MOB-05
**Claims illustrated:** [C-044](../docs/claim-register.md#c-044)
**Scenario:** A consumer mobile app release candidate is built for both mobile platforms.

## Flow

```mermaid
flowchart LR
  PR["Mobile pull request"] --> SAST["Mobile static testing"]
  SAST --> BUILD["Release build"]
  BUILD --> DAST["Emulator dynamic testing"]
  DAST --> ATT["Release attestation: source, build, tests"]
  ATT --> STORE["Store submission"]
  STORE --> MTD["Device threat signals after release"]
```

## Control objective

Mobile releases are tested for mobile-specific weaknesses, and the shipped binary is traceable.

## Applied location

Mobile repositories, the build pipeline, emulators, and the store release process.

## Trigger

A pull request, a release build, then store submission.

## Inputs

Mobile source, the build, the test suite, and build provenance.

## Authority decision

MSL gates the release on test results and attestation.

## Contributors

CSS (mobile static engine), PSS (provenance), Endpoint Engineering (device threat signals, MOB-03), AOG (app-to-owner mapping).

## Outputs

Mobile findings (MOB-01, MOB-02), a release attestation (MOB-05), and, after release, device threat events.

## Evidence

Test reports and a release attestation bound to the submitted binary digest.

## Owner action

The mobile team fixes blocking findings before submission.

## Exception and failure path

Stores may re-sign binaries. The attestation must bind to an identifier that can still be verified after store processing ([C-044](../docs/claim-register.md#c-044)).

## Alternative implementation

Periodic third-party assessments instead of pipeline testing (maturity level 1).

## Validation

Sample one release per quarter and trace the store binary back to source, build, and tests.
