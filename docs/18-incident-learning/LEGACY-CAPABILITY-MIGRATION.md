# HAA-D-3 Legacy Capability Migration Plan

**Document ID:** HAA-D-3-DOC-MIG-0001  
**Version:** 0.1.0  
**Status:** MIGRATION PLAN — NON-DESTRUCTIVE

## Purpose

Align the repository's existing Neural Odyssey research-to-cinema baseline with the owner-directed accident and incident learning domain without destroying history, source code, scientific results or reusable tooling.

## Preserved legacy capabilities

- Python package `src/haa_d3/`.
- Finding and SceneSpec contracts.
- Coupled-oscillator/Kuramoto numerical prototype.
- Knowledge-graph validation and SVG projection.
- Deterministic rendering, sonification and release bundling.
- Browser demo and creative-production documents.

These capabilities remain historical/legacy research and visualisation assets. They are not accident investigation functions.

## Candidate reuse

| Existing capability | Potential reuse | Required gate |
|---|---|---|
| Evidence/claim records | Adapt to occurrence evidence and statements | Schema review, provenance and access classification |
| Knowledge graph | Model events, hazards, factors, controls and recommendations | Typed ontology, graph integrity and domain review |
| Numerical simulation | Scenario exploration or system-dynamics modelling | Validated model, calibrated data and clear MODEL_OUTPUT status |
| SVG/visualisation | Timelines, barrier maps and causal diagrams | Visual integrity and investigator review |
| Release bundler | Reproducible case report package | Redaction, rights, immutable snapshot and audit |
| Scene/creative pipeline | Training and educational explainers | Clearly separated from official case findings |

## Migration sequence

1. Freeze a tagged reference to the current legacy baseline.
2. Audit current contracts, package modules, tests and dependencies.
3. Define incident-domain requirements and schemas.
4. Add a separate domain module inside the canonical package only after architecture review.
5. Add synthetic fixtures and negative tests.
6. Implement evidence/custody and timeline vertical slice.
7. Validate with qualified domain experts.
8. Retire or reclassify legacy documents only after a complete cross-reference migration.

## Prohibited migration shortcuts

- Do not delete the Kuramoto/Neural Odyssey work.
- Do not relabel old experiments as accident investigations.
- Do not use simulated data as real occurrence evidence.
- Do not claim domain validation or regulatory compliance based only on documentation.
