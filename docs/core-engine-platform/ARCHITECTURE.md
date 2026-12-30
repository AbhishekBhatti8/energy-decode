# Energyy Core Engine Platform — Architecture

Status: approved target architecture; implementation is incremental.

## Goals

Build reusable, independently testable spiritual-domain engines that can serve:
- Energyy Decode (existing website)
- A future astrologer marketplace
- Future third-party/API customers

The engine platform is a separate product boundary. Website-specific accounts, bookings, payments, subscriptions, customer support, marketplace operations and branding do not belong in the engines.

## Repository strategy

Target repository: `AbhishekBhatti8/energyy-core-engines`

This document is maintained in the existing `energy-decode` repository until the new repository is created. No existing code is moved or deleted as part of this planning step.

Suggested layout:

```text
energyy-core-engines/
  packages/
    energyy-engine-contracts/
    energyy-astrology/
    energyy-numerology/
    energyy-tarot/
    energyy-vastu/
    energyy-astro-vastu/
    energyy-reporting/
  services/
    api-gateway/
  tests/
    contract/
    integration/
  docs/
  pyproject.toml
```

Each engine package owns its domain logic, input/output schemas, validation, tests, documentation and dependency declaration. API adapters are separate from calculation code.

## Independence rules

1. Engine packages must not import from a website's `backend/app` or frontend.
2. Engine packages must not own customer accounts, payments, bookings or website-specific persistence.
3. Each engine exposes a documented Python interface and versioned JSON API contract.
4. Each engine has unit tests and can be tested without starting the website.
5. Cross-engine composition happens through explicit contracts. Astro-Vastu consumes versioned Astrology and Vastu result contracts; it does not reach into their private implementation.
6. AI may explain verified structured results but must not fabricate astronomical positions, geometric measurements, selected cards or numerology calculations.
7. Dependencies and licences must be reviewed and pinned. Calculation settings and traditions/method variants must be explicit in requests and results.
8. API authentication, tenant identity, rate limits, usage metering and audit events belong at the API/service boundary, not inside pure calculation functions.

## API principles

- Prefix public endpoints with `/api/v1`.
- Use Pydantic request/response models and stable error formats.
- Include engine name, engine version, calculation method/settings and request ID in responses where appropriate.
- Keep customer PII out of logs.
- Use server-to-server credentials. Never expose central engine API keys in browser JavaScript.
- Maintain backwards compatibility within a major API version; publish breaking changes under a new version.

Initial endpoint families:
- `POST /api/v1/astrology/chart`
- `POST /api/v1/astrology/dasha`
- `POST /api/v1/numerology/profile`
- `POST /api/v1/numerology/mobile-analysis`
- `POST /api/v1/tarot/readings`
- `POST /api/v1/vastu/plan-analysis`
- `POST /api/v1/vastu/mandala`
- `POST /api/v1/astro-vastu/analysis`
- `GET /health` and `GET /api/v1/engines`

## Application boundaries

### Energyy Decode
Owns its own frontend, customer workflow, service catalogue, prices, payment state, consultations and report delivery. It consumes engine APIs.

### Astrologer marketplace
Owns customer and astrologer accounts, onboarding/verification, availability, bookings, chat/calls, payments, commissions, courses, reviews, disputes and marketplace administration. It consumes engine APIs.

### Core engine platform
Owns calculations, domain-specific structured outputs, engine versioning, interpretation primitives and reusable report-generation capabilities. It does not own either website's customer identity or marketplace transactions.

## Data and privacy

- Keep each application's customer records logically isolated.
- Send only the minimum input required for a calculation.
- Avoid retaining birth details or uploaded floor plans in the engine service unless a documented feature requires it.
- Use opaque request IDs and tenant IDs for metering and audit.
- Store files in private storage through an application-controlled workflow.
- Document retention, consent, deletion and access controls before production use.

## Deployment approach

Start with one core-platform API deployment hosting multiple independent packages to control cost. Keep package and service boundaries clean so an engine can later be extracted into its own repository and deployment without changing its public contract.

Do not create a separate server per engine until load, reliability or commercial isolation justifies it.
