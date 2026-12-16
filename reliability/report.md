# Data reliability checks

**These are machine checks, not human verification.** A flag means a person should look at the entry. It does not mean the entry is wrong, and no entry was changed because of a flag. Machine checks do not replace the planned second coding by a person (Cohen's kappa).

## Rule checks (2026-12-16)

Looked for impossible or inconsistent values in 16,239 court decisions and 3,822 laws and policies.

| What was found | Level | Number |
|---|---|---|
| No source link | likely error | 4 |
| Case number says it was filed after the decision date | likely error | 3 |
| Dated after the court stopped existing | likely error | 1 |
| Decision has no date | worth a look | 208 |
| Law has no year of adoption, or an impossible one | worth a look | 198 |
| Link is not https:// | worth a look | 76 |
| Region differs from other decisions of that country | worth a look | 53 |
| Court existed, but not yet under the name we use | worth a look | 47 |
| Link goes to a website's home page, not to the law | worth a look | 41 |
| Same court and case number as another entry | worth a look | 7 |
| Neutral citation year differs from the decision date | worth a look | 4 |
| Court name has a placeholder or mixed scripts | worth a look | 2 |

Entries flagged, by database: countries-of-origin 42, court-decisions 362, east-asia 204, gcc 6, migration-law 21, migration-policies 1, southeast-asia 5

Full list: `rule-flags.csv`.

## Source check (2026-12-16)

Opened 20,057 official links from GitHub's machines.

| Result | Links |
|---|---|
| Opened | 15,401 |
| Broken (the site says the page does not exist) | 55 |
| Unreachable (no answer, or the site refuses automated visitors; not the same as broken) | 4,601 |

For court decisions whose source opened, did the source text contain our details?

| Detail | yes | no | not tested |
|---|---|---|---|
| Case number | 5,717 | 1,312 | 5,884 |
| Decision date | 5,071 | 1,414 | 6,428 |
| Court | 5,773 | 445 | 6,695 |

Operative part of decisions coded won or lost: operative part not found 189, mixed or unclear 16, granted or allowed 5, dismissed or rejected 5


Sites that could not be reached most often:

- elibrary.judiciary.gov.ph: 1,017
- www.paclii.org: 566
- lawlibrary.org.za: 352
- peraturan.bpk.go.id: 235
- efs.kehakiman.gov.my: 217
- ahkam.sjc.bh: 214
- tanzlii.org: 193
- natlex.ilo.org: 188
- vbpl.vn: 102
- decisions.fct-cf.gc.ca: 102
- ulii.org: 101
- zambialii.org: 86
- namiblii.org: 85
- africanlii.org: 72
- zimlii.org: 71
- encyclop.sjc.gov.qa: 62
- ghalii.org: 53
- rcms.usc.gov.mm: 51
- uaelegislation.gov.ae: 42
- legalref.judiciary.hk: 38

Full lists: `source-results.csv` (every link) and `source-flags.csv` (links a person should look at).

## How to use these results

1. Start with 'likely error' rows. Open the official source and correct the entry only if the source clearly shows the right value.
2. Treat 'unreachable' links as unchecked, not wrong: many official sites block machines abroad. Check them from a browser, ideally in the country.
3. Record every correction in a pull request that names the official source, so the change is public.
