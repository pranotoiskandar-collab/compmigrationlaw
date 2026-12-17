# Data reliability checks

These scripts look for errors in the published data **without waiting for a person to read every entry**.
They are **machine checks, not human verification**. A flag means "a person should look at this entry".
It does not mean the entry is wrong. The scripts never change anything in `data/`.

They add to, and do not replace, the planned second coding by a person (Cohen's kappa; see `/codebook/`).

## The two checks

**1. Rule checks** (`rules.py`, a few seconds, runs anywhere). Looks for values that are impossible or do not fit
together. For example: a decision dated before its court existed (dates in `courts.csv`), a case number showing the
case was filed after the decision date, a neutral citation like `[2020] HKCFI 123` whose year differs from the
decision date, an official link that itself carries a different date or case number, a missing or invalid country,
a law with no year, or a link that goes to a website's home page instead of the law.
The full list of checks is at the top of `rules.py`.

**2. Source check** (`source_check.py`, a few hours, needs open internet). Opens every official link and sorts it:

- **live**: the page opened;
- **broken**: the site says the page does not exist (404 or 410);
- **unreachable**: the site did not answer, or refused an automated visitor. Many government sites block machines
  abroad, and some open only from a browser in the country. **Unreachable is not the same as broken**: those links
  are simply unchecked.

For a court decision whose page opened, it looks for our case number, our decision date and our court in the text.
For decisions coded *won* or *lost*, it finds the operative part of the judgment (WHEREFORE … SO ORDERED, 主文, 주문,
RESUELVE, فلهذه الأسباب …) and notes whether it reads as dismissed or granted, with a short excerpt.
That reading does not know which side brought the case, so a mismatch is a prompt to read the judgment, nothing more.

## When they run

`.github/workflows/reliability-checks.yml` runs both checks on the 1st of each month on GitHub's machines (which reach
far more official sites than IMR's cloud workspace), and whenever these scripts change. Results are attached to the
run and saved on the branch `reliability-checks`, folder `reliability/`:

| File | What it holds |
|---|---|
| `report.md` | Plain-language summary |
| `rule-flags.csv` | Every rule flag: entry id, check, level (`problem` = likely error, `check` = worth a look), explanation |
| `source-results.csv` | Every link checked and what was found |
| `source-flags.csv` | Only the links a person should look at |

## Running them yourself

```
python3 tools/reliability/rules.py                       # writes reliability/rule-flags.csv
pip install requests pypdf
python3 tools/reliability/source_check.py --sample 200   # a random 200 links; leave out --sample for all
python3 tools/reliability/report.py                      # writes reliability/report.md
python3 tools/reliability/report.py --country JP --csv jp-flagged.csv   # one country's flags for a checker
```

## What to do with a flag

1. Open the official source.
2. Correct the entry only when the official source clearly shows the right value, in a pull request that names the source.
3. If the source cannot be opened, leave the entry as it is and note it for a person who can open the site
   (often from inside the country).
