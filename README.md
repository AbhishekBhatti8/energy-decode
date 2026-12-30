# Energyy Decode — Public Website

A modern, editorial-style public website for **Energyy Decode**, presenting Tarot, Vastu, numerology, chakra and energy practices, pendulum dowsing, learning services, articles and consultation enquiries.

This repository is for the **public-facing website**. The separate AI/N8N content automation and admin dashboard are maintained in a different repository:

- [Energyy Decode AI Automation](https://github.com/AbhishekBhatti8/energyy-decode-ai-automation)

## Current project status

**Development stage: website foundation / v1 in progress.**

Implemented on the `dev` branch:

- Responsive public-site shell with shared header and footer.
- Home, Services, About, Articles, individual article and Contact page views.
- Service overview cards linking to six individual service detail routes.
- Individual Tarot, Vastu, Numerology, Chakra & Energy, Pendulum Dowsing, and Courses & Training pages with enquiry CTAs.
- Article search and category filtering, powered by a central article registry at `frontend/src/data/articles.js`.
- Article records include editorial status, author, optional publication date and per-article SEO description fields. Draft and archived records are now excluded from public article listings and detail routes.
- A lightweight article-registry validation script checks required fields, unique URL slugs, SEO description length, supported statuses and article body structure before production builds.
- WhatsApp consultation links.
- YouTube, Instagram and Facebook profile links.
- Initial page titles and meta-description handling.
- Base SEO and editorial workflow notes in `docs/PUBLIC_CONTENT_SEO_PLAN.md`.

Not yet production-complete:

- Final approved service copy, pricing and session-specific details (service detail page structure is now in place).
- Final portrait and editorial imagery.
- Expanded, researched and editorially approved articles.
- XML sitemap, canonical production URLs and structured data.
- Static rendering / pre-rendering for article SEO.
- Accessibility, browser, responsive and production build verification.
- Netlify configuration is prepared; production domain, deployment connection and release approval are still pending.

The current article text is starter material and must be reviewed and expanded before publication. No search ranking or indexing outcome is guaranteed.

## Brand and content direction

- Brand: **Energyy Decode**
- Public-facing guide label: **Tarot Abhishek**
- Main topics: Tarot, Vastu, Numerology, Chakra & Energy practices, Pendulum Dowsing, Courses & Training.
- Tone: clear, thoughtful, welcoming and non-fear-based.
- Design: predominantly white and warm neutral surfaces, restrained muted accents, generous whitespace and responsive editorial layouts.
- Do not invent credentials, years of experience, testimonials, client counts or guaranteed outcomes.
- Do not publish service prices or offers until they are confirmed.

## Technology

- React 19
- Vite 8
- JavaScript (ES modules)
- CSS

The current frontend package is intentionally lightweight. A backend, CMS, database or AI integration is not currently part of this public website implementation.

## Repository structure

```text
.
├── netlify.toml
├── docs/
│   ├── DESIGN_SYSTEM_V1.md
│   └── PUBLIC_CONTENT_SEO_PLAN.md
└── frontend/
    ├── public/
    │   └── robots.txt
    ├── src/
    │   ├── App.jsx
    │   ├── App.css
    │   └── index.css
    ├── index.html
    └── package.json
```

## Run locally

Requirements: Node.js and npm.

```bash
cd frontend
npm install
npm run dev
```

Vite prints the local development URL in the terminal.

## Available frontend scripts

Run these from the `frontend/` directory:

| Command | Purpose |
|---|---|
| `npm run dev` | Start the local Vite development server |
| `npm run build` | Validate article content, then create a production build |
| `npm run validate:content` | Check article fields, unique slugs, metadata length, status and body structure |
| `npm run preview` | Preview the production build locally |
| `npm run lint` | Run ESLint |

These commands are available; a successful build or lint result should only be claimed after they have actually been run.

## Git workflow

- `main`: stable / production branch. Keep unchanged until a release is reviewed and approved.
- `dev`: active integration and development branch.
- Feature work should be committed to `dev` (or a short-lived feature branch when appropriate).
- Review changes through a pull request before merging into `main`.
- Do not deploy to production until the user approves the release and confirms the deployment target.

## Social profiles

- [YouTube](https://www.youtube.com/@theenergydecode)
- [Instagram](https://www.instagram.com/theenergydecode/)
- [Facebook](https://www.facebook.com/profile.php?id=61593838785733)

## Contact

The website currently routes consultation enquiries through the WhatsApp link configured in the frontend source. Confirm contact details before changing them.

## Documentation

- [UI/UX Design System v1](docs/DESIGN_SYSTEM_V1.md)
- [Public Content and SEO Plan](docs/PUBLIC_CONTENT_SEO_PLAN.md)
