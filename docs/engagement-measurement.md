# How we measure engagement on theimr.org

This note is for whoever changes the site's visitor counting or reads the numbers. The full plan is in IMR's
working doc "How we measure engagement on theimr.org" (23 December 2026). This file keeps the parts the code
depends on.

## Why

Page views say how many people came, not whether the site helped them. We want to know which posts, meetings
and pages bring people who read, use the data and reach help, so the team spends its time on what works.

## Privacy rules

- GoatCounter only: no cookies, no visitor id, nothing that says who someone is.
- Each engagement event fires at most once per page view.
- Never send what anyone types to GoatCounter: no search words, no form content. Legal Clinic pages included. The only
  free text is the optional page suggestion, which goes to Netlify Forms like our other forms.
- Phone and WhatsApp taps record the page, never the number. Links out record the website name only.
- GoatCounter's "ignore this browser" setting (localStorage `skipgc`) stops everything, as before.

## The ladder

A visit counts on the highest step it reaches.

1. **Arrive**: the page opened (a page view).
2. **Read**: on screen for 30 seconds, or scrolled half way.
3. **Explore**: opened a second page, searched, or chose "Who are you?".
4. **Use**: downloaded a file, used a database tool, asked Ask IMR, started the trafficking check, or opened
   another website (usually the official source) from our page.
5. **Act**: tapped a phone number, WhatsApp link or email address, sent a Legal Clinic or volunteer form, or
   answered "yes, this helped".

## Events

All are sent by `site/assets/imr-events.js` unless noted. `(page)` is the page's address, for example
`/corridors/bangladesh-to-malaysia/`.

| Event | When it fires |
| --- | --- |
| `event/read/30s(page)`, `event/read/3m(page)` | The page has been open and visible for 30 seconds, then 3 minutes |
| `event/scroll/50(page)`, `event/scroll/90(page)` | Scrolled past half, then 90%, of a page at least two screens long |
| `event/help/tel(page)`, `event/help/wa(page)`, `event/help/mail(page)` | A tap on a phone number, a WhatsApp link, an email address |
| `event/out/(website)(page)` | A click to another website, for example `event/out/laws.boe.gov.sa/gcc/` |
| `event/search/found`, `event/search/none` | A site search ended with results or with none (at most 3 per page view, no words) |
| `event/helpful/yes(page)`, `event/helpful/no(page)`, `event/helpful/no-(reason)(page)`, `event/helpful/suggested(page)` | The "Did this page help you?" box; reasons `find`, `hard`, `lang`, `old`; a suggestion was sent |
| `event/404(address)` | Someone reached the "page not found" page (marked by `<meta name="imr-page" content="404">`) |
| `event/download(page)(file)` | A download link (unchanged) |
| `event/tool(page)...` | Score switch, reasoning filter, view and option buttons (unchanged) |
| `event/lang/(en or id)(page)` | Language in use, 1.5 seconds after the page opens (unchanged) |
| `event/role/...` | "Who are you?" choice (`site/assets/roles.js`) |
| `event/ask/...` | Ask IMR questions by country and topic (`site/assets/ask-imr.js`) |
| `event/trafficking-check/...` | Trafficking self-check started, finished, printed (`tc.js`) |

The "Did this page help you?" box shows above the footer on help, legal assistance, rights checklist, country,
country sheet, corridor, common problems, field guide and court decision pages (the `ASK` pattern in
`imr-events.js`). After an answer it offers an optional "How could we make this page better?" box. That text goes to the Netlify form `page-suggestion` (declared, hidden, in `site/404.html`; read it under Netlify > Forms), never to GoatCounter, with a note asking people not to write names, phone or passport numbers or case details. GoatCounter only counts `event/helpful/suggested(page)`. Check in Netlify's usage page whether form answers use paid credit on our plan.

**Sources for events.** When a page is opened from a tagged link, the link's `utm_source` code goes with every
event as its source. The dashboard can then show reading and use per post: filter `event/read/30s` and look at
Top referrers.

## Tagged links

`?utm_source=<channel>-<MMDD>-<post>&utm_campaign=<series>`, as in Michelle's code list ("Daftar kode tautan").
Extra kinds: `mtg-<MMDD>-<body>` (series `rapat`) for links sent after a meeting, `qr-<flyer>-<MMDD>` (`cetak`)
for printed QR codes, `sig-<name>` (`tandatangan`) for email signatures, `partner-<name>` (`mitra`) for
links on partner websites.

## Cleaning rules (in this order)

1. Test pages: sources containing `deploy-preview`.
2. Our team: visits from the United Arab Emirates (mostly Pranoto).
3. Spam sources: `aocr.org` (add new ones to `SPAM_REFS` in the scorecard script).
4. `/report` page views (form-spam bots).
5. Swarms: a day with more than 200 court decision page views is a crawler; that day's court decision views
   are removed.

## The weekly scorecard

```
python3 tools/engagement/scorecard.py              # last full week, Monday to Sunday (Dubai time)
python3 tools/engagement/scorecard.py 2026-12-16   # the 7 days from that date
python3 tools/engagement/visits.py 2026-12-16 2026-12-22   # whole visits: ladder per visit, sources, paths (needs the API token)
```

It reads the public dashboard (https://theimr.goatcounter.com), so it needs no sign-in. Each count carries a
chance range (the count plus or minus twice its square root). If two weeks' ranges overlap, call it no clear
change.

Two GoatCounter details the script handles:

- The Top referrers list leaves out our own site, so page views missing from it are onward clicks from one of
  our pages to another (about 26% in 16 to 22 December 2026).
- A filter that matches no page GoatCounter has ever seen is ignored and the whole site is shown. The script
  treats a result equal to the unfiltered total as zero.
