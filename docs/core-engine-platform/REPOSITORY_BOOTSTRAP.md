# New Repository Bootstrap Checklist

Target repository: `AbhishekBhatti8/energyy-core-engines`

Create this repository separately; do not rename or replace `energy-decode`.

Recommended settings:
- Visibility: Private initially (public API access does not require public source code).
- Default branch: `main` for stable releases.
- Development branch: `dev`.
- Require pull requests and CI checks before merging to stable branch when repository settings permit.
- Enable Dependabot/security alerts where available.
- Never commit API keys, OAuth secrets, refresh tokens, customer data or production environment files.

Initial files:
- `README.md`
- `LICENSE` (choose after deciding commercial/open-source policy)
- `SECURITY.md`
- `CONTRIBUTING.md`
- `pyproject.toml`
- `.gitignore`
- `.env.example` containing names/placeholders only
- `.github/workflows/ci.yml`
- `docs/ARCHITECTURE.md`
- `docs/API_CONVENTIONS.md`

Do not copy existing production secrets or customer data into this repository.
