# IMR Codebook, version 1.0

**Court Decisions and Migrant Domestic Workers databases**
Institute for Migrant Rights (IMR), Migration Jurisprudence from the South
Version 1.0, 11 December 2026

This codebook explains, in plain words, what every column in two IMR databases means, which answers are allowed, and how to choose between them, including in hard cases. It is written for anyone who uses or checks the data: researchers, journal reviewers, students, volunteers who code with us, and readers with no legal training.

If a coder's worksheet or a web page says something different from this codebook, this codebook is the one that counts. Tell us about the difference at secretariat@theimr.org so that we can correct the other text.

## 1. Words used in this codebook

- **Code**: a short, fixed answer written in a column, such as `won`, `2` or `3;4`.
- **Coder**: a person who reads a source and writes down codes.
- **Variable**: one column of a data file, for example `outcome`.
- **Row** or **record**: one line of a data file: one court decision, or one feature of one country's law.
- **Migrant side**: the migrant worker or workers in the case, or the person or group arguing for them (a union, an NGO, a lawyer, a public prosecutor acting for victims). Section 3.4 explains how to find the migrant side in criminal cases.
- **Operative part**: the part of a judgment that actually decides and orders something, usually at the end. It has different names in different courts: "WHEREFORE ... SO ORDERED" (Philippines), 主文 (Japan, Taiwan), 주문 (Korea), "RESUELVE" (Spanish-language courts), "فلهذه الأسباب" ("for these reasons", Arabic-language courts), "Amar putusan" (Indonesia), "Orders" or "Order" (most common-law courts).
- **Official source**: the court's own website or reports, a government database of laws or judgments, the official gazette (the government publication in which laws are printed), or a ministry or agency website.
- **Secondary source**: anything else, such as a law report summary, a law firm's website, an NGO report, an encyclopaedia or a news story.
- **Multi-value column**: a column that can hold several codes, separated by a semicolon and no space, for example `3;4`.
- **Machine-coded**: filled in by a computer program that follows written rules, not by a person reading the source.
- **AI-assisted**: written by a person with the help of an AI system (Claude, by Anthropic), then edited by a person. See theimr.org/ai-use/.
- **Inter-coder reliability**: how often two coders, working separately, give the same code. We measure it with Cohen's kappa (κ), a number that is 1 when coders always agree and 0 when they agree no more often than chance would produce.

## 2. How the data are made, and how sure we are

### 2.1 Three levels of checking (column `status`)

Every court decision has one of three levels. They tell you how far to trust the codes in that row.

| Code | Name | What it means |
|---|---|---|
| `C` | Candidate | Found in a court database, a list or a search. We know the name, court, year and topic. Most other columns were filled in by rule or by machine (see 2.3). Not checked by a person. |
| `S` | Secondary | A full entry, coded by a person (AI-assisted) from summaries, law reports or other secondary sources and from the parts of the judgment we could reach. Not yet checked line by line against the full judgment. |
| `P` | Primary | Checked against the judgment itself, from an official source. |

The 225 `S` rows and 32 `P` rows (11 December 2026) were **chosen by hand**. They are decisions that we, other researchers or the press had already marked as important, plus decisions that fill gaps by region. They are not a random sample of all migration cases. Most of them were won by the migrant side (197 of the 257). Results on outcome or follow-up from these rows describe important cases, not all cases. The candidates (`C`) are much closer to a full listing of what courts publish online, but they reflect which courts publish online and which websites we could reach: Asia, and Taiwan in particular, has many more rows than other regions.

Each domestic-worker coding has a similar column, `evidence`: `P` = coded from the official text of the law; `S` = coded from secondary sources, not yet checked against the official text.

### 2.2 First coding

The first coding of the full entries (`S` and `P`) and of the domestic-worker features was done by IMR staff with the help of an AI system, and then edited by a person. We say so wherever we report agreement between a second coder and IMR's codes.

### 2.3 Codes filled by rule or by machine

- **Court, tier, forum, level, region and branch of candidate rows (`C`)** were set by rules that read the court's name, the parties and the listing text, and were then corrected by hand where a person noticed a mistake. For `C` rows, treat them as machine codes. They are **not** listed in the `machine_coded` column, which records only the 8 December 2026 pass described next.
- **The 8 December 2026 pass** filled empty `sector`, `issues`, `situations`, `question` and `holding` fields from each row's own text, using keyword rules (`build/coding-gaps/classify.py`). The `machine_coded` column names every field filled this way. These codes are not checked by a person.
- Machine codes are never used as a "coder" when we measure inter-coder reliability.

### 2.4 Second coding and reliability

To test whether the codes can be repeated, a random sample (fixed seed 20261120, about 20% of each group) of full court entries, domestic-worker codings and comparison-page codings is coded again by people who cannot see IMR's codes. A further 300 candidate decisions (seed 20261211, stratified by region) are being coded by people to check the machine-coded `issues`, `sector` and `branch`. We report:

- raw agreement (the share of items on which two codings match) for every variable;
- Cohen's kappa for each database and each court variable, with a 95% confidence interval, and quadratic-weighted kappa for the 2/1/0 domestic-worker scale (it gives half credit when codes are one step apart);
- agreement between two human coders separately from agreement between a human coder and IMR's AI-assisted codes.

We will not report kappa for a single domestic-worker feature, because each feature has only 2 to 7 items in the sample. Until the results are published, every method table says "planned".

The instructions given to coders were rewritten in plain words on 11 December 2026 and now repeat the rules in this codebook. One coder had already finished under the earlier, shorter instructions. We report that coder's results separately.

### 2.5 Versions

This is version 1.0. Every later change to a definition, an allowed value or a rule gets a new version number and a line in section 6. The data files themselves are released on Zenodo with their own version numbers (for example v2026.12, DOI 10.5281/zenodo.24737675). Each data release names the codebook version it follows.

## 3. Court Decisions database

File: `data/court-decisions/decisions.csv` (also `decisions.json`). One row is one decision of one court. When the same dispute was decided by several courts, each decision that we hold is its own row.

The short definitions are also in `data/court-decisions/codebook.csv`. This section adds the rules for choosing a code.

### 3.1 Identity of the decision

| Column | What it records | Allowed values and rules |
|---|---|---|
| `id` | IMR's stable identifier, also the web address `/court-decisions/d/<id>/` | Lower case with hyphens. Never changed after publication. Removed duplicates are listed in `duplicates.csv`. |
| `name` | The case name as usually cited | Text. For courts that do not publish party names, the docket number with a short description. |
| `court` | The court or body that decided | Text, in English, with the court's own name in brackets where useful. |
| `date` | Date of the decision | `YYYY-MM-DD`; `YYYY-MM` or `YYYY` when only that much is confirmed. |
| `citation` | Docket number or law report citation | Text, as the court or the report gives it. |
| `country` | The state whose law or conduct was at issue | Two-letter ISO 3166 code. For regional and international bodies, the state that was the respondent. |
| `region` | Region of that state, used to sort and group | `asia`, `africa`, `mideast`, `gulf` (the six Gulf Cooperation Council states), `latam` (Latin America and the Caribbean), `pacific` (includes Australia and New Zealand), `europe`, `americas` (United States and Canada), `intl` (decisions with no single state, such as advisory opinions). |

### 3.2 Where the court sits

| Column | What it records | Allowed values |
|---|---|---|
| `tier` | What kind of body decided | `national` = a court of one state; `regional` = a regional human rights court or commission (for example the Inter-American Court, the African Court, the ECOWAS Court); `international` = a global court or a UN treaty body. |
| `level` | The body's place in its hierarchy | `apex` = the highest court of the state, or its constitutional court; `appeal` = an appeal court below the apex; `first` = a court or tribunal hearing the case for the first time; `regional` = a regional body deciding a case; `advisory` = a regional or international body giving an advisory opinion; `international` = a global court or treaty body deciding a case. |
| `forum` | Whose courts these are, seen from the migrant | `destination` = a court of the country where the migrant works or lives as a migrant; `origin` = a court of the migrant's own country; `national` = a court of one state where the case is about the state's own residents and neither label fits (for example citizenship of a citizen's foreign spouse or children); `regional`, `international` = the same as `tier`. |

**Rule for `forum`.** Ask where the migrant at the centre of the case comes from and where they work. If the court is in the country of work, choose `destination`; if in the migrant's own country, `origin`. Choose `national` only when the case is about who belongs to the state, not about a migrant worker's journey (5 rows on 11 December 2026).

### 3.3 Type of case (column `branch`)

| Code | Meaning |
|---|---|
| `criminal` | Someone is prosecuted: for example an employer for abuse, a recruiter for trafficking, or a migrant for an immigration offence. Includes appeals in that prosecution. |
| `private` | A dispute between private parties: worker against employer or recruitment agency, about wages, contract, injury or similar. Includes claims before labour courts and tribunals. |
| `administrative` | A challenge to a decision or practice of a government agency (immigration, labour, welfare) on ordinary legal grounds: for example an appeal against a deportation order or a refusal of a permit. |
| `constitutional` | A proceeding whose purpose is to review a law or state action against the constitution or fundamental rights: constitutional court petitions, fundamental-rights or writ petitions, abstract review. Also every complaint to, and advisory opinion of, a regional or international human rights body. |

**Rule: code the kind of proceeding, not the arguments in it.** Choose the branch from how the case came to court (who brought it, against whom, and under which procedure), not from the legal arguments the court discussed.

- A worker's claim for unpaid salary in which the court also declares a statute unconstitutional stays `private`. Example: *Sameer Overseas Placement Agency v. Cabiles* (Philippines, 2014) started as a labour claim against a recruiter, so it is `private`, although the Supreme Court struck down the three-month cap on salary claims.
- An appeal against a deportation order in which the migrant relies on constitutional rights stays `administrative`.
- A petition filed directly in a constitutional court, or a writ petition to enforce fundamental rights (for example under Article 32 or 226 of the Indian Constitution), is `constitutional`.

**Hard case: regional and international bodies.** All of these are coded `constitutional`. To separate national constitutional review from regional or international complaints in an analysis, combine `branch` with `tier`.

**If you cannot tell** the procedure from the sources, a coder writes `unclear` and explains why. In the published data a branch is always given; for `C` rows it was set by rule (section 2.3).

### 3.4 Result (column `outcome`)

| Code | Meaning |
|---|---|
| `won` | The migrant side got what it asked this court for, fully or mainly. |
| `lost` | It did not. |
| `advisory` | An advisory opinion: the body answers a legal question without deciding a dispute between parties. |
| `unknown` | Not yet established (almost all candidate rows). |

**Rule 1: read the operative part.** Code the outcome from the operative part of the judgment (section 1), not from a headnote, a news report or the reasoning alone. If only news reports are available, see section 3.10.

**Rule 2: judge the result from the migrant side's position, not from who filed the case.** If someone else challenged a protection and the court rejected that challenge, the migrant side `won`. Example: in Indonesia's Constitutional Court decision 127/PUU-XXI/2023, a petition to remove ship crew and fishers from the migrant worker protection law was rejected; they stay covered, so the code is `won`.

**Rule 3: criminal cases.**
- When an employer, recruiter or trafficker is prosecuted for harming migrants, the migrant side is the victims. A conviction on the main charge is `won`; an acquittal or discharge is `lost`. Example: *HKSAR v. Law Wan-tung* (Erwiana Sulistyaningsih's employer, Hong Kong, 2015): convicted on 18 of 20 charges = `won`.
- When a migrant, or someone speaking for migrants, is prosecuted, the migrant side is the accused. An acquittal or a quashed conviction is `won`; a conviction is `lost`. Example: *Parti Liyani v. Public Prosecutor* (Singapore, 2020): acquitted on appeal = `won`.
- When some accused are convicted and others acquitted, code by the main accused or by most of the charges, and explain in the notes.

**Rule 4: partial results.** "Mainly" means the court granted the central claim, even if it gave less than asked. A worker who wins liability but a smaller sum than claimed has `won`. A worker who wins only a side issue (for example costs) while the central claim is refused has `lost`. Explain partial results in the notes.

**Rule 5: decisions on procedure.** When the court refuses to hear the claim (out of time, no jurisdiction, no standing, not admissible), the migrant side `lost`. When the migrant side appealed and the court set aside the decision against it and sent the case back to a lower court for a new decision, code `won` and write "remanded" in the notes.

### 3.5 What happened afterwards (column `follow_up`)

| Code | Meaning |
|---|---|
| `carried` | What the decision ordered was carried out: the payment was made, the person released, the law amended. |
| `partly` | Carried out in part. |
| `not` | A source says it was not carried out. |
| `unknown` | Not yet established: we searched and found nothing either way, or have not searched yet (all candidate rows). |
| `none` | The decision ordered nothing that needed doing: the claim or petition was dismissed, or it was an advisory opinion. |

**Rule 1: follow the order, not the winner.** This column asks whether the decision's own order was carried out. It applies to decisions the migrant side lost if the court still ordered something (for example struck down a law that protected migrants). Example: *Sarbananda Sonowal v. Union of India* (India, 2005) struck down the Illegal Migrants (Determination by Tribunals) Act; the Act ceased to apply, so `carried`, although the outcome is `lost`.

**Rule 2: how to search.** Spend about 15 minutes. Look first for official traces: a compliance or contempt order, an amendment in the official gazette, a ministry notice, a UN treaty body follow-up report. Then look at reputable news or NGO reports. Choose `not` only if a source says the order was not carried out. If nothing turns up, choose `unknown`, never `not`. Write the link you relied on in the notes.

### 3.6 Stage of the migration journey (column `stages`, multi-value)

A stage is the point in the migrant's journey where the **disputed events happened**, not where or when the case was filed. Give every stage that the facts in dispute touch.

| Code | Stage | Typical facts |
|---|---|---|
| `1` | Recruitment | Agencies, fees, debts, false promises, contracts signed at home |
| `2` | Leaving | Exit permits, departure bans, pre-departure rules, travel and entry |
| `3` | Working abroad | Wages, hours, abuse, housing, passports held, status while employed |
| `4` | Changing or losing the job | Dismissal, change of employer, end-of-service pay, falling out of status |
| `5` | Return and after | Repatriation, deportation, claims brought after returning home; also staying on: residence, asylum, family life |

Examples: a worker who was dismissed, not paid and deported = `3;4;5`. *Sameer v. Cabiles*: agency liability (1), early dismissal (4), salary claim after return (5) = `1;4;5`.

**Hard case: cases about the law in general.** When a petition challenges a law rather than events in one person's life, code the stages the challenged rule governs. A challenge to a recruitment-fee rule = `1`.

### 3.7 Sector, issues and situations

**`sector` (text).** The sector of work involved, in words, for example `domestic work`, `seafarers`, `agriculture`, `construction`. Two fixed phrases have special meanings: `work, sector not specified` = the case is about work but the sources name no sector; `not specified` = the case is not about a particular kind of work (for example a citizenship or immigration-offence case). Blank = not yet coded. Version 1.0 does not yet use a fixed list of sectors: the column holds about 90 different phrases. Before using `sector` in a statistical analysis, group the phrases into broad sectors and publish the grouping with the analysis. Most `sector` values in candidate rows are machine-coded (`machine_coded` contains `sector`).

**`issues` (multi-value).** The legal issues the decision deals with, chosen from the 56 labels below. Give every label that the decision decides, not every topic it mentions. Many candidate rows were machine-coded by keyword (see `machine_coded`).

| Label | Meaning |
|---|---|
| `abuse` | Physical, sexual or verbal abuse of the worker |
| `access` | Access to a court, a lawyer, an interpreter or a public service |
| `asylum` | Asking for protection as a refugee or asylum seeker |
| `children` | Children of migrants (schooling, care, custody, birth registration) |
| `climate` | Moving because of climate change or disasters |
| `consular` | Help from the worker's own embassy or consulate |
| `contract` | The employment contract: its terms, breach, or a contract substitution |
| `coverage` | Whether a law or scheme covers migrants at all (for example a labour law that leaves out domestic workers) |
| `criminal` | A criminal case against the migrant (for example for working without a permit) |
| `criminalisation` | Making migration itself a crime (illegal entry or stay punished as a crime) |
| `death` | A worker who died (death at work, compensation for the family) |
| `debt` | Debts owed to recruiters or employers |
| `detention` | Locking up migrants (immigration detention, arrest) |
| `disability` | Disability of the worker |
| `discrimination` | Unequal treatment because of nationality, race, sex, religion or migrant status |
| `dismissal` | Unfair or unlawful firing |
| `dismissed` | Being fired (same as `dismissal`) |
| `employment` | Employment in general, when no narrower label fits |
| `equality` | Equal treatment with nationals (same pay, same rights) |
| `exit` | Leaving a country: exit permits, travel bans, passports held |
| `expression` | Freedom of speech, protest or the press |
| `expulsion` | Being sent out of the country (deportation, removal) |
| `extradition` | Being handed over to another country for a criminal case |
| `family` | Family life: marriage, spouses, family reunion |
| `fees` | Recruitment or placement fees charged to the worker |
| `force` | Force used by police or officials |
| `forced` | Forced labour, bonded labour, servitude or slavery |
| `health` | Health care and medical treatment |
| `hours` | Working hours, overtime and rest days |
| `housing` | Housing and living conditions |
| `injury` | Injury or illness at work, and compensation for it |
| `investigate` | The state's duty to investigate abuse or trafficking (same as `investigation`) |
| `investigation` | An investigation by police or labour inspectors |
| `mobility` | Freedom to change employer or move from job to job |
| `nationality` | Citizenship and statelessness |
| `noncitizen` | Rights of non-citizens in general |
| `nonrefoulement` | The rule against sending someone back to a place where they face serious harm |
| `political` | Political rights or political activity |
| `pregnancy` | Pregnancy and maternity of the worker |
| `punish` | The state's duty to punish forced labour or trafficking |
| `recruitment` | Recruitment agencies and the recruitment process |
| `registration` | Registration of workers, agencies or employers with the authorities |
| `repatriation` | Bringing workers home (repatriation) |
| `residence` | Permission to live in the country (visa, residence permit) |
| `retaliation` | Punishment for complaining (retaliation by an employer or official) |
| `status` | Immigration status, including working without papers |
| `statusdisc` | Unequal treatment because of immigration status |
| `study` | Foreign students |
| `trafficking` | Trafficking in persons |
| `union` | Trade unions and joining or forming a union |
| `violence` | Violence against the worker |
| `vote` | The right to vote |
| `wages` | Unpaid or underpaid wages |
| `welfare` | Social security, pensions and welfare benefits |
| `work` | Work in general, when no narrower label fits |
| `work permission` | Permission to work (work permit, employment pass) |

**Known overlaps.** Some labels mean the same thing or overlap: `dismissal` and `dismissed`; `investigate` and `investigation`; `work` and `employment`; `discrimination` and `statusdisc`; `abuse` and `violence`. For analysis, merge each pair, and say that you did. A later version of this codebook will merge them in the data.

**`situations` (multi-value).** Everyday descriptions used on the website so that a worker can find decisions about a situation like theirs. Allowed values: `wages` (wages not paid), `passport` (passport kept by employer), `employer` (could not change employer), `dismissed` (dismissed or sent home), `forced` (forced labour or trafficking), `injury` (hurt or injured at work), `fees` (recruitment and the agency), `union` (joining a union), `discrimination` (treated worse as a foreigner), `housing` (living in the employer's home), `residence` (residence and staying on), `arrest` (arrested, detained or expelled), `health` (health care), `coverage` (who the law protects), `welfare` (food and support in a crisis). In machine-coded rows, situations were derived from the issues. `situations` is for finding decisions; do not use it as an analysis variable in place of `issues`.

### 3.8 Arguments (column `arguments`, multi-value; full entries only)

The legal arguments made for the migrant side, each with the court's answer: `code=1` if the court accepted it, `code=0` if it rejected it, separated by semicolons. Example: `status=1;equality=0`.

- Use only codes from `data/court-decisions/argument-codes.csv`. Each code stands for one sentence, which is the argument (for example `status` = "Labour rights apply whatever a worker's immigration status"). That file lists all 34 codes in English and Indonesian.
- Code an argument only if the judgment answers it. Leave out arguments the court did not decide.
- If an argument fits no code, a coder writes it in the notes in their own words. New codes are added only by IMR, with a new codebook version.
- `arguments.csv` repeats the same information with one row per argument, for counting.

### 3.9 Reasoning tools (column `reasoning_tools`, multi-value; full entries only)

The ways of reasoning the court used, after Ward Farnsworth, *The Legal Analyst* (2007), and other works named in `data/court-decisions/reasoning-tools.csv`, which defines each of the 17 codes: `exante`, `policy`, `lca`, `agency`, `rule`, `standard`, `slope`, `analogy`, `abstraction`, `remedy`, `baseline`, `procedure`, `text`, `precedent`, `authority`, `substance`, `proof`. These were coded by rule from the argument codes and from the wording of the question and holding (AI-assisted). They have not been checked against the judgments and are not part of the reliability test. Use them to explore, not as tested measures.

### 3.10 Text written about the decision

| Column | What it holds |
|---|---|
| `question` | The legal question the court answered, in one sentence |
| `holding` | The court's answer, in one or two sentences |
| `plain_en`, `plain_id` | A plain-language summary for non-lawyers, in English and Indonesian |
| `sources` | Links to the judgment and to where we found it, official sources first, separated by spaces |

These are AI-assisted summaries edited by people (or, where `machine_coded` names `question` or `holding`, written from the court's own listing). Always check the judgment before quoting them.

**Decisions known only from news reports.** If the only sources are news reports, a coder first searches for up to 15 minutes for the decision itself (court website, national case-law database, official gazette). If it is found, the coder codes from the decision and adds its link and number. If not, the coder codes only what the reports state plainly, leaves the rest `unclear`, and starts the notes with "NEWS ONLY:". A row known only from news can never be marked `P`.

### 3.11 Bookkeeping columns

| Column | What it records |
|---|---|
| `status` | `C`, `S` or `P` (section 2.1) |
| `last_checked` | Date (`YYYY-MM-DD`) on which IMR last checked or changed the row |
| `machine_coded` | The fields filled by the 8 December 2026 machine pass: any of `sector`, `issues`, `situations`, `question`, `holding`, separated by semicolons. Empty = no field in the row came from that pass. Does not cover the rule-set fields of candidate rows (section 2.3). |

### 3.12 Worked example

*Sameer Overseas Placement Agency v. Cabiles*, Supreme Court of the Philippines, 5 August 2014. A Filipina worker was recruited by a Philippine agency for a job in Taiwan, dismissed early, and claimed her salary for the rest of the contract. A law limited such claims to three months' salary. The operative part ("WHEREFORE ... SO ORDERED") declares the limit unconstitutional and orders the agency to pay.

| Column | Code | Why |
|---|---|---|
| `tier`, `level`, `forum` | `national`, `apex`, `origin` | Highest court of the worker's own country |
| `branch` | `private` | It began as the worker's claim against the agency (rule in 3.3) |
| `outcome` | `won` | The operative part gives her what she claimed |
| `follow_up` | `unknown` | No source found on payment |
| `stages` | `1;4;5` | Agency liability, early dismissal, claim after return |
| `arguments` | `equality=1;reenact=1;recruiter=1` | Three arguments, all accepted |

## 4. Migrant Domestic Workers database

Files: `data/domestic-workers/codings.csv` (one row per jurisdiction and feature), `codebook.csv` (the features and what each code means, in English and Indonesian), `instruments.csv` (the international instruments used as benchmarks), `treaty-status.csv` (ratification of C189 and related treaties).

### 4.1 Columns of `codings.csv`

| Column | What it records |
|---|---|
| `country`, `country_name`, `iso3` | The jurisdiction (two- and three-letter ISO codes) |
| `role` | `destination` (the country where migrant domestic workers work) or `origin` (their home country). A country can have rows in both roles. |
| `feature`, `feature_name` | What is measured: one of the 25 features in `codebook.csv` (17 for destinations, 8 for origins) |
| `benchmark` | The international standard the feature is measured against, for example "C189 art 10(2)" (article 10(2) of the ILO Domestic Workers Convention, 2011) |
| `value` | `2`, `1` or `0`, as defined for that feature in `codebook.csv`; blank = not yet determined |
| `value_label` | The words that go with the value |
| `note` | What the law says, in short, and anything that made the choice hard |
| `source` | The law and article relied on |
| `evidence` | `P` = coded from the official text; `S` = from secondary sources |
| `coded` | The date of coding. The code describes the law **in force on that date**. |
| `last_checked` | Date IMR last checked or changed the row |

### 4.2 How to choose 2, 1 or 0

1. Read the feature and its benchmark. In general, 2 is closest to the international standard and 0 furthest from it. The scale is ordered, but the steps are not equal: a 2 is not "twice" a 1.
2. Find the law **in force on the coding date** that applies to domestic workers in that jurisdiction: a dedicated domestic-worker law, the general labour law if it covers them, and implementing regulations. Start from official sources. Check for later amendments.
3. **When a level names two conditions, both must be met.** For example, `con` (written contract) is 2 only if a written contract is required **and** it must be in a language the worker understands. If only one condition is met, choose the next level down that fits. If the law has a language rule but no requirement of a written contract, choose 0 ("no written contract required") and explain in the note.
4. **Silence.** If no law deals with the matter, choose the level that describes "no rule" for that feature (usually 0). A general rule that applies to all workers, including domestic workers, counts; say so in the note.
5. **Practice is not law.** Code what the law requires, not what happens in practice. Write known gaps in practice in the note.
6. **Federal and local law.** Code the law of the jurisdiction in the row. If the matter is left to provinces, states or emirates, say so in the note and code the national rule (or its absence).
7. **If you cannot decide** between two levels after reading the law, a coder writes `unclear` with a reason; IMR decides after discussion and records the reason in the note.

## 5. Other IMR databases

The other databases (Migration Law Atlas, national laws, Gulf States, East Asia, Southeast Asia, Countries of Origin, Government Hate Speech, International Standards, Ratifications) each have a `codebook.csv` in their folder under `data/`. Their comparison-page codings use the same 2/1/0 rules as section 4.2. They will be brought into this codebook in a later version.

## 6. Version history

| Version | Date | Changes |
|---|---|---|
| 1.0 | 11 December 2026 | First full codebook. Before this version, the definitions were only in each database's `codebook.csv`, and decision rules were only in the coders' worksheets. New in this version: written decision rules for `branch` (code the proceeding, not the arguments), `outcome` (migrant side's position; criminal cases; partial results; decisions on procedure), `follow_up` (follow the order, not the winner), `stages` (disputed events; general challenges), the 2/1/0 domestic-worker scale (both conditions; silence; reference date); definitions of the 56 issue labels and the 15 situations; the `forum` value `national`; the 17 reasoning-tool codes; a statement of which fields are set by rule or machine; and a statement that the full entries were chosen by hand. The `codebook.csv` files were updated to match. |
