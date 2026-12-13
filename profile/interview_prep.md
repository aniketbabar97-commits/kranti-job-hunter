# SAP Commerce interview prep (for Kranti)

Source: research 13.12.2026 (posting analysis, public interview-question lists). Answer only from your own real experience.

## Questions that come up (SAP Commerce / Hybris)
- items.xml: deployment tag, `autocreate`, `redeclare`, `partOf`; collections vs relations; index and unique attributes.
- Speed up a large ImpEx import (batch size, `impex.legacy.mode`, disable interceptors/validators where safe).
- Cronjobs: configure, abort, composite cronjobs.
- Business processes: process.xml transitions, consignment process, order-to-ERP flow.
- Cart: merging, custom promotion conditions/actions.
- Solr: add an attribute and a facet end to end; full vs update index.
- OCC: flow, OAuth2 security, extending a DTO/populator.
- Interceptors: types (init defaults, prepare, validate, remove, load) with a use case each.
- B2B vs B2C site setup, catalog versions, CMS/WCMS basics.
- Checkout step flow; payment and ERP hand-over.
- Testing: JUnit, integration tests, TDD ("test first" appears in postings).
- CCv2: build/deploy cycle, manifest.json, environments, hot-fix process.

## Practice tasks (do one per evening)
1. Custom item type + interceptor + ImpEx seed data.
2. Expose it via OCC.
3. Add a Solr facet.
4. Write and schedule a cronjob.
5. Write a JUnit test for a service.

## Be ready to say in 30 seconds (true facts only)
- Years on SAP Commerce, CCv2 vs on-prem, headless OCC work at Rockwell, PIM-to-Hybris pipelines (Profisee, Hotfolders, DataHub), ERP/MDM integrations, SAP Certified Commerce Cloud Developer.
- Gaps, stated plainly: no production-scale Spartacus yet (if still true); German B1.

## Salary (research, Germany, 2025-26; indicative)
- Employee: mid about 60-80k, senior/lead about 80-115k (one posting: 85-115k lead). Her current ask is about 60k brutto.
- Freelance: about 750-900 EUR/day for senior with CCv2/Spartacus/S4 integration (median about 800 on fratch.io).
