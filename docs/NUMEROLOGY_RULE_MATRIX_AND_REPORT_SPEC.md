# Numerology rule matrix and report specification

Status: implementation specification for review. This document separates source rules by class; it is not a claim that all calculations or interpretations are already implemented.

## Source register

| Source | Pages | Subject | Engine/report layer |
|---|---:|---|---|
| Class 1 | 29-32, 36-38, 45-50, 51-53 | Moolank, Bhagyank, friendship, Lo Shu, missing digits, conceptual totals | Birth profile and Class 2 inputs |
| Class 2 | 4-41 | Mobile total selection; Shubh/Ashubh/Sum Yog catalogue | Class 2 selection + Class 2 pair catalogue |
| Class 3 | 4-24, 43-48, 50-59 | Mobile validation, adjacent combinations, repeats, compounds, total meanings, practical suggestions | Class 3 mobile quality analysis |
| Class 4 | 3-62 | Vedic grid, Anka Yuti, Virodh, Chakor Drishti, Trikon, diagonal, angular, quadrangle | Independent Vedic-grid analysis |
| Wallpaper Manifestation | 1-50 | Visual intention/wallpaper library | Optional report recommendations |
| Yantras Bonus | 1-9 | Nine planetary yantra references | Optional remedies library |

## Rule matrix

### Class 1: birth profile and Lo Shu

| Rule | Source | Deterministic treatment | Output |
|---|---|---|---|
| Moolank | Class 1 p.30 | Sum day digits and reduce to 1-9 | Compound and root |
| Bhagyank | Class 1 p.30 | Sum every digit of full DOB, including century digits, then reduce | Compound and root |
| Lo Shu grid | Class 1 pp.33-38, 40-42 | Count all DOB digits in DDMMYYYY; keep repetitions; zero separately, not as a cell | 3x3 grid, counts, missing and repeated |
| Friendship | Class 1 pp.31-32 | Store lucky, enemy, extreme enemy and neutral as separate source sets for each root | Raw source categories |
| Lucky set | Class 1 pp.46-47 | Intersection of Moolank and Bhagyank lucky sets | Common lucky numbers |
| Unlucky set | Class 1 pp.48-49 | Union of enemy and extreme-enemy sets for Moolank and Bhagyank | Combined avoid set, preserving source provenance |
| Universal classes | Class 1 p.45 | Beneficial 1,3,5,6; neutral 2,9; malefic 4,7,8 | Reference classification |
| Exception DOB dates | Class 1 p.37 | Flag dates listed 1-10, 20, 30 for human review; do not invent exception logic absent from slides | Review flag |

Important: the friendship chart contains overlapping and incomplete categories. Do not force exclusivity or silently move a number from one category to another. Preserve raw entries and show overlap warnings.

### Class 2: mobile total selection (not Class 3 pair validation)

| Sequence | Source | Rule | Output |
|---|---|---|---|
| 1 | Class 2 p.4 | Candidate mobile root totals are 1,3,5,6 | Candidate list |
| 2 | Class 2 p.4 | Remove any candidate that is anti to either Moolank or Bhagyank using the source friendship chart | Compatibility-filtered candidates |
| 3 | Class 2 p.4 | Prioritise a compatible lucky/balance number, especially when it is missing from the personal Lo Shu grid | Ranked missing-compatible candidates |
| 4 | Class 2 p.4 | If all 1,3,5,6 already occur in the personal grid, use conceptual numerology and the client's stated requirement | Goal-based shortlist with explanation |

Class 1 pp.50-52 gives the longer worked selection flow and examples. The Class 2 worked examples and the client's stated goal must be retained as regression fixtures. Do not select a total solely by a Class 3 adjacent-pair label.

### Class 2: Shubh/Ashubh/Sum Yog catalogue

Class 2 pages 5-41 have a separate pair catalogue with labels and descriptions. Preserve it as `class2_pair_yog`, distinct from Class 3 pair status.

| Pair | Class 2 label | Source page |
|---|---|---:|
| 12 | Shubh | 5 |
| 21 | Shubh | 6 |
| 13/31 | Shubh | 7 |
| 14/41 | Ashubh | 8 |
| 15/51 | Shubh | 9 |
| 16/61 | Ashubh | 10 |
| 17/71 | Sum | 11 |
| 18/81 | Ashubh | 12 |
| 19/91 | Shubh | 13 |
| 23/32 | Ashubh | 14 |
| 24/42 | Sum | 15 |
| 25/52 | Shubh | 16 |
| 26/62 | Ashubh | 17 |
| 27/72 | Ashubh | 18 |
| 28/82 | Ashubh | 19 |
| 29/92 | Shubh | 20 |
| 34/43 | Ashubh | 21 |
| 35/53 | Sum | 22 |
| 36/63 | Sum | 23 |
| 37/73 | Shubh | 24 |
| 38/83 | Shubh | 25 |
| 39/93 | Sum | 26 |
| 45/54 | Ashubh | 27 |
| 46/64 | Ashubh | 28 |
| 47/74 | Shubh | 29 |
| 48/84 | Ashubh | 30 |
| 49/94 | Sum | 31 |
| 56/65 | Sum | 32 |
| 57/75 | Shubh | 33 |
| 58/85 | Sum | 34 |
| 59/95 | Sum | 35 |
| 67/76 | Ashubh | 36 |
| 68/86 | Ashubh | 37 |
| 69/96 | Shubh | 38 |
| 78/87 | Shubh | 39 |
| 79/97 | Sum | 40 |
| 89/98 | Sum | 41 |

This catalogue's descriptions must be retained separately from Class 3. The label "Shubh" in Class 2 does not automatically override "neutral" in Class 3. For example, 21 is Class 2 Shubh and Class 3 neutral.

### Class 3: mobile number quality analysis

| Check | Source | Deterministic treatment |
|---|---|---|
| Total | Class 3 p.4 | Add all 10 Indian mobile digits; retain compound and root; compare root to 1,3,5,6 |
| Adjacent pairs | Class 3 pp.6-8 | Scan every adjacent two-digit window across all 10 digits (9 windows); classify against explicit Class 3 lists |
| Good pairs | Class 3 p.6 | 12, 13/31, 15/51, 25/52, 29/92, 37/73, 38/83, 47/74, 57/75, 78/87, 69/96 |
| Neutral pairs | Class 3 p.7 | 17/71, 19/91, 21, 24/42, 35/53, 36/63, 39/93, 49/94, 56/65, 58/85, 59/95, 79/97, 89/98 |
| Bad pairs | Class 3 p.8 | 14/41, 16/61, 18/81, 23/32, 26/62, 27/72, 28/82, 34/43, 45/54, 46/64, 48/84, 67/76, 68/86 |
| Doubles | Class 3 p.9 | 11 good, 22 neutral, 33 good, 44 bad, 55 good, 66 good, 77 bad, 88 bad, 99 neutral, 00 neutral |
| Triples | Class 3 p.10 | 111 caution, 222 bad, 333 good, 444 bad, 555 good, 666 good, 777 bad, 888 bad, 999 bad, 000 malefic/caution |
| Four or more repeats | Class 3 pp.11-20 | Keep the exact source sequence category and source description; do not extrapolate from double/triple rules |
| Compounds | Class 3 p.21 and p.48 | Separate compound/root evaluation from adjacent-pair status; 14/41 is disallowed as a pair but its compound 14/41 reduces to 5 and may be considered |
| Digits 2,4,8 | Class 3 p.5 | Flag consecutive occurrences for source-based review; source recommends avoiding where possible |
| Zeroes | Class 3 FAQ p.55 | Flag more than two zeroes and zero at the end |
| Foreign country code | Class 3 FAQ p.57 | Include country code only if doing an explicitly requested foreign-number total; exclude it from pair scan |
| Client symptoms | Class 3 p.4 | Record client-reported context as a separate optional field; do not infer symptoms from the number |

Unknown pairs must remain "unlisted" and require human review. Do not automatically classify them as neutral. The Class 3 mobile rules and Class 2 Shubh/Ashubh/Sum catalogue must both appear in a report as separate columns/sections where applicable.

### Class 4: Vedic Grid

| Rule | Source | Deterministic treatment |
|---|---|---|
| Vedic grid layout | Class 4 p.4 | 3-1-9 / 6-7-5 / 2-8-4 |
| Century removal | Class 4 p.5 | Remove century digits only for Vedic Grid digit entry; do not alter Class 1 full-DOB Lo Shu |
| Anka Yuti | Class 4 pp.7-19 | Evaluate source-listed planetary pairs against Vedic-grid presence |
| Virodh | Class 4 pp.20-26 | Evaluate source-listed opposition patterns independently |
| Chakor Drishti | Class 4 pp.27-35 | Evaluate the exact source-listed pattern and missing digits |
| Trikon | Class 4 pp.36-40 | Evaluate the exact source-listed three-number pattern |
| Other relationship families | Class 4 pp.41-62 | Model Kanya/Vikanya, diagonal, angular and quadrangle patterns separately as shown |

Each Class 4 pattern record should include: source page, pattern family, planet/number labels, required present digits, required missing digits (if stated), source interpretation text, and matched/not-matched status. Do not infer a match from an incomplete visual diagram.

## Regression fixtures to implement

1. Class 1 p.30 DOB 14-10-1987: Moolank 5, Bhagyank 4.
2. Class 1 p.30 DOB 07-01-1996: Moolank 7, Bhagyank 6.
3. Class 1 p.51 DOB 18-04-1997: Moolank 9, Bhagyank 3; missing 2,5,6; candidate selection example prioritises 5 over anti 6.
4. Class 1 p.52 DOB 25-03-1996: Moolank 7, Bhagyank 8; missing 4; 1 is anti; client goal decides between remaining candidates 3,5,6 with 5/6 described as lucky in the example.
5. Class 3 p.50 DOB 10-05-1992: Moolank 1, Bhagyank 9; case-study grid and stated need "overall balance".
6. Class 3 p.51 DOB 23-07-1972: Moolank 5, Bhagyank 6; common friendly 5,6; need love/marriage/relationship; example says give total 6.
7. Pair 21 must be simultaneously represented as Class 2 Shubh and Class 3 Neutral.
8. Pair 14/41 must be Class 3 bad as an adjacent combination while compound 14/41 reduces to 5 in a separate field.
9. Test all nine adjacent windows for a 10-digit mobile; test all digits for total.
10. Test repeated doubles/triples and zero count/terminal-zero separately.

## Free report specification

Free preview should be useful without disclosing the entire paid analysis:
- Moolank and Bhagyank with transparent arithmetic.
- Lo Shu grid using full DOB digits, counts and missing digits.
- Common lucky and combined enemy/extreme-enemy values, with any chart overlaps flagged.
- Basic Class 2 mobile-total eligibility and compatibility (when mobile number is provided), but not a definitive recommendation if source conflicts remain.
- Basic mobile total and high-level Class 3 pair counts; show a clear warning if a bad pair is present, without exposing the complete pair-by-pair interpretation catalogue.
- One short traditional interpretation for the birth/destiny roots.
- Scope note: symbolic numerology, not an evidence-based forecast.

## Paid personalised report specification

Paid report should add:
1. Full arithmetic audit: DOB, Moolank, Bhagyank, full Lo Shu grid and all counts.
2. Friendship chart for both roots; common lucky set; union of enemy/extreme-enemy; overlap notes.
3. Class 2 mobile-total selection with candidate-by-candidate compatibility, missing-grid priority and client-goal reasoning.
4. Class 2 Shubh/Ashubh/Sum Yog catalogue for every applicable adjacent pair.
5. Class 3 full ten-digit total and all nine adjacent pair records, repeated digits, zero placement, 2/4/8 adjacency, compounds and sequence checks.
6. Class 4 Vedic Grid with each matched pattern and source page.
7. Name numerology (Chaldean), house number and personal-year chapter when those inputs are supplied.
8. Goal-oriented synthesis (career/business, money habits, relationships, education, communication, spiritual interests) using source descriptions as reflective themes.
9. Optional wallpaper, mobile case colour, charging direction and yantra references as a separate remedies appendix.
10. Clear source-traceability appendix and report generation date.

## Mobile numerology remedies: wallpapers and yantras

The Mobile Wallpaper Manifestation bonus and Yantras bonus are part of the mobile numerology remedies layer, not unrelated extras. They should be available in both report tiers at different levels of detail:

- Free preview: show a small number of relevant remedy categories and a sample wallpaper/yantra suggestion when the source mapping is clear.
- Paid report: include the complete applicable wallpaper/intention suggestions, mobile case colour, charging direction, and relevant planetary yantra references. Explain the source mapping (for example, Moolank or the identified number pattern) beside each suggestion.
- Keep remedies distinct from the deterministic number score. A wallpaper or yantra must not change a mobile candidate's Class 2 or Class 3 ranking.
- Store source provenance for every suggestion. The wallpaper PDF is image-led; inspect each page before assigning its exact intention or planetary association. The Yantras PDF contains nine planetary yantra references.

## Customer-facing language and safety

Use a visible note such as:

"These interpretations are based on traditional numerology course material and are indicative, belief-based observations only. They are not scientifically validated predictions and should not be treated as certainty."

The source catalogue contains serious associations, including health, fertility, accidents, family, death and legal themes. Preserve the source association in a clearly labelled combination-level interpretation catalogue, with exact pair and source page provenance. Do not convert the association into a claim that a specific person will experience the event, a medical diagnosis, or a reliable forecast. Use wording such as "the course material associates this combination with..." and "this is an indicative traditional numerology interpretation, not an established prediction." Do not repeat self-harm claims. Never recommend delaying or replacing professional care. The report should distinguish the source's combination-level theme from the person's actual circumstances. Preserve source wording in internal provenance only where necessary for audit, not as a customer-facing prediction.

## Implementation order

1. Add source rule data structures with source class/page provenance.
2. Refactor Class 2 total selection independently from Class 3 pair/repeat analysis.
3. Add Class 2 pair catalogue separately from Class 3 pair statuses.
4. Add Class 4 Vedic grid pattern matcher.
5. Add the worked examples above as regression tests.
6. Build free and paid report JSON schemas and renderers only after rule outputs pass validation.
7. Human review the interpretation language and every worked example before paid PDF release.

No production deployment or merge to main is implied by this specification.
