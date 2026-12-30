# Numerology engine: rule review and validation checklist

This is a review checkpoint, not a claim that every school-specific rule has been
fully verified. Calculation code and interpretation content are kept separate.

## Source documents reviewed
- Mobile Numerology Class 1: DOB arithmetic, Lo Shu, number friendship chart.
- Mobile Numerology Class 2: mobile-total selection and Shubh/Ashubh/Sum Yog.
- Mobile Numerology Class 3: adjacent pair lists, repeated digits, compounds,
  mobile cover colours, charging directions, wallpaper suggestions and FAQs.
- Mobile Numerology Class 4: Vedic-grid and planetary-combination interpretations.
- Mobile Wallpaper Manifestation bonus: image/intention themes (image-only PDF).
- Yantras bonus: nine planetary yantra labels.

## Implemented calculation conventions
1. DOB is accepted as ISO YYYY-MM-DD and validated as a real calendar date.
2. Birth/Moolank is the day-of-month digit sum reduced to 1–9.
3. Destiny/Bhagyank is the sum of every digit in DDMMYYYY reduced to 1–9.
4. Lo Shu counts digits 1–9 from DDMMYYYY; zero is counted separately and is
   not placed in a Lo Shu cell. Repeated digits are retained as counts.
5. Chaldean name mapping is A/I/J/Q/Y=1, B/K/R=2, C/G/L/S=3,
   D/M/T=4, E/H/N/X=5, U/V/W=6, O/Z=7, F/P=8. Compound total is preserved
   alongside the single-digit root. No Pythagorean mapping is mixed in.
6. House number keeps the digit string's numeric compound and its root.
7. Personal year uses day + month + target year, with the arithmetic shown in
   the result; master-number preservation is not silently applied.
8. Indian mobile analysis requires 10 digits. Country code is excluded from
   adjacent pair scanning. Full digit sum and reduced root are both returned.
9. Pair classification uses the explicit Class 3 good, neutral and bad lists.
   Unknown pairs are marked "unlisted", never silently called neutral.
10. Repeated digits are surfaced separately from adjacent pair classification.

## Conflicts requiring owner/numerologist decision
- Pair 21: Class 2 calls it Shubh Yog (page 6); Class 3 lists it as neutral
  (page 7). Current code follows the Class 3 neutral list. Please confirm.
- Class 1's friendship chart has overlaps and omissions (for example, some
  numbers appear in more than one relationship column). Current screening
  reports the union of enemy/extreme-enemy values and does not pretend the
  table is mathematically exclusive.
- Class 2 examples use labels that do not always align with Class 3's
  classifications. Class 3's explicit pair lists are the current source of
  truth for pair status, pending your approval.
- Class 1 page 36's DOB/Lo Shu example appears inconsistent with its displayed
  date. Code counts the actual DOB digits, not the pictured grid.
- Class 1's mobile total selection and Class 2's preference rule can conflict
  when a preferred number is not missing from the Lo Shu grid. Current code
  returns preferred totals and missing digits separately; it does not auto-pick
  a number or invent a personalised recommendation.
- Compound numbers (e.g. 14 reducing to 5) are distinct from adjacent mobile
  pairs (14/41). The engine intentionally keeps these fields separate.

## Not yet implemented
- Complete pair-by-pair interpretation catalogue and Class 4 Vedic-grid yogas.
- Repeated sequences of 3+ digits beyond the current source-level status tags.
- Personalised mobile-number ranking against the user's stated goal.
- Wallpaper generation and intention-specific artwork.
- Lucky colour/number recommendations and full paid report narratives.
- Name/house compound interpretation library and year-by-year forecast chapters.
- PDF renderer and visual QA.

## Safety and editorial policy
Course materials sometimes associate mobile combinations with serious medical,
fertility, accident, criminal or relationship outcomes. Those are not reliable
diagnoses or forecasts and must not be stated as facts. We will not include
self-harm claims, disease predictions or instructions to avoid medical care.
Reports should frame numerology as a traditional reflective belief system and
recommend professional advice for health, legal or financial matters.

## Owner validation requested
Please review the five decisions listed in the user-facing validation request:
pair 21 classification, DOB/Lo Shu convention, number friendship conflicts,
mobile total selection priority, and whether mobile number analysis uses all
10 digits for the total but adjacent pairs across all 10 digits. Do not publish
the final paid report until these are approved.
