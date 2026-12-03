# Working on this repository

## Merging to main: batch it (standing rule, 3 Dec 2026)

Netlify publishes theimr.org from `main`. Every merge to `main` is one
production deploy, and each deploy uses paid Netlify credit. On 3 December 2026
about 30 merges in 24 hours used up the credit and Netlify took the whole site
offline until more credit was bought.

- Open pull requests and get the checks green as usual. Deploy previews are
  free, so check your changes there.
- Do not merge pull requests one at a time, and do not turn on auto-merge.
- When several pull requests are ready, combine them into one batch pull
  request, or merge them together in one go.
- At most 3 merges to `main` a day, around 10:00, 15:00 and 20:00 Taipei time
  (UTC+8).
- Only an urgent fix goes out on its own: the site is broken, or wrong legal
  information is live.
- Before you merge, check when the last batch went out
  (`git log origin/main --merges -5`).
