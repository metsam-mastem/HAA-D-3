# HAA-D-3 Evidence, Provenance and Custody Policy

**Document ID:** HAA-D-3-DOC-EVD-0001  
**Version:** 0.1.0  
**Status:** PROPOSED BASELINE

## Evidence classes

- Physical: objects, components, materials and scene records.
- Digital: logs, sensor streams, images, video, telemetry and software traces.
- Documentary: manuals, maintenance records, procedures, design records and reports.
- Testimonial: witness/operator/maintainer statements with attribution and context.
- Analytical: measurements, calculations, simulations and model outputs.

## Minimum evidence record

```json
{
  "evidence_id": "HAA-D-3-EVD-000001",
  "case_id": "HAA-D-3-CASE-000001",
  "evidence_type": "digital",
  "description": "Synthetic example only",
  "source_reference": "urn:example:source",
  "collected_at": "2026-12-02T00:00:00Z",
  "source_time": null,
  "collected_by": "role-id",
  "collection_method": "documented method",
  "integrity": {
    "algorithm": "SHA-256",
    "digest": "example-placeholder-not-a-real-hash"
  },
  "custody_events": [],
  "classification": "RESTRICTED",
  "epistemic_status": "DOCUMENTED",
  "transformations": []
}
```

This is an illustrative structure, not a validated production schema.

## Custody and transformation

Every transfer, access, copy, redaction, conversion, analysis or export records actor/role, timestamp, purpose, input/output identifiers, tool/version, integrity result and authorisation. Preserve the original and make derived copies explicit.

## Disclosure

Access and publication are governed by applicable law, authority, privacy, safety-information protection and case-specific policy. Aviation safety-investigation records may be subject to special protection under ICAO Annex 13 and national/EU implementation. Do not assume one disclosure rule applies to every sector.

## Analytical integrity

A simulation, AI-generated summary, statistical association or graph projection is analytical material. It must identify method, inputs, assumptions, validation status and limitations. It cannot replace original evidence or investigator findings.
