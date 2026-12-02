# ADR-0002 — HAA-D-3 Accident and Incident Learning Domain Realignment

**Status:** Accepted by explicit project-owner direction  
**Date:** 2026-12-02  
**Decision owner:** Project owner  
**Supersedes:** Previous Neural Odyssey-only product framing for future project direction; does not erase historical work.

## Context

The repository's current README and architecture describe an interdisciplinary Neural Odyssey research-to-cinema system. The owner has explicitly assigned the HAA-D-3 / HAD3 naming family to accident-related meaning and requested a technically grounded naming and domain structure.

## Decision

1. Retain the repository slug HAA-D-3; do not invent an acronym expansion.
2. Set the current target domain to accident and incident investigation, hazard learning and recurrence prevention.
3. Treat HAD3 as a candidate alias only; no separate repository has been verified.
4. Preserve the existing Neural Odyssey code, research, scenes and media pipeline as a legacy capability set.
5. Do not claim the existing code implements accident investigation.
6. Use a domain-neutral core with sector-specific regulatory profiles.
7. For aviation-specific workflows, consult ICAO Annex 13 / Doc 9756 and applicable national/EU law. Do not generalise aviation rules to other domains.
8. Use a safety-learning orientation; do not assign legal blame or liability.

## Consequences

- The new domain baseline in `docs/18-incident-learning/` becomes the target product direction.
- Existing charter/product/knowledge docs must be marked legacy or superseded and progressively reconciled.
- The current runtime remains preserved until a tested migration plan exists.
- Incident-domain implementation starts with synthetic evidence and contract tests.
- Qualified domain experts and lawful authority are mandatory before any real-case pilot.

## References

- ICAO, [Annex 13 — Aircraft Accident and Incident Investigation](https://www.icao.int/safety/AIG/documents).
- ICAO, [Doc 9756 — Manual of Aircraft Accident and Incident Investigation](https://www.icao.int/safety/airnavigation/AIG/Documents/9756_p1_cons_en.pdf).
- EASA, [Understanding aircraft accident investigations](https://www.easa.europa.eu/en/light/topics/understanding-aircraft-accident-investigations-commitment-ever-safer-skies).
- EASA, [Legal and regulatory framework](https://www.easa.europa.eu/en/domains/safety-management/accident-and-incident-investigation-support/legal-and-regulatory-framework).

These are aviation references only; this ADR does not claim regulatory compliance.
