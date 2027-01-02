# Monthly news from IMR (the monthly email)

A short monthly email and web page in English and Indonesian. Since the December 2026
issue it has two parts:

1. **From IMR, written by an editor** in `tools/digest/news/<YYYY-MM>.json`:
   - *From IMR*: two to four short items of finished or public news (a data release,
     a report, a new page, a call for interns).
   - *Work by our interns and volunteers*: finished or published work only.
   - *How the site was used*: visits and downloads, with a line saying what the figures cover.
2. **New in the databases, written automatically** from the history of `data/`, as before.

If there is no news file for a month, the issue is the data part alone, as in November 2026.

## The news file

```json
{
 "editor_note": "Never shown. Reminders for whoever checks the issue.",
 "intro": {"en": "...", "id": "..."},
 "news": [{"en": "...", "id": "...", "link": "https://theimr.org/..."}],
 "people": [{"role": "intern", "name": "Full Name", "en": "...", "id": "..."},
            {"role": "volunteer", "en": "One of our volunteers ...", "id": "..."}],
 "people_call": {"en": "...", "id": "...", "link": "..."},
 "visits": {"covers": {"en": "...", "id": "..."},
            "lines": [{"en": "...", "id": "..."}]}
}
```

The script stops with a message if a rule below is broken.

- **Names.** IMR speaks as IMR or the team, so no team member is named. Interns
  (`"role": "intern"`) may be named, to promote their work. A volunteer or anyone else
  is named only after they said yes to being credited (`"credit": true`); until then,
  describe the work without the name.
- **Interns and volunteers are different routes.** Call an intern an intern and a
  volunteer a volunteer, and never promise volunteers what only interns get.
- **Finished work only.** Describe what was finished or published, not what is planned.
- **Figures.** Visits and downloads come from GoatCounter (cookie-free; downloads are
  the `event/download` paths). Leave out the team's own visits and known spam, and
  always fill `covers` with the period, the source and what was left out. If a figure
  cannot be checked, leave it out rather than estimate it.
- **Tone.** Modest and plain, no slogans. Say "legal assistance", not "legal help".
  Indonesian uses "kami" and a lowercase "anda". Descriptive about every state,
  including the Gulf states.

To read an issue before the month is over, without changing the site:

```
python3 tools/digest/digest.py --month 2026-12 --preview
```

This writes `newsletter/drafts/<YYYY-MM>/` only (not tracked by git).

# The data part ("What's new in the databases")

The data part lists the court decisions, laws and instruments added to the databases in
the past month. It is written automatically from the history of `data/` in this
repository, so no one has to draft it.

## How it runs each month

1. **1st of the month, 10:00 Jakarta time.** The GitHub Action *Monthly database update*
   runs `tools/digest/digest.py` for the month just ended and opens a pull request with:
   - `site/updates/<YYYY-MM>/index.html`: the issue as a web page (EN/ID switch)
   - `site/updates/index.html`, `site/updates/feed.xml`: the list of issues and an RSS feed
   - `newsletter/<YYYY-MM>/email.html`, `email.txt`, `subject.txt`: the email
2. **An editor merges the pull request.** Netlify publishes the page.
3. **If Buttondown is connected**, the Action *Put the monthly email in Buttondown* creates
   a **draft** from `email.html`. Someone opens Buttondown, reads it and presses **Send**.
   Nothing is ever sent automatically.

An editor may add a short note to the data part in `tools/digest/notes/<YYYY-MM>.json`:
`{"en": "One or two sentences.", "id": "Satu atau dua kalimat."}`, and the IMR news in
`tools/digest/news/<YYYY-MM>.json` (above), then re-run the Action.

## What counts as "new"

The script compares the published tables (never `incoming/` or `sources/`) at the last
commit before the month began with the last commit before it ended:

| Table | A row is new when this is new |
|---|---|
| `court-decisions/decisions.csv` | `id` (and an entry counts as "checked further" when its status moves C → S → P) |
| `migration-law/migration-norms.csv` | name + citation |
| `gcc/`, `east-asia/`, `southeast-asia/` `domestic-laws.csv`, `countries-of-origin/laws-policies.csv` | country + title |
| `domestic-workers/instruments.csv` | `id` |
| `*/developments.csv` | date + country + text |
| `*/incoming/*.csv` (not `raw/`) | new or changed files, counted only |

The wording is descriptive throughout: no rankings and no judgments about any state.

## Sign-up

`digest.py` also writes a small sign-up band (EN/ID) above the footer of the database
pages, and a fuller form on `/updates/`. While `buttondown_username` in `config.json`
is empty, the forms are Netlify forms (`database-updates`, `database-updates-id`) and
the addresses collect in Netlify under **Forms**. Once Buttondown is set up, put its
username in `config.json` and run `python3 tools/digest/digest.py --month <latest>`:
the forms then post to Buttondown, which handles confirmation and unsubscribing.

Only people who sign up themselves receive the email. Do not add scraped addresses.

WhatsApp Channel: once IMR's Channel exists, put its link (it starts with
`https://whatsapp.com/channel/`) in `whatsapp_channel_url` in `config.json` and run
`python3 tools/digest/digest.py --month <latest>`. A short "follow IMR on WhatsApp" line
then appears under the sign-up band. While the value is empty, nothing is shown.

The volunteer form (`/support/volunteer/`) also has an unticked box, "Send me the monthly
email from IMR". Addresses from that form that have the box ticked (`monthly_email = yes`)
may be added to the list; no other volunteer address may.

## One-time setup

1. Create a free Buttondown account (buttondown.com) with secretariat@theimr.org.
   Set the sender name to *Institute for Migrant Rights* and turn on double opt-in.
2. Put the Buttondown username in `tools/digest/config.json` (`buttondown_username`).
3. Buttondown → Settings → API: copy the API key. In GitHub, this repository →
   Settings → Secrets and variables → Actions → New repository secret:
   name `BUTTONDOWN_API_KEY`, value the key.
4. GitHub → Settings → Actions → General → Workflow permissions: tick
   **Allow GitHub Actions to create and approve pull requests** (needed for step 1 above).
5. Import anyone who already signed up through the Netlify forms (Netlify → Forms →
   download CSV → Buttondown → Subscribers → Import).

## Running it by hand

```
python3 tools/digest/digest.py --month 2026-11
```
