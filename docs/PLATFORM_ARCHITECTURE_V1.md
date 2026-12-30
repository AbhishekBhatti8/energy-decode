# Energyy Decode — Platform Architecture v1

## Product direction

Energyy Decode is planned as a mobile-first spiritual tools and consultation platform. Articles support discovery and education, while interactive tools are the primary product experience.

The first four product pillars are:

1. Astrology — birth chart/Kundli, planetary positions, Ascendant, Rashi, Nakshatra, Vimshottari Dasha, matching and interpretive reports.
2. Numerology — Chaldean name analysis, birth and destiny numbers, Lo Shu grid, mobile and house number analysis.
3. Tarot — daily card, one-card and three-card readings, topic-based spreads and reflective interpretations. Reversed cards are not used.
4. Vastu — direction finder, 8/16-direction grid, room/entrance observations and floor-plan analysis.

Articles, guides and spiritual reference content remain an important supporting content hub. Paid consultations and personalised PDF reports are planned offerings.

## Architecture principles

- Keep calculation logic deterministic, testable and independent of AI-generated interpretation.
- Keep reusable engines independent of brand, customer accounts, payments, report design and marketing.
- Make the engines usable as versioned packages by application backends first.
- Add a hosted API layer later so external applications can consume selected capabilities with API keys, quotas and paid plans.
- Keep user-facing product orchestration, authentication, payments and report delivery in the Energyy Decode application/backend.
- Require human approval before automated content is published.
- Do not expose secrets or private customer data in the frontend or source repository.

## Proposed repositories

### 1. Public website — existing repository

Repository: `energy-decode`

Responsibilities:
- Public brand website and responsive product UI.
- Service and article discovery.
- Free tools and paid report/consultation entry points as they are implemented.
- Google sign-in entry point when account-based features are introduced.

### 2. Reusable calculation engines — planned separate repository

Proposed repository name: `energyy-core-engines`

Suggested monorepo structure:

```text
energyy-core-engines/
  packages/
    astrology-engine/
    numerology-engine/
    tarot-engine/
    vastu-engine/
    shared-schemas/
  api/
    public-api/
  docs/
  tests/
```

The calculation packages should initially be independently testable and installable by a Python backend. The API service can later expose a curated subset of those same package functions. Avoid duplicating calculation logic between package and API implementations.

### 3. AI/content automation — existing separate repository

Repository: `energyy-decode-ai-automation`

Responsibilities:
- N8N workflows and content automation.
- Admin/operations dashboard.
- Research and draft generation workflows.
- Human approval and publishing handoff.

## Application architecture

```text
Mobile / Desktop Browser
          |
          v
React + Vite public application
          |
          v
FastAPI application backend
   |       |        |        |
   v       v        v        v
Auth   Product    Payments  Reports
       services
          |
          v
Versioned core calculation packages
  Astrology | Numerology | Tarot | Vastu
          |
          v
PostgreSQL + private report/file storage

Future external API customers
          |
          v
API gateway / API-key and usage billing
          |
          v
Same versioned core calculation packages
```

## Identity and data handling

- Visitors should be able to explore public pages before signing in.
- Google OAuth can be introduced when a user wants to run, save or revisit a tool result.
- Never ask users to provide their Google password; use the OAuth provider flow.
- Collect only the data needed for the selected tool.
- Ask for partner birth details only when matching is requested.
- Make saving personal results an explicit user choice.
- Provide clear privacy, consent, data export and deletion processes before production launch.
- Keep private reports and uploaded floor plans access-controlled.

## Payments

Razorpay is the planned payment provider for the first Energyy Decode services. Current customer-facing Payment Link URLs are recorded in `PAYMENT_LINKS.md`.

For the first release, a hosted Payment Link can be used as a simple payment route. For an integrated checkout later:
- Create payment orders on the backend.
- Verify payment signatures on the backend.
- Process webhooks idempotently.
- Never trust a frontend-only success message as proof of payment.
- Store secrets only in backend environment variables or a secrets manager.

API monetisation is a later phase:
- API keys per customer/application.
- Usage metering by endpoint/operation.
- Rate limits and monthly quotas.
- Subscription and/or pay-as-you-go plans.
- Billing, usage dashboard, revocation and abuse controls.
- Versioned API contracts and a published deprecation policy.

## Suggested implementation phases

### Phase 1 — foundation
- Confirm repository ownership and create the separate core-engine repository.
- Define shared request/response schemas and error conventions.
- Add test conventions, licensing review checklist and versioning policy.
- Add payment-link routing to relevant service pages only after the associated service and price details are confirmed.

### Phase 2 — first working tools
- Implement one small, well-scoped numerology capability as the first engine vertical.
- Add unit tests and documented examples.
- Build the backend adapter and frontend flow.
- Validate privacy and result persistence choices.

### Phase 3 — remaining engines and reports
- Add Tarot, Vastu and Astrology in independently testable modules.
- Add PDF generation, secure report access and payment fulfilment.
- Review calculation sources, accuracy, licences and commercial-use rights before adopting external code or datasets.

### Phase 4 — external API product
- Add API authentication, quotas, metering and billing.
- Publish API documentation, terms, versioning and support process.
- Offer paid plans only after reliability, security and operational costs are understood.

## Important boundaries

- Astrology calculations should use a documented astronomical/ephemeris source and validated settings; an LLM must not invent planetary positions or Dasha dates.
- Numerology outputs should be reproducible and clearly state the selected Chaldean conventions.
- Tarot draws should be stable for a user/session or day where the product promises a daily draw; the randomisation rules should be testable.
- Vastu tools should clearly state the direction convention, bearing input and grid methodology.
- Interpretations and traditional remedies should be framed as guidance, not guaranteed outcomes or a substitute for professional advice.
- No API pricing, calculation accuracy claim or launch date is committed in this architecture note.
