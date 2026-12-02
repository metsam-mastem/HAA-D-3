# HAA-D-3 Accident and Incident Learning — Domain Model

**Document ID:** HAA-D-3-DOC-MODEL-0001  
**Version:** 0.1.0  
**Status:** PROPOSED CANONICAL DOMAIN MODEL

## Core entities

| Entity | Meaning | Required relationships |
|---|---|---|
| Occurrence | Accident, incident, near miss or safety-significant event | has events, evidence, hazards and case |
| Case | Governed investigation/learning unit | has scope, authority, status and reviewers |
| Event | Time-bounded action or state change | precedes/follows other events; supported by evidence |
| Hazard | Condition with potential for harm or loss | associated with controls and risk assessment |
| Threat | Mechanism or condition that can activate a hazard | may lead to event sequence |
| Barrier / Control | Preventive, mitigative or recovery measure | has design, status and performance evidence |
| Evidence Item | Physical, digital, documentary, testimonial or analytical record | supports or contradicts claims |
| Statement | Attributed account or assertion | linked to source, author/role and time |
| Hypothesis | Candidate explanation to be tested | supported/contradicted by evidence |
| Factor | Immediate, contributing or systemic condition | linked to events and hypotheses |
| Finding | Reviewed conclusion within stated scope | supported by evidence and method |
| Recommendation | Proposed safety or corrective action | addresses finding/hazard |
| Action | Assigned corrective/preventive task | owner, due date, status and effectiveness evidence |
| Lesson | Reusable learning statement | linked to cases, sources and applicability |
| Review | Independent technical/ethical/legal review record | records scope, reviewer and outcome |

## Evidence and epistemic classes

OBSERVED, REPORTED, DOCUMENTED, MEASURED, REPRODUCED, MODEL_OUTPUT, HYPOTHESIS, INTERPRETATION, FINDING, DISPUTED, UNKNOWN, SUPERSEDED.

These classes are not a confidence score. If confidence is used, its method and scale must be separately defined.

## Relationships

OCCURRENCE_HAS_EVENT; EVENT_PRECEDES_EVENT; EVIDENCE_SUPPORTS_STATEMENT; EVIDENCE_CONTRADICTS_STATEMENT; HAZARD_MAY_CAUSE_OCCURRENCE; CONTROL_MITIGATES_HAZARD; FACTOR_CONTRIBUTES_TO_EVENT; HYPOTHESIS_EXPLAINS_EVENT; FINDING_DERIVED_FROM_EVIDENCE; RECOMMENDATION_ADDRESSES_FINDING; ACTION_IMPLEMENTS_RECOMMENDATION; LESSON_DERIVED_FROM_CASE.

Relationships are typed assertions with provenance, not proof by themselves.

## Identifier grammar

`HAA-D-3-<CLASS>-<NNNNNN>`

Initial classes:
- OCC — occurrence
- CASE — investigation case
- EVT — event
- HAZ — hazard
- EVD — evidence item
- STM — statement
- HYP — hypothesis
- FAC — contributing factor
- FND — finding
- REC — recommendation
- ACT — corrective/preventive action
- LSN — lesson
- REV — review record

IDs are stable and never reused. This grammar is proposed; it requires registry validation before runtime use.

## Required provenance fields

Every evidence-derived record includes source ID, collection method, collector, collection time, source time, integrity metadata, custody/access history, classification, transformation history and epistemic status. Missing values must be explicitly null/unknown rather than guessed.
