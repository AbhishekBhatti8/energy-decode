# Migration and Preservation Plan

## Non-negotiable preservation rules

- Existing repository: `AbhishekBhatti8/energy-decode`.
- Current working branch for changes: `dev`.
- Do not modify or merge into `main` without explicit approval.
- Do not delete, rename or move existing working files during initial platform setup.
- Keep the current Railway backend and Netlify frontend running while migration is in progress.
- Preserve existing numerology modules, tests, intake schemas, report/PDF utilities, Google Drive OAuth and storage integration.
- Treat current API routes as compatibility surfaces until replacement routes have been tested.

## Current known implementation baseline

The existing backend has:
- FastAPI application and health endpoint.
- Numerology primitives and APIs for preview, mobile comparison and personal-year forecast.
- Intake validation schemas for Astrology, Vastu, Astro-Vastu, Numerology and Tarot.
- Tarot request validation only; card draw and interpretation are not yet implemented.
- Google Drive OAuth and private storage adapter; API authentication was verified. Specific customer/report folder access and upload workflows remain to be verified.
- Report enrichment/PDF utilities and tests, but not a complete shared report product.
- No complete Astrology calculation engine, Vastu analysis engine or Astro-Vastu integration engine.

This baseline must be re-audited before code migration; do not assume a schema means an engine is implemented.

## Safe migration phases

### Phase 0 — Freeze and inventory
1. Record the current `dev` head and current `main` head.
2. Inventory files, endpoints, tests, dependencies, environment variables and deployment settings.
3. Run or inspect existing tests and record baseline results.
4. Identify code ownership: engine logic versus website/application logic.
5. Make no destructive changes.

### Phase 1 — Create the new repository
1. Create `AbhishekBhatti8/energyy-core-engines` as a separate GitHub repository.
2. Start with a documented default branch and a protected stable branch policy.
3. Add the architecture, contribution, licensing and security documents.
4. Add package scaffolding and CI before migrating business logic.
5. Keep the existing repository unchanged except for this migration documentation.

### Phase 2 — Extract existing Numerology safely
1. Identify pure reusable Chaldean, Lo Shu, mobile and forecast logic.
2. Move/copy it into an independent package while preserving behaviour.
3. Keep compatibility adapters in the existing website backend.
4. Run the existing numerology tests against the extracted package.
5. Add contract tests and compare old/new outputs on fixed test vectors.
6. Do not remove the old implementation until parity is demonstrated and the website consumes the new package/API successfully.

### Phase 3 — Build remaining engines independently
- Vastu: geometry, orientation, 8/16-direction grids, 32 Devta mapping and floor-plan observations.
- Tarot: canonical 78-card data, upright-only meanings, auditable random draw, spreads and topic interpretations.
- Astrology: verified astronomical calculations, explicit ayanamsa/house system/timezone settings, chart and Dasha calculations.
- Astro-Vastu: composition of versioned Astrology and Vastu outputs.
- Reporting: shared report contracts, templates and PDF generation.

Each engine requires independent tests, documented methods, fixtures and versioning.

### Phase 4 — API and first consumer
1. Expose versioned APIs from the core platform.
2. Add service-to-service authentication, tenant keys, rate limits and usage metering.
3. Integrate Energyy Decode as the first consumer.
4. Preserve existing endpoints until new routes are proven in production.

### Phase 5 — Marketplace consumer
1. Create a separate marketplace repository and application backend.
2. Keep marketplace accounts, astrologer profiles, booking, payments, chat, calls, courses and commissions in the marketplace.
3. Consume shared engine APIs only through documented contracts.
4. Keep marketplace customer data isolated from Energyy Decode.

## Rollback strategy

- Keep the existing Railway deployment intact until the new platform passes staging tests.
- Use feature flags or configuration to switch API consumers gradually.
- Retain compatibility routes and old package versions during migration.
- Roll back the consumer configuration if parity or availability checks fail.
- Never delete the original engine implementation until the new consumer has passed acceptance tests and production verification.

## Definition of done for an extracted engine

- Independent package install/import works.
- Documented input/output schemas and method settings.
- Unit, edge-case and contract tests pass.
- No imports from either website repository.
- No website-specific account/payment/storage dependencies.
- Versioned API and OpenAPI documentation available.
- Security/privacy review completed.
- At least one consuming application verified end-to-end.
