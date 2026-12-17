# Data reliability checks

**These are machine checks, not human verification.** A flag means a person should look at the entry. It does not mean the entry is wrong, and no entry was changed because of a flag. Machine checks do not replace the planned second coding by a person (Cohen's kappa).

## Rule checks (2026-12-17)

Looked for impossible or inconsistent values in 16,267 court decisions and 4,107 laws and policies.

| What was found | Level | Number |
|---|---|---|
| No source link | likely error | 4 |
| Case number says it was filed after the decision date | likely error | 3 |
| Dated after the court stopped existing | likely error | 1 |
| Decision has no date | worth a look | 208 |
| Law has no year of adoption, or an impossible one | worth a look | 203 |
| Link is not https:// | worth a look | 76 |
| Region differs from other decisions of that country | worth a look | 53 |
| Court existed, but not yet under the name we use | worth a look | 49 |
| Link goes to a website's home page, not to the law | worth a look | 41 |
| Same court and case number as another entry | worth a look | 7 |
| Neutral citation year differs from the decision date | worth a look | 4 |
| Court name has a placeholder or mixed scripts | worth a look | 2 |

Entries flagged, by database: countries-of-origin 42, court-decisions 364, east-asia 204, gcc 6, migration-law 26, migration-policies 1, southeast-asia 5

Full list: `rule-flags.csv`.

## Source check (2026-12-17)

Opened 20,370 official links from GitHub's machines.

| Result | Links |
|---|---|
| Opened | 15,390 |
| Broken (the site says the page does not exist) | 36 |
| Unreachable (no answer, or the site refuses automated visitors; not the same as broken) | 4,944 |

For court decisions whose source opened, did the source text contain our details?

| Detail | yes | no | not tested |
|---|---|---|---|
| Case number | 5,661 | 1,325 | 5,839 |
| Decision date | 5,023 | 1,396 | 6,406 |
| Court | 5,731 | 447 | 6,647 |

Operative part of decisions coded won or lost: operative part not found 189, mixed or unclear 17, granted or allowed 5, dismissed or rejected 5


Sites that could not be reached most often:

- elibrary.judiciary.gov.ph: 1,017
- www.paclii.org: 566
- lawlibrary.org.za: 379
- natlex.ilo.org: 367
- peraturan.bpk.go.id: 235
- efs.kehakiman.gov.my: 217
- ahkam.sjc.bh: 214
- tanzlii.org: 205
- decisions.fct-cf.gc.ca: 104
- ulii.org: 103
- vbpl.vn: 102
- zambialii.org: 98
- namiblii.org: 89
- africanlii.org: 76
- zimlii.org: 73
- legalref.judiciary.hk: 67
- encyclop.sjc.gov.qa: 62
- ghalii.org: 54
- rcms.usc.gov.mm: 51
- judgment.judicial.gov.tw: 50

Full lists: `source-results.csv` (every link) and `source-flags.csv` (links a person should look at).

## How to use these results

1. Start with 'likely error' rows. Open the official source and correct the entry only if the source clearly shows the right value.
2. Treat 'unreachable' links as unchecked, not wrong: many official sites block machines abroad. Check them from a browser, ideally in the country.
3. Record every correction in a pull request that names the official source, so the change is public.
