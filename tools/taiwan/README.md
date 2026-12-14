# IMR Taiwan (taiwan.theimr.org)

Draft Taiwan site, proposed 6 December 2026 (structure doc: https://claude.ai/artifact/2dLHxBkWs97vveG3dkmTiG).
Name approved by Pranoto: "IMR Taiwan · 移工法律資源". Languages: 繁體中文 (zh), Bahasa Indonesia (id), English (en).

## Status: private draft

- `build.py` has `PUBLIC = False`. On a **production** deploy of theimr.org it builds nothing, so the
  pages cannot appear on the live site even if this code is merged. Deploy previews and branch
  deploys build them, for review.
- Every page has `noindex`, `/tw/*` sends `X-Robots-Tag: noindex`, and nothing on theimr.org links here.
- The legal text must be checked by a Taiwan lawyer before launch (Wallace Huang, or a lawyer he names).

## How it works

- Words: `content.py` (every legal statement checked against official sources on 2026-12-06; see `SOURCES`).
- Data, read at build time: `data/court-decisions/decisions.csv` (country TW), `data/east-asia/domestic-laws.csv`,
  `data/east-asia/codings.csv`, `data/southeast-asia/codings.csv`, `data/domestic-workers/codings.csv`.
  New rows appear on the next build.
- Output: `site/tw/` (ignored by git), written last in the Netlify build, just before Pagefind, so no other
  publish step changes these pages and site search leaves them out.
- Local preview: `python3 tools/taiwan/build.py /tmp/twsite && cd /tmp/twsite && python3 -m http.server`,
  then open http://localhost:8000/tw/.

Pages per language (5 menu items): Get help now · Your rights (8 topics, 3 work types, countries) ·
Compare countries (Taiwan vs 33 destinations for domestic workers; vs Asian fisher and worker schemes) ·
Cases and laws (all Taiwan decisions, filterable; all laws, searchable) · About (with For NGOs and
For government officials and researchers). Home has three doors, a question box (student workers and
other common questions) and a trafficking card.

## Launch checklist (only with Pranoto's go-ahead)

1. Legal check done and corrections applied in `content.py`.
2. GoDaddy: CNAME `taiwan` -> `theimr.netlify.app`; Netlify: add domain alias `taiwan.theimr.org`.
3. Add to the top of `site/_redirects`: `https://taiwan.theimr.org/* /tw/:splat 200!`
4. Set `PUBLIC = True`, remove the `/tw/*` X-Robots-Tag header in `netlify.toml`, remove the draft banner text.
5. Ship in one batch merge (see CLAUDE.md: at most 3 merges to main a day).
