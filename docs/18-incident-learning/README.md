# HAA-D-3 Accident and Incident Learning Domain

**Domain ID:** HAA-D-3-DOM-001  
**Version:** 0.1.0  
**Status:** OWNER-DIRECTED DOMAIN REALIGNMENT — design baseline, not operational capability.

## Purpose

This directory defines the current target domain for HAA-D-3: structured accident and incident investigation, causal/contributing-factor analysis, hazard learning and recurrence prevention.

The repository slug remains **HAA-D-3**. No acronym expansion is inferred. **HAD3** is recorded in SAEQE as a candidate alias, not a second verified repository.

## Controlled documents

1. [Domain Charter](DOMAIN-CHARTER.md)
2. [Concept of Operations](CONOPS.md)
3. [Domain Model](DOMAIN-MODEL.md)
4. [Investigation Process](INVESTIGATION-PROCESS.md)
5. [Evidence and Provenance Policy](EVIDENCE-AND-PROVENANCE.md)
6. [Legacy Capability Migration Plan](LEGACY-CAPABILITY-MIGRATION.md)
7. [Delivery Roadmap](ROADMAP.md)
8. [ADR-0002 — Domain Realignment](../16-decisions/ADR-0002-incident-learning-domain-realignment.md)

## Domain boundary

HAA-D-3 is an analytical and learning-support system. It is not an accident investigation authority, regulator, court, emergency response service or substitute for qualified investigators. It must not assign legal blame or liability. Aviation-specific workflows must be tailored to the competent authority and applicable rules.

## Existing implementation

The current `src/haa_d3/` runtime and Neural Odyssey research-to-cinema work are preserved as a **legacy research/visualisation capability set**. They are not represented as an implemented accident investigation system. The migration plan defines how to reuse only relevant capabilities after validation.
