# Energyy Decode — Public content and SEO plan

## Public website sections
- Home: brand introduction, areas of expertise and latest journal articles.
- Services: Tarot, Vastu, Numerology, Chakra/Energy practices, Pendulum Dowsing, Courses & Training.
- About: approved biography, approach and expertise.
- Articles & Publications: searchable and filterable editorial library with individual article pages.
- Contact: WhatsApp enquiry route.

## Editorial categories
1. Tarot — card meanings, spreads, symbolism, reading practice and learning.
2. Vastu — directions, home planning, room use, traditional concepts and practical explainers.
3. Numerology — Chaldean numerology, name numbers, mobile numerology and Lo Shu grid explainers.
4. Energy — chakra awareness, energy practices and reflective wellbeing content.
5. Learning — beginner guides, course notes and practice exercises.

## Article publishing workflow
1. Research a real search question and identify the reader intent.
2. Prepare a unique brief, outline and primary topic.
3. Draft an original, useful article with clear headings, examples and appropriate caveats.
4. Verify factual, health, legal and financial claims; avoid guarantees and fear-based claims.
5. Add title, meta description, category, author, publish/update date, internal links and a relevant image with alt text.
6. Editorial review and human approval before publishing.
7. Publish a stable URL and add it to the article index and XML sitemap.
8. Monitor indexing and search performance in Google Search Console; refresh content when genuinely useful.

## SEO implementation notes
- Use descriptive page titles and meta descriptions.
- Keep stable, readable article slugs.
- Link articles to relevant service and related-article pages.
- Add Article and BreadcrumbList structured data once canonical production domain and publishing metadata are confirmed.
- Generate sitemap.xml from the published article registry; submit it through Google Search Console.
- Configure canonical URLs only after the production domain is confirmed.
- Consider static pre-rendering/SSG for article routes before launch so crawlers receive complete article HTML without depending solely on client-side rendering.
- Do not publish thin, repetitive, scraped or keyword-stuffed content. Prioritise original usefulness and trust.

## Article content registry

Article records are centralised in `frontend/src/data/articles.js` and imported by the journal listing and article detail views. Each record currently supports:

- Stable `slug`, title, category, excerpt and article body.
- Reading-time label and editorial format label.
- `author` for the displayed content owner.
- `status` for editorial workflow tracking.
- `publishedAt` for a future confirmed publication date.
- `metaDescription` for article-specific search snippets.

The current starter records are marked `draft`, with `publishedAt: null`. The public website now filters the article listing, home-page journal preview and article detail routes to records with `status: 'published'`. Draft and archived records remain in the source registry for editorial work but are not exposed as public article pages. A future CMS or automation integration should only publish records that have passed human approval; it should not treat the presence of a record in this file as publication approval.

## Current v1 implementation
The website currently includes a client-rendered article library with category filtering, search and six starter educational drafts. They are starter copy for review, not a claim of externally researched or published content. The domain, canonical URLs, sitemap and Search Console property are intentionally not guessed.


## Netlify deployment preparation

The repository root includes `netlify.toml` configured to build from `frontend`, run `npm run build` and publish `frontend/dist`. The `frontend/public/_redirects` file provides an SPA fallback so direct visits and refreshes on client-side routes resolve to the Vite entry point. This configuration is prepared but has not yet been validated by a live Netlify deployment. Connect the GitHub repository to Netlify and use the `dev` branch for a preview deployment; keep production on `main` until review and explicit release approval.
