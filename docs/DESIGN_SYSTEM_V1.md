# Energyy Decode — UI/UX Design System v1

## Product direction

Build a premium, modern-spiritual public website for Energyy Decode. The visual quality should feel as considered as a leading Apple product page: restrained, editorial, spacious, image-led, responsive and polished. This is an inspiration reference for quality and interaction principles, not a pixel-for-pixel copy of Apple's website.

## Brand and visual principles

- Default to a bright theme: white and soft-neutral surfaces, deep near-black text, carefully controlled muted accents.
- Use generous whitespace, strong typographic hierarchy, large editorial headlines and concise copy.
- Prefer a clean system sans-serif stack with Apple-like rendering: `-apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", sans-serif`. Do not bundle or claim licensed Apple fonts.
- Use subtle gradients, fine borders, soft shadows and restrained motion. Avoid visual clutter, heavy glassmorphism, neon spiritual palettes, excessive gold, and generic template styling.
- Use a consistent spacing scale, grid, radii, button system and responsive breakpoints.
- Meet accessibility expectations: semantic HTML, keyboard focus, sufficient contrast, reduced-motion support, alt text and mobile-friendly controls.

## Suggested color tokens (initial direction; iterate)

- Canvas: #FFFFFF
- Secondary canvas: #F5F5F7
- Primary text: #1D1D1F
- Secondary text: #6E6E73
- Border: #D2D2D7
- Primary accent: restrained blue-violet / indigo for selected actions and links
- Spiritual accent: very subtle warm champagne or muted lavender, used sparingly

Keep the overall page predominantly white/neutral. Do not use color as decoration without purpose.

## Typography and interaction

- Oversized responsive hero heading; readable body copy; compact labels and clear CTA hierarchy.
- Smooth, subtle reveal/hover transitions; respect `prefers-reduced-motion`.
- Sticky, minimal header with logo/wordmark, clear navigation and one primary CTA.
- Polished footer with navigation, contact/social links and legal links placeholders.
- Public site should use a top navigation rather than a persistent left sidebar. A left sidebar is appropriate for the separate admin dashboard.
- Cards should be used sparingly; prefer editorial sections and full-bleed imagery where appropriate.

## Image direction

Use high-quality, realistic, editorial imagery with coherent art direction:
- Tarot: refined Rider-Waite-inspired reading table, tactile cards, natural light; do not misrepresent a specific deck or use copyrighted card art without permission.
- Pendulum: elegant close-up, neutral studio setting.
- Vastu: thoughtfully photographed contemporary Indian interiors and architectural details.
- Numerology: refined abstract number/geometry visuals, not stock clipart.
- Energy/chakra: subtle, sophisticated light and color studies; avoid clichéd neon aura effects.

Images should feel intentional, premium and consistent in crop, lighting and color grading. Use responsive image sizes, lazy loading below the fold, descriptive alt text and optimized formats.

## Homepage information architecture

1. Minimal navigation.
2. Hero: Energyy Decode proposition, short supporting line, primary enquiry/consultation CTA and strong editorial image.
3. Expertise overview: Tarot, Pendulum Dowsing, Energy Healing, Vastu and Numerology.
4. About: "Meet Tarot Abhishek" with an authentic portrait and concise biography.
5. Guidance areas: Love & Relationships, Career, Finance, Personal Growth and important life decisions.
6. Method / philosophy: clarity, guidance and a positive perspective; do not create fear or make guaranteed outcomes.
7. Articles / insights preview, designed to grow into an SEO content hub.
8. Contact / enquiry CTA.
9. Refined footer.

Do not show service prices, packages, discounts or costing in this first public website iteration. These can be added later.

## Approved profile content to preserve

- Display name: Tarot Abhishek. This is the person's name/brand label, not a skill.
- Introductory framing: "Meet Tarot Abhishek" / "Your Guide to Tarot, Energy & Spiritual Guidance".
- Bio direction: "Tarot Abhishek is an experienced Tarot Reader and Spiritual Consultant, offering personalised guidance through Tarot, Vastu, numerology and chakra-focused practices."
- Expertise: Tarot Card Reader; Pendulum Dowsing Expert; Energy Healer; Vastu Consultant; Numerologist.
- Guidance areas: Love & Relationships, Career, Finance, Personal Growth and important life decisions.
- Philosophy: Focus on clarity, guidance and a positive perspective rather than creating fear.

Do not invent years of experience, certifications, guaranteed results, testimonials, client counts or credentials. Keep copy editable for later approval.

## Iteration and release policy

- This specification is v1 and lives on branch `design/v1-foundation`.
- Every materially different design iteration must get its own branch (for example `design/v2-hero-exploration`) and screenshots/review notes.
- Do not overwrite or delete earlier iteration branches.
- Keep production deployment disconnected until the user explicitly approves a version and confirms the deployment target.
- Use pull requests for review before merging to `main`.
