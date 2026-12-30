# Numerology engine — implementation notes

## Scope and method boundaries
This module is a deterministic calculation layer, not an AI-generated calculator.
It implements DOB-derived Birth/Bhagyank, a Lo Shu grid, Chaldean name values,
house-number roots, personal-year arithmetic, and the first mobile-number
screening pass.

## Source review
Reviewed the six user-uploaded PDFs: Mobile Numerology Classes 1–4, Mobile
Wallpaper Manifestation, and Yantras bonus. Key rules were extracted from:
- Class 1: number meanings, birth/destiny arithmetic, friendship table, Lo Shu.
- Class 2: mobile total preference, Shubh/Ashubh/Sum Yog examples.
- Class 3: preferred totals, adjacent-pair categories, repeated digit guidance,
  number compounds, wallpaper themes, case studies and FAQs.
- Class 4: Vedic grid and planetary combinations.
- Wallpaper guide: intention categories and visual motifs.
- Yantras guide: planetary yantra categories.

The source notes are not internally uniform. For example, some digits appear in
more than one friendship category, and Class 2 and Class 3 vary in their mobile
screening rules. The engine therefore preserves explicit pair lists and returns
raw findings; it does not claim a single authoritative "perfect" mobile number.
Human review is required before publishing a recommendation.

## Safety and interpretation
The course PDFs include claims linking number combinations to illness, death,
fertility, legal trouble, accidents and other serious outcomes. Those claims
must not be surfaced as factual diagnoses or predictions. The product may
describe these only as traditional symbolic interpretations with a clear
disclaimer, and must never recommend medical, legal or financial decisions from
numerology.

## Planned layers
1. Validate calculations with golden examples and independent review.
2. Add reviewed interpretation content (original paraphrase, not slide copying).
3. Add a free summary vs paid full report policy.
4. Add report renderer and original, personalised wallpaper generation.
5. Keep Astrology, Vastu and Tarot engines in separate app-agnostic modules.
