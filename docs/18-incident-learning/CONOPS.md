# HAA-D-3 Accident and Incident Learning — Concept of Operations

**Document ID:** HAA-D-3-DOC-CONOPS-0001  
**Version:** 0.1.0  
**Status:** TARGET CONCEPT — NOT IMPLEMENTED

## Operational sequence

1. **Occurrence intake:** register an event report with source, reporter authority, time, location, domain and initial classification.
2. **Triage:** determine urgency, jurisdiction, applicable authority, scope, conflicts of interest and disclosure restrictions.
3. **Preservation:** record evidence inventory, custody, integrity hashes where appropriate, collection method and access controls.
4. **Fact development:** distinguish observed facts from statements, interpretations and unverified claims.
5. **Timeline reconstruction:** normalise event times while retaining original timestamps, time zones and uncertainty.
6. **Hazard and barrier analysis:** identify hazards, failed/missing/ineffective controls and system conditions.
7. **Causal analysis:** evaluate immediate, contributing and systemic factors; preserve competing hypotheses.
8. **Finding review:** subject findings to technical review, source checks and uncertainty assessment.
9. **Recommendations:** propose corrective/preventive actions with accountable owners and measurable closure criteria.
10. **Learning and monitoring:** track implementation, effectiveness, recurrence signals and lessons across cases.
11. **Report and archive:** publish only authorised outputs; preserve the complete provenance and revision history.

## Roles

- Case owner / investigator-in-charge (where formally appointed).
- Domain specialist.
- Evidence custodian.
- Data analyst.
- Independent reviewer.
- Safety/quality action owner.
- Disclosure/privacy reviewer.
- System administrator.

HAA-D-3 does not appoint statutory investigators or confer legal authority.

## Case states

REPORTED → TRIAGED → OPEN → EVIDENCE_COLLECTION → ANALYSIS → TECHNICAL_REVIEW → REPORT_DRAFT → AUTHORISED_RELEASE → ACTION_TRACKING → CLOSED.

Alternative states: ON_HOLD, RESTRICTED, REOPENED, WITHDRAWN. Every transition records actor, timestamp, reason and evidence.

## Failure and uncertainty behaviour

- Missing evidence remains missing; do not infer it.
- Conflicting testimony remains represented as competing statements.
- Unknown cause remains UNKNOWN.
- Model output remains MODEL_OUTPUT until independently reviewed.
- A recommendation is not closed because a document says it was accepted; closure requires effectiveness evidence.


## Federated capability relationships

- JARYAN may orchestrate authorised workflow transitions through a versioned task contract; it does not decide investigative findings.
- KAAVAAK may support source discovery, especially for aviation/aerospace cases; discovery is not evidence acceptance.
- SAEQE may provide governed continuity, memory and cross-project navigation; case evidence remains owned by HAA-D-3.
- SHEED may render timelines, graphs and dashboards from authorised snapshots; views never replace case records.
- EKTA may provide general engineering reference knowledge; references must be versioned and applicability-reviewed.

All integrations are proposed until interface contracts, access controls, provenance and acceptance tests exist.
