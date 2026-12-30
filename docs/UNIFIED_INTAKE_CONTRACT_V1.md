# Energyy Decode — Unified Intake Contract v1

## Purpose and status

This document defines request contracts for Astrology, Vastu, Astro-Vastu,
Numerology and free Tarot readings. Tarot is part of the new platform; the existing
per-minute ChatWithClient consultation remains a separate paid channel.

The Pydantic models currently validate request shapes only. They do not create
customer records, save drafts, accept files, initiate payment or send reports.
The API must not imply that a customer's request has been submitted until
persistence is implemented.

## Shared customer fields

- Full name.
- At least one contact method: email or Indian WhatsApp number.
- Preferred language: English, Hindi or Hinglish.
- Optional primary concern.
- Required privacy/data-processing consent.
- Separate optional marketing consent, default false.

Do not collect marketing consent as a condition of using a service. Do not ask
for full residential street address in the initial enquiry unless a later
service requirement makes it necessary.

## Astrology

Required:
- Date of birth.
- Birth city and country.
- Birth-time accuracy: exact, approximate or unknown.
- Birth time only when exact or approximate.
- Consultation topic and optional specific questions.

If birth time is unknown, do not fabricate it. The eventual calculation and
report must clearly disclose limitations to time-sensitive chart elements.

## Vastu

Required:
- Property type and status.
- City and country.

Optional:
- Dimensions, number of floors, north bearing in degrees, floor-plan availability,
  owned/rented status and areas of concern.

Floor-plan files are not embedded in the JSON intake payload. They will use a
separate authenticated upload flow with server-side file validation.

## Astro-Vastu

Includes the Vastu property details plus the primary resident's birth details.
Up to four additional residents can be included for family-level analysis.
Property assessment and natal-chart assessment must remain distinct calculation
steps before any combined interpretation.

## Numerology

Two confirmed products:
- Mobile analysis: ₹499; date of birth and mobile number required.
- Complete numerology report: ₹999; date of birth and birth/current name required.
  The complete report includes mobile-number analysis and a ten-year personal-year
  forecast when the required inputs are supplied.

The mobile number is not mandatory for the complete report at intake; the customer
can add it to receive the included mobile analysis. Do not charge twice for the
same mobile-number analysis.

Name-only and house-only products are not enabled in this contract because their
final prices and fulfilment rules have not been confirmed.

## Privacy and upload handling

- Privacy consent is required; marketing consent is separate and optional.
- Extra request fields are rejected to reduce accidental over-collection.
- Do not log request bodies or sensitive birth/property data.
- Uploaded files must use the existing server-side validation rules: JPEG, PNG,
  WEBP or PDF; 10 MiB maximum per file; no more than 10 files per submission.
- Files and reports stay private in the dedicated Energyy Decode Google account.
- Start the three-calendar-month retention period after successful report delivery,
  not at initial upload.
- No public upload or download route until authentication, ownership checks,
  metadata persistence and deletion scheduling are implemented.

## Next implementation milestones

1. Add authenticated/durable submission persistence and a draft/resume identifier.
2. Add secure floor-plan upload association to a submission.
3. Add product-specific frontend forms and accessibility/mobile validation.
4. Connect numerology fulfilment to the existing calculation and PDF modules.
5. Add payment order creation, signature verification and idempotent webhook handling.

## Freemium product model

Every service pillar must provide useful free functionality before offering a paid
upgrade. Free experiences should be complete enough to be genuinely useful and
encourage repeat visits; they must not be artificial paywall teasers.

| Service | Free experience | Paid upgrade |
|---|---|---|
| Astrology | Basic Kundli, planetary positions, Rashi, Nakshatra, Dasha overview, daily horoscope and basic matchmaking | Detailed Kundli/compatibility PDF, deeper Dasha interpretation and consultation |
| Numerology | Moolank, Bhagyank, Chaldean name number, Lo Shu grid and basic yearly number | Personalised complete report, detailed name analysis, remedies and ten-year forecast |
| Mobile numerology | Compound/root total and basic pair observations | Detailed analysis, candidate-number comparison and personalised recommendation |
| Vastu | Direction finder, 8/16-direction grid and basic room-direction guidance | Floor-plan review, room-by-room report and tailored remedies |
| Astro-Vastu | Basic property direction assessment and limited birth-number/astrology overview | Integrated property and birth-chart analysis with detailed report |
| Tarot | Daily card, one-card and three-card readings with useful interpretations | Personalised consultation and detailed downloadable reading |

## Free Tarot request contract

The free Tarot request is anonymous and does not require a customer account,
email address, phone number or paid-service intake form. It accepts reading type
(daily card, one card or three cards), optional topic/question and language.
The current validation endpoint does not yet draw cards or return interpretations.
Card randomisation, deck metadata, no-reversal policy, daily draw identity and
interpretation content must be implemented and tested separately.

## Repeat-visit content

Plan free daily/weekly experiences such as daily Tarot, daily horoscope and
Panchang, daily number, personal month/year updates, festival calendar, and
regularly refreshed spiritual reference content (mantras, Chalisa, kathas and
educational Vastu/astrology/numerology articles). Content publishing remains
subject to human review and approval.
