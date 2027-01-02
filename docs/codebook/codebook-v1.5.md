# IMR Codebook, version 1.5

**Court Decisions and Migrant Domestic Workers databases**
Institute for Migrant Rights (IMR), Migration Jurisprudence from the South
Version 1.5, 2 January 2027

## 1. About this codebook

This codebook explains two IMR databases: Court Decisions, and Migrant Domestic Workers.

For every column, it says:

- what the column records;
- which answers are allowed;
- an example of each answer;
- the rules for choosing an answer, one rule per line;
- what to do when you are not sure.

It is written for everyone who uses or checks the data. That includes researchers, journal reviewers, students, volunteers and readers with no legal training.

It is written so that a careful reader without legal training can apply it. Many IMR coders are not lawyers, or not yet. What we ask of every coder is careful, close reading of the source, not legal credentials: reading every relevant page, checking each code against the words of the decision or the law, and saying plainly when the text does not settle the answer. Every rule and every special word is spelled out, so you do not need to know legal terms beforehand. If careful readers without legal training can follow the rules and still agree with each other, that is a sign that the rules are clear.

IMR chooses coders who are self-motivated, read carefully and are passionate about the ideals IMR stands for: that migration should be more humane for people who must find their way in unfamiliar places and among unfamiliar ways of thinking. For a small institute, shared values are what keep the work going.

Hard cases go to a lawyer on IMR's team. If you answer `unclear`, or if a code depends on a disputed legal point, say why in the notes. A lawyer on the team then reads the case and decides, and IMR records the reason.

It is also the guide for second coding. Second coding means that another person codes the same items again, without seeing IMR's answers, so that we can measure how often two people agree. Section 6 explains how second coding works. Every coder's worksheet is copied from this codebook.

If a worksheet, a web page or any other text says something different, this codebook is right. Please tell us about the difference at secretariat@theimr.org.

## 2. Words used in this codebook

Read this list before you start. Every special word in the codebook is explained here.

### 2.1 Words about coding

- **Code**: a short, fixed answer written in a column. Examples: `won`, `2`, `3;4`.
- **Coder**: a person who reads a source and writes down codes.
- **Column** (also called a **variable**): one kind of information in a data file. Example: the `outcome` column.
- **Row** (also called a **record** or an **item**): one line of a data file. In Court Decisions, one row is one court decision. In Domestic Workers, one row is one feature of one country's law, for example "weekly rest in Qatar".
- **Multi-value column**: a column that can hold more than one code. Codes are separated by a semicolon with no space. Example: `3;4`.
- **Blank**: the cell is empty. In the published data, blank means "not yet coded".
- **Notes**: a free-text column on the coder's worksheet. Use it to explain any choice that was hard.
- **unclear**: an answer that only coders may give, on the worksheet, when the rules and the sources do not settle the answer. Always say why in the notes. It never appears in the published data.
- **Machine-coded**: filled in by a computer program that follows written rules, not by a person reading the source.
- **AI-assisted**: written by a person with the help of an AI system (Claude, made by Anthropic), then edited by a person. See theimr.org/ai-use/.

### 2.2 Words about courts and judgments

- **Court decision** (also **judgment** or **ruling**): a court's written decision in one case.
- **Operative part**: the part of a judgment that actually decides and orders something. It is usually at the end. Its name differs by court: "WHEREFORE ... SO ORDERED" (Philippines); 主文 (Japan, Taiwan); 주문 (Korea); "RESUELVE" or "FALLA" (Spanish-language courts); "فلهذه الأسباب" ("for these reasons", Arabic-language courts); "Amar putusan" or "Mengadili" (Indonesia); "Order" or "Orders" (most English-language courts).
- **Headnote**: a short summary printed above a judgment by a law reporter or the court's staff. It is not part of the decision.
- **Party**: a person, company or government body that brings a case or answers it.
- **Claim**: what a party asks the court to give or order. Example: payment of unpaid wages.
- **Petition**: a request to a court, often used for a request to review a law or a government act.
- **Prosecution**: a criminal case brought by the state against a person accused of a crime.
- **Accused** (also **defendant** in a criminal case): the person who is prosecuted.
- **Conviction**: the court finds the accused guilty.
- **Acquittal**: the court finds the accused not guilty.
- **Quashed**: cancelled by a higher court. Example: "the conviction was quashed".
- **Appeal**: a request to a higher court to change a lower court's decision.
- **Remand** (also **sent back**): a higher court cancels a lower court's decision and sends the case back to the lower court to decide again.
- **Jurisdiction**: the power of a court to hear a type of case.
- **Standing**: the right of a person to bring a particular case.
- **Admissible**: allowed to be heard. A regional or international body first decides whether a complaint is admissible.
- **Remedy**: what a court orders to put things right. Examples: payment, release from detention, reinstatement in a job, cancelling a rule.
- **Constitutional review**: a court checks whether a law or a government act agrees with the constitution.
- **Writ petition** or **fundamental-rights petition**: a direct request to a high court or supreme court to protect a constitutional right. Example: petitions under Article 32 or Article 226 of the Constitution of India.
- **Advisory opinion**: an answer by a court or committee to a legal question, given without deciding a dispute between parties.
- **Regional human rights body**: a court or commission set up by states of one region. Examples: the Inter-American Court of Human Rights, the African Court on Human and Peoples' Rights, the ECOWAS Court of Justice.
- **UN treaty body**: a committee of experts that checks whether states follow a UN human rights treaty, and can decide complaints from individuals. Example: the UN Human Rights Committee.
- **Docket number**: the number a court gives a case. Example: G.R. No. 170139.

### 2.3 Words about migration and law

- **Migrant worker**: a person who works, or will work, in a country or region that is not their home.
- **Migrant side**: the migrant worker or workers in the case, or the person or group arguing for them, such as a union, an NGO or a lawyer. Section 4.6 (rules 2 to 7) says who the migrant side is in criminal cases and in other cases where it is not obvious.
- **Destination country**: the country where the migrant works.
- **Country of origin**: the migrant's home country.
- **Recruitment agency**: a business that finds jobs abroad for workers, or workers for employers.
- **Deportation** (also **removal** or **expulsion**): the state sends a person out of the country.
- **Repatriation**: a worker is brought or sent back home.
- **Official source**: the court's own website or law reports, a government database of laws or judgments, the official gazette, or a ministry or agency website.
- **Official gazette**: the government publication in which laws are officially printed.
- **Secondary source**: anything that is not an official source. Examples: a law firm's website, an NGO report, a news story, an encyclopaedia.
- **In force**: valid on a given date: passed, started and not repealed.
- **Amendment**: a later law that changes an earlier law.
- **ILO**: the International Labour Organization, the UN agency for work.
- **C189**: ILO Domestic Workers Convention, 2011 (No. 189). "C189 art 10" means its article 10.
- **ISO code**: an international standard short code for a country. Court Decisions uses two letters (ISO 3166-1 alpha-2, for example `PH` = Philippines). Domestic Workers also gives three letters (alpha-3, for example `PHL`).

### 2.4 Words about statistics

- **Inter-coder reliability**: how often two coders, working separately, give the same code.
- **Raw agreement**: the share of items on which two coders gave the same code. Example: same code on 80 of 100 items = 80%.
- **Cohen's kappa (κ)**: raw agreement corrected for the agreement two people would reach by chance. 1 = always agree. 0 = no better than chance. Above about 0.6 is usually read as good.
- **Weighted kappa**: a version of kappa for ordered codes such as 2, 1, 0. Codes one step apart (for example 2 and 1) get partial credit.
- **95% confidence interval**: the range in which the true value very probably lies, given the size of the sample.
- **Random sample**: items picked by chance, so that each item has a known chance of being picked.
- **Stratified sample**: a random sample drawn separately from each group (for example each region), so that every group is represented.
- **Seed**: a number that fixes a computer's random draw, so that anyone can repeat exactly the same draw.
- **Text feature**: a number, or a yes or no, that a computer program makes by reading the text of a judgment (section 3.6). It is not a code. Example: how often words about a withheld passport appear, per 1,000 words of the judgment.
- **Leakage**: when information about the answer slips into what a computer program reads, so that the program seems to predict well without learning anything. Example: a program that reads "the appeal is dismissed" and then "predicts" that the migrant side lost.
- **Out-of-sample test**: checking a computer model on cases it was not built from. Example: build the model on Lebanese and Qatari decisions, then test it on Turkish decisions.

## 3. How the data are made, and how sure we are

### 3.1 Three levels of checking

Every court decision has a `status`. It tells you how far to trust the codes in that row.

| Code | Name | What it means | Example |
|---|---|---|---|
| `C` | Candidate | Found in a court database, a list or a search. Name, court, year and topic are known. Most other columns were filled by rule or by machine (section 3.3). Not checked by a person. | A Taiwan administrative court ruling found in the Judicial Yuan database |
| `S` | Secondary | A full entry. A person coded it (AI-assisted) from summaries, law reports or other secondary sources, and from the parts of the judgment that could be reached. Not yet checked line by line against the full judgment. | *Sameer Overseas Placement Agency v. Cabiles* (Philippines, 2014) |
| `P` | Primary | A full entry checked against the judgment itself, from an official source. | A decision whose every code was checked against the court's own text |

Every Domestic Workers row has an `evidence` column with two codes:

| Code | Meaning | Example |
|---|---|---|
| `P` | Coded from the official text of the law | UAE weekly rest, coded from Federal Decree-Law 9/2022 on the official portal |
| `S` | Coded from secondary sources; not yet checked against the official text | A row coded from an ILO country profile |

### 3.2 How the full entries were chosen

- The 257 full entries (225 `S` and 32 `P`, on 11 December 2026) were **chosen by hand**.
- They are decisions that IMR, other researchers or the press had already named as important, plus decisions added to fill gaps by region.
- They are **not** a random sample of all migration cases.
- 197 of the 257 were won by the migrant side. Results about outcome or follow-up describe important cases, not all cases.
- The candidates (`C`) come much closer to a full list of what courts publish online. But they depend on which courts publish online and which websites we could reach. Asia, and Taiwan in particular, has many more rows than other regions.

### 3.3 Codes filled by rule or by machine

- **First coding.** IMR staff coded the full entries and the domestic-worker features with the help of an AI system. A person edited every code.
- **Candidate rows.** For `C` rows, the columns `tier`, `forum`, `level`, `region` and `branch` were set by computer rules that read the court's name, the parties and the listing text. A person corrected them only where they noticed a mistake. Treat them as machine codes. The `machine_coded` column does **not** list them.
- **The 8 December 2026 pass.** A program filled empty `sector`, `issues`, `situations`, `question` and `holding` cells from each row's own text, using keyword rules (`build/coding-gaps/classify.py`). The `machine_coded` column names every cell filled this way. No person checked them.
- Machine codes are never counted as a coder when we measure reliability.

### 3.4 Versions

- This is version 1.5. Earlier versions are kept unchanged: version 1.4 (17 December 2026) in `docs/codebook/codebook-v1.4.md`, version 1.3 (17 December 2026) in `docs/codebook/codebook-v1.3.md`, version 1.2 (16 December 2026) in `docs/codebook/codebook-v1.2.md`, version 1.1 (12 December 2026) in `docs/codebook/codebook-v1.1.md`, and version 1.0 (11 December 2026) in `docs/codebook/codebook-v1.0.md`.
- Any change to a definition, an allowed answer or a rule creates a new version number, and a line in section 8.
- The data files are released on Zenodo with their own version numbers. Example: v2026.12, DOI 10.5281/zenodo.24737675. Each release names the codebook version it follows.

### 3.5 Always code from the most detailed source

This rule applies to every code in every IMR database, to IMR's own coding and to second coding.

A code is only as good as the source it comes from. A summary or a news report leaves things out, and it can be wrong. So every code must be based on the most detailed information that can be found.

Sources, from most detailed (level 1) to least detailed (level 5):

| Level | Source | Examples |
|---|---|---|
| 1 | The full text, from an official source | The whole judgment on the court's website; the law as amended (consolidated) in the official gazette or government database, with its implementing regulations |
| 2 | The full text, from another site | The whole judgment on a legal information site (for example SAFLII, Kenya Law, PacLII, Refworld); the whole law on a law library site |
| 3 | An official summary | The court's own summary or press release; a ministry's official explanation of a law |
| 4 | A secondary summary | A law-report headnote, an article, a book, an NGO or ILO report, a law firm's note, IMR's own record |
| 5 | A news report | A newspaper or news website |

Rules:

1. Use the most detailed source you can find. Start at level 1 and go down only if that level cannot be found.
2. Before you go down a level, search for at least 15 minutes: the court's or ministry's website, the national case-law or law database, the official gazette, and legal information sites.
3. Read the full text, not only its summary. For a judgment, read at least the facts, the reasons on each point you code, and the operative part. For a law, read the article itself, the definitions, and any later amendment or regulation that changes it.
4. Never code from a summary (level 3 or 4) or a news report (level 5) when the full text (level 1 or 2) is available.
5. If you have two sources, code from the more detailed one. If they disagree, the more detailed one wins. Write the difference in the notes.
6. A code from a level 3, 4 or 5 source covers only what that source says plainly. Where it says nothing, write `unclear` (coders) or leave the cell blank (published data). Never fill a gap with a guess, with IMR's earlier record or with what probably happened.
7. Write the level you used at the start of the notes, followed by the link. Example: "SOURCE 1: https://elibrary.judiciary.gov.ph/...". For level 5, also start with "NEWS ONLY:" (section 4.15).
8. If a more detailed source is found later, code again from it, and replace the earlier code. Do not keep the old code beside the new one.
9. A court decision can be marked `P` only if it was checked against a level 1 source. A domestic-worker row can be marked `P` only if it was coded from a level 1 source.

### 3.6 Text features made by machine

A text feature is a number, or a yes or no, that a computer program makes by reading the text of a judgment. IMR uses text features for research on the data. Example: to test whether the words of a judgment say more about who won than the codes in section 4 do.

A text feature is **not a code**. It is not chosen by a person, and it is not checked by a person. These rules apply to every text feature:

1. **Kept apart from the codes.** A text feature is never written into `decisions.csv` or any other coded data file. It never fills, changes or replaces a code. It is kept in its own file, with one row for each decision and feature. Example of a row: decision id, `withheld_documents`, `2.4`.
2. **Labelled as machine.** Every file, table or chart that uses a text feature says: "machine-made text feature, not checked by a person".
3. **Source text recorded.** For every decision, the file records where the text came from: the link, the date it was fetched, the source level (section 3.5) and which parts of the judgment were read (facts, claims of the parties, reasons). Example: "SOURCE 1: https://...; fetched 20 January 2027; facts and claims only".
4. **The result is never read.** Before a text feature is made, the operative part (section 2.2) and everything after it are removed from the text. Words that announce the result are replaced by a neutral mark. Example: "the appeal is dismissed" becomes "the appeal is [RESULT]". The list of such words is fixed for each language before any result is seen, and it is published with the features. This rule prevents leakage (section 2.4).
5. **IMR's own summaries are never read.** The columns `question`, `holding`, `plain_en` and `plain_id` were written by people who knew the result. A text feature made from them would contain the answer.
6. **Fixed in advance.** Word lists, instructions given to a language model, and program versions are written down and dated before any result is seen. A change makes a new version of the feature (example: `themes-v2`). The old version is kept.
7. **Two machines for language-model features.** If a text feature is made by asking a language model a question (example: "Does the court discuss unpaid wages? Answer yes or no"), two different language models answer separately, with the same instructions. The share of decisions on which they agree is reported. A feature on which they agree for less than 80% of decisions is not used.
8. **The instructions never include IMR's codes.** A language model is never shown IMR's existing code for the same decision. Otherwise its answer only repeats ours.
9. **Not a coder.** A text feature never counts as a coder when reliability is measured (section 6), like every other machine code (section 3.3).
10. **Full texts stay private.** IMR keeps the fetched judgment texts for research only and does not republish them. Published files hold only the text features and the word lists, unless a source's terms of use allow more.

## 4. Court Decisions database

**Files**: `data/court-decisions/decisions.csv` (also `decisions.json`). One row is one decision of one court. If several courts decided the same dispute, each decision we hold is its own row. Short definitions are repeated in `data/court-decisions/codebook.csv`.

### 4.1 How to code one decision, step by step

1. Find the most detailed source (section 3.5). Use the link in `sources`, the court's own website first.
2. If no link works, search for the case name and number on the court's website, the national case-law database and legal information sites, for at least 15 minutes.
3. If you can only find news reports, follow section 4.15 (news only).
4. Read the full judgment: the facts, the reasons on each point you code, and the operative part. A summary can help you find your way, but never code from it when the full text is available.
5. Fill in the columns in the order of this section.
6. Start the notes with the source level and link (section 3.5, rule 7). For every code, write the page or paragraph you relied on. Example: "SOURCE 1: <link>; outcome paras 45-60".
7. If a rule does not settle a code, write `unclear` and explain in the notes.

### 4.2 Identity of the decision

| Column | What it records | Rule | Example |
|---|---|---|---|
| `id` | IMR's identifier for the row. It is also the web address `/court-decisions/d/<id>/` | Lower case with hyphens. Never change it. | `sameer-2014` |
| `name` | The case name as usually cited | Use the court's own form. If the court does not publish party names, use the docket number and a short description. | `Sameer Overseas Placement Agency v. Cabiles` |
| `court` | The court or body that decided | Write it in English. | `Supreme Court of the Philippines` |
| `date` | Date of the decision | Write `YYYY-MM-DD`. If only the month or year is confirmed, write `YYYY-MM` or `YYYY`. | `2014-08-05` |
| `citation` | Docket number or law-report citation | Copy it as the court or the report gives it. | `G.R. No. 170139` |
| `country` | The state whose law or conduct was at issue | Two-letter ISO code. For a regional or international body, the state that answered the complaint. For an advisory opinion, a code for the body's system: `XA` or `XM` = Inter-American system (both codes are in use; treat them as the same), `XF` = African system, `XI` = a global body. | `PH` |

### 4.3 `region`

**What it records**: the region of the state in `country`. It is used to sort and group.

Rules for `region`:

1. For a national court, use the region of its state.
2. For a regional body, use the region of that body: the Inter-American system = `latam`; the African system and the ECOWAS Court = `africa`; the European Court of Human Rights = `europe`.
3. For a global body, always use `intl`.

| Code | Covers | Example |
|---|---|---|
| `asia` | East, Southeast, South and Central Asia | `TW`, `PH`, `IN` |
| `africa` | All African states | `ZA`, `KE` |
| `mideast` | Middle East outside the Gulf states | `LB`, `JO`, `IL`, `TR` |
| `gulf` | The six Gulf Cooperation Council states | `AE`, `SA`, `QA`, `KW`, `BH`, `OM` |
| `latam` | Latin America and the Caribbean | `BR`, `CL`, `MX` |
| `pacific` | Pacific states, including Australia and New Zealand | `NZ`, `FJ` |
| `europe` | European states | `GB`, `FR` |
| `americas` | United States and Canada | `US`, `CA` |
| `intl` | Every decision of a global body (the International Court of Justice, a UN treaty body, an ILO supervisory body), whatever state it concerns | *Avena* (Mexico v. United States), International Court of Justice, 2004 |

### 4.4 Where the court sits: `tier`, `level`, `forum`

**`tier`**: what kind of body decided.

| Code | Meaning | Example |
|---|---|---|
| `national` | A court or tribunal of one state | Supreme Court of the Philippines |
| `regional` | A regional human rights body | Inter-American Court of Human Rights |
| `international` | A global court or a UN treaty body | UN Human Rights Committee |

**`level`**: the body's place in its hierarchy.

| Code | Meaning | Example |
|---|---|---|
| `apex` | The highest court of the state, or its constitutional court | Constitutional Court of Indonesia |
| `appeal` | An appeal court below the highest court | Court of Appeal of Malaysia |
| `first` | A court or tribunal hearing the case for the first time | Hong Kong District Court; a labour tribunal |
| `regional` | A regional body deciding a case | African Court, in a complaint against Tanzania |
| `advisory` | A regional or international body giving an advisory opinion | Inter-American Court, OC-18/03 |
| `international` | A global court or treaty body deciding a case | UN Committee on the Elimination of Discrimination against Women, deciding a complaint |

Rules for `level`:

1. If the highest court hears the case for the first time (for example a constitutional petition), still choose `apex`.
2. Choose `appeal` for any court that hears appeals but is not the highest court.

**`forum`**: whose courts these are, seen from the migrant.

| Code | Meaning | Example |
|---|---|---|
| `destination` | A court of the country where the migrant works or lives as a migrant | A Hong Kong court in a case by an Indonesian domestic worker |
| `origin` | A court of the migrant's own country | A Philippine court in a case by a Filipino worker against a Philippine agency |
| `national` | A court of one state, in a case about who belongs to that state, where neither label fits | A case on whether the children of a citizen mother and a foreign father are citizens |
| `regional` | Same as `tier` = `regional` | Inter-American Court |
| `international` | Same as `tier` = `international` | UN Human Rights Committee |

Rules for `forum`:

1. Ask: where does the migrant at the centre of the case come from, and where do they work or live?
2. If the court is in the country of work or residence, choose `destination`.
3. If the court is in the migrant's own country, choose `origin`.
4. Choose `national` only if the case is about citizenship or membership of the state, and not about a migrant's journey.
5. If the case concerns many migrants (for example a challenge to a law), choose by where those migrants are: migrants arriving or living in the state = `destination`; citizens leaving to work abroad = `origin`.

### 4.5 `branch` (type of case)

**What it records**: the kind of proceeding that brought the case to this court.

| Code | Meaning | Example |
|---|---|---|
| `criminal` | The state prosecutes a person, including bail, custody and appeals in that prosecution | Prosecution of an employer for abusing a domestic worker |
| `private` | A dispute between private parties: worker against employer or agency, about wages, contract, injury or similar. Includes labour courts and tribunals | A worker's claim against a recruitment agency for unpaid salary |
| `administrative` | A case against a government body or public fund about its decision or about a person's status, in any court, on ordinary legal grounds | An appeal against a deportation order; a claim against the State to be registered as a citizen; a writ petition against one refused visa |
| `constitutional` | A proceeding whose purpose is to review a law or state act against the constitution or fundamental rights, including complaints to a constitutional court (amparo, habeas corpus, tutela, individual application). Also every complaint to, and advisory opinion of, a regional or international body | A petition to a constitutional court against a migrant worker law |

Rules for `branch`:

1. Code the kind of proceeding, not the arguments made in it.
2. Look at who started the case, against whom, and under which procedure. Then ask the questions in rules 3 to 8, in this order, and stop at the first yes.
3. Is the case before a regional or international body? Code `constitutional`.
4. Is it a complaint to a constitutional court, or to a court sitting as one, through a procedure that exists to protect fundamental rights (amparo, habeas corpus, tutela, individual application, constitutional complaint)? Code `constitutional`, even if the complaint is about a criminal case or a labour case.
5. Does the state prosecute a person? This includes bail, custody and appeals in that prosecution. Code `criminal`.
6. Is the main purpose of the case to strike down or test a law or a general rule against the constitution? Code `constitutional`. This includes a public-interest petition asking the court to order the government to protect a whole group of migrants.
7. Is the other side a government body or a public fund (a ministry, the immigration authority, the civil registry, the State, a social security fund), and is the case about its decision or about a person's status? Code `administrative`. This applies in any court, including civil courts, labour courts and writ petitions about one person's permit, visa, registration or nationality.
8. Otherwise, private persons or companies are on both sides: code `private`.
9. A case keeps the branch of how it started, even if the court also decides a constitutional point along the way. Example: *Sameer v. Cabiles* began as a worker's salary claim against her recruiter. The Supreme Court also struck down a statute. The code is `private`.
10. An administrative case stays `administrative` even if the migrant relies on constitutional rights.
11. If you cannot find out how the case started, write `unclear` and say why in the notes.

Examples:

- A man asks a Lebanese civil court to declare that he is Lebanese, because he lived in Lebanon in 1924. The State is the other side = `administrative` (rule 7).
- A foreign worker files a writ petition in a High Court against the refusal to extend his own visa = `administrative` (rule 7). A writ petition asking the court to order the government to protect all workers sent to one country = `constitutional` (rule 6).
- A man convicted of trafficking asks a constitutional court, by habeas corpus, to cancel his conviction = `constitutional` (rule 4).

Note for analysis: all regional and international cases are `constitutional`. To separate them from national constitutional cases, combine `branch` with `tier`.

### 4.6 `outcome`

**What it records**: whether the migrant side won in this court.

| Code | Meaning | Example |
|---|---|---|
| `won` | The court granted the migrant side's central claim (rules 8 to 17) | A worker is awarded unpaid wages |
| `lost` | The court did not grant the central claim | A worker's appeal against deportation is dismissed |
| `advisory` | An advisory opinion; nobody wins or loses | Inter-American Court, OC-18/03 |
| `unknown` | Not yet coded. Used only in the published data for candidate rows | Most `C` rows |

Rules for `outcome`:

**Where to read it**

1. Code from the operative part of the judgment. If, after the search in section 3.5, you can find only a summary, a headnote or a news report, code from what that source says the court decided, and start the notes with the source level, for example "SOURCE 4: <link>". Write `unclear` only if the source does not say what the court decided. Never code from the court's reasons alone when they do not say what was ordered. A decision coded from a summary or a news report cannot be marked `P`.

**Who the migrant side is**

2. Decide who the migrant side is (rules 3 to 7).
3. In a prosecution of someone accused of harming migrants (an employer, recruiter or trafficker), the migrant side is the victims.
4. In a prosecution of a migrant, or of someone who spoke or acted for migrants, the migrant side is the accused.
5. If a migrant is accused of harming other migrants (for example trafficking them), rule 3 applies: the migrant side is the victims.
6. If the party is a recruitment agency or an employer, the migrant side is the workers the decision affects. Judge the result by rule 15: which result protects them.
7. If no party is a migrant and the decision decides no rule that applies to migrants, write `unclear` and start the notes with "SCOPE?". IMR then decides whether the decision belongs in the database.

**What the central claim is**

8. Find the central claim: the main thing the migrant side wanted from this court. Rules 9 to 17 say what it is in common kinds of case.
9. In a money claim: payment. Even a smaller sum than claimed counts as granted.
10. If the migrant side asked for several kinds of money, find the main kind: the one the case is mostly about, usually the largest sum asked. Code `won` if the court awards any part of the main kind. Code `lost` if it awards only smaller kinds. In both cases start a line in the notes with "PARTLY:" and list what was granted and what was refused.
11. In a detention case: release, or a finding that the detention was unlawful.
12. In a deportation or residence case: being allowed to stay, or cancelling the removal order.
13. In a prosecution of someone who harmed migrants: conviction on at least one charge for harming them. If several accused are prosecuted, one conviction on such a charge is enough.
14. In a prosecution of a migrant: acquittal on the most serious charge, or the conviction quashed.
15. In a challenge to a law or rule: the result that protects migrants, whether that means striking the rule down or keeping it.
16. In an appeal: the change to the lower decision that the migrant side asked for.
17. If the migrant side made several complaints, the central claim is the complaint about the migration measure itself: removal, detention, residence, work permission, wages, abuse or the like. A win only on a side complaint (the length of the proceedings, legal costs, a procedural right) while the central claim fails = `lost`. Write "PARTLY: won on ..." in the notes.
18. Judge the result from the migrant side's position, not from who filed the case. Example: in Indonesia's Constitutional Court decision 127/PUU-XXI/2023, someone asked the court to take fishers and ship crew out of the migrant worker protection law. The court refused. Fishers stay protected, so the code is `won`.

**Results that are not a final decision on the claim**

19. Code the result of this decision only, even if the case goes on in another court.
20. If the court refuses to hear the claim (no jurisdiction, no standing, out of time, not admissible), code `lost`.
21. If the court cancels a decision against the migrant side and sends the case back to a lower court (remand), code `won` and write "remanded" in the notes.
22. If the court sends the migrant's request back to a government body, with a direction to decide it again or to decide it within a set time, code `won` and write "sent back to agency" in the notes.
23. An interim order (bail, custody, a stay of deportation, an interim payment, an order to show cause) is `won` if it gives the migrant side what it asked for at this step, and `lost` if it refuses it. Start the notes with "INTERIM:".
24. A case withdrawn, or closed with no order for the migrant side, is `lost`. A settlement recorded by the court is `won` if the migrant side receives what it asked for, or part of the main kind of money (rule 10). Write "SETTLED:" in the notes.

**Challenges to several provisions of a law**

25. If a law is challenged on several provisions, count only the provisions the court decided on their merits in this decision. Leave out provisions it refused to hear or said were already decided in an earlier case. Code `won` if the migrant side wins on more than half of the counted provisions, and `lost` if it wins on half or fewer. List the counted provisions in the notes.

Examples:

- *HKSAR v. Law Wan-tung* (Hong Kong, 2015): the employer of Erwiana Sulistyaningsih was convicted on 18 of 20 charges = `won` (rule 13).
- *Parti Liyani v. Public Prosecutor* (Singapore, 2020): the domestic worker was acquitted on appeal = `won` (rule 14).
- *Sarbananda Sonowal v. Union of India* (India, 2005): the court struck down a law that protected people accused of being foreigners = `lost` (rule 15).
- A Lebanese Labour Arbitration Council ruling from 1969 is known only from a published summary. The summary says a Syrian worker dismissed for having no work permit is still owed dismissal pay = `won`, with "SOURCE 4" in the notes (rule 1).
- A foreign woman complains to a constitutional court about her deportation and about how long her case took. The court rejects the deportation complaint and awards damages only for the delay = `lost`, with "PARTLY: won on length of proceedings" (rule 17).
- A recruitment agency asks a constitutional court to strike down a rule that agencies must deposit a guarantee for workers' unpaid wages. The court keeps the rule. The workers stay protected = `won` (rules 6 and 15).
- A detained migrant asks a High Court for bail while his appeal against deportation is heard. Bail is refused = `lost`, with "INTERIM: bail refused" (rule 23).

### 4.7 `follow_up`

**What it records**: whether what the decision ordered was actually done.

| Code | Meaning | Example |
|---|---|---|
| `carried` | Everything the decision ordered was done | The wages were paid; the law was amended as ordered |
| `partly` | Some of it was done, or a payment was made only in part | Two of three ordered reforms were made |
| `not` | A source says it was not done | A later court finds the employer never paid |
| `unknown` | You searched and found nothing either way, or nobody has searched yet | Most rows |
| `none` | The decision ordered nothing that needed doing | A claim was dismissed; an advisory opinion |

Rules for `follow_up`:

1. Ask what the operative part ordered. Then ask whether it was done.
2. Follow the order, not the winner. A decision the migrant side lost can still order something. Example: *Sonowal* struck down a law; the law stopped applying = `carried`, although the outcome is `lost`.
3. If the decision ordered nothing (claim or petition dismissed, appeal dismissed, advisory opinion), choose `none`.
4. Search for about 15 minutes.
5. Look first for official traces: a compliance or contempt order, an amendment in the official gazette, a ministry notice, a UN follow-up report.
6. Then look at news or NGO reports.
7. Choose `not` only if a source says the order was not carried out.
8. If you find nothing, choose `unknown`. Never choose `not` because you found nothing.
9. If sources disagree, write `unclear` and list them.
10. Paste the link you relied on in the notes.

### 4.8 `stages` (multi-value)

**What it records**: the points in the migrant's journey where the disputed events happened.

| Code | Stage | Typical facts | Example |
|---|---|---|---|
| `1` | Recruitment | Agencies, fees, debts, false promises, contracts signed at home | A recruiter charged illegal fees |
| `2` | Leaving | Exit permits, departure bans, pre-departure rules, travel and entry | A ban on women leaving to work as domestic workers |
| `3` | Working abroad | Wages, hours, abuse, housing, passports held, status while employed | An employer did not pay wages and kept the passport |
| `4` | Changing or losing the job | Dismissal, change of employer, end-of-service pay, losing status because the job ended | A worker was dismissed before the contract ended |
| `5` | Return and after, or staying on | Being sent or going home: repatriation, deportation, reintegration. Or staying: residence, asylum, family life | A worker was deported; a worker asked to stay with her child |

Rules for `stages`:

1. A disputed event is a fact the parties argue about or the court relies on to reach its decision.
2. Code a stage only if you can point to a sentence in the decision about an event in that stage. Background facts that nobody argues about and the court does not rely on do not count. Example: "she came to Hong Kong in 2009 to work" is background, not stage 2, unless the court decides something about that journey.
3. Give every stage in which a disputed event happened. Separate stages with a semicolon: `3;4;5`.
4. Code where the events happened, not where or when the case was filed.
5. A claim filed after the worker came home does not by itself make stage 5. Stage 5 needs a disputed event about going home, being sent home or staying.
6. Going home after dismissal counts as stage 5 only if the decision deals with it: for example who pays the ticket home, whether the worker was forced to leave, or money awarded because the worker was sent home before the contract ended (as in *Sameer v. Cabiles*). If the decision only mentions that the worker went home, do not code 5.
7. A recruitment agency being a party does not by itself make stage 1. Code 1 only if (a) a disputed fact is about recruitment: fees, debts, promises, the contract signed at home, or the placement; or (b) the court holds the agency liable because of the law on recruitment or the recruitment contract. Example of (b): a Philippine court holds the local manning or recruitment agency jointly liable with the foreign employer under the Migrant Workers Act (Republic Act 8042, section 10), as in *Sameer v. Cabiles* = `1`.
8. Stage 2 is about leaving home and getting into the destination country: exit permits, departure bans, pre-departure rules, visas obtained before travel, crossing the border, and irregular entry when the entry itself is what the court decides (for example a charge of illegal entry). Code 2 for these.
9. Everything that happens to a person who is already in the destination country and is about being removed or allowed to stay is stage 5: detention before removal, a deportation or removal order, an entry ban attached to a removal order (it looks forward to a future return, so it is part of being sent away), a residence permit, asylum or family life. Irregular entry that is mentioned only as the reason for a removal order is stage 5, not 2.
10. Cases about nationality or citizenship of a person living in the country (getting it, losing it, passing it to children) are stage 5 (staying).
11. If a case challenges a law rather than events in one person's life, code the stages that the challenged rule governs. Example: a challenge to a recruitment-fee rule = `1`; a challenge to a nationality law = `5`.
12. Leave `stages` empty only if the decision contains no event in a migrant's journey at all, and write why in the notes. If you have only a summary or headnote, code what it states, following the source rule (section 3.5); do not leave stages empty just because the text is short.

Examples:

- A worker was dismissed, not paid and deported = `3;4;5`.
- *Sameer v. Cabiles*: the agency's liability under the recruitment law (1), dismissal before the contract ended (4), and being sent home after dismissal, which the award depends on (5) = `1;4;5`.
- A seafarer claims disability benefits for an illness that began on board. Nobody argues about the flight home = `3`.
- A foreigner challenges a deportation order and the five-year entry ban that came with it = `5`.
- A person is prosecuted for crossing the border without papers = `2`.

### 4.9 `sector`

**What it records**: the kind of work the case is about.

Rules for `sector`:

1. Write one phrase from this list: `domestic work`, `care work`, `agriculture`, `fishing`, `seafaring`, `construction`, `manufacturing`, `mining`, `hospitality`, `health`, `entertainment`, `sex work (forced)`, `all sectors`.
2. If the work fits none of them, write the sector in two or three plain words. Example: `security work`.
3. If the case is about more than one sector, write each, separated by a comma. Example: `construction, domestic work`.
4. If the case is about work but the sources name no sector, write `work, sector not specified`.
5. If the case is not about work at all (for example citizenship, or an immigration offence), write `not specified`.
6. Do not add places or schemes in brackets.
7. On a worksheet with a drop-down list: choose `other` and write the sector in the notes; if several sectors fit, choose the main one and name the others in the notes.

Note: older rows hold about 90 different phrases, some with details in brackets. Group them before using `sector` in a statistical analysis, and publish the grouping. Most `sector` cells in candidate rows were machine-coded.

### 4.10 `issues` (multi-value)

**What it records**: the legal issues that the court decided.

Rules for `issues`:

1. Choose only from the labels in the table below.
2. Give a label only if the court decided that issue. Do not add topics that are only mentioned.
3. Give every label that applies. Separate them with a semicolon.
4. Some labels overlap. Always use the first label of each pair and never the second: `dismissal` (not `dismissed`); `investigation` (not `investigate`); `employment` (not `work`); `discrimination` (not `statusdisc`, unless the decision is specifically about unequal treatment because of immigration status); `abuse` for harm by an employer or private person, `violence` only for attacks by others, such as officials or strangers.
5. `criminal` means a criminal case against the migrant. A criminal case against an employer or trafficker is not `criminal`; use `abuse`, `forced` or `trafficking`.

| Label | Meaning | Example |
|---|---|---|
| `abuse` | Physical, sexual or verbal abuse of the worker | An employer beat a domestic worker |
| `access` | Access to a court, a lawyer, an interpreter or a public service | A worker was refused an interpreter at trial |
| `asylum` | Asking for protection as a refugee or asylum seeker | A refugee claim |
| `children` | Children of migrants: schooling, care, custody, birth registration | A migrant's child is refused school enrolment |
| `climate` | Moving because of climate change or disasters | A claim to stay after a cyclone destroyed the home country's village |
| `consular` | Help from the worker's own embassy or consulate | An arrested foreigner was not told of the right to call the consulate |
| `contract` | The employment contract: its terms, breach, or a contract substitution | The employer changed the contract after arrival |
| `coverage` | Whether a law or scheme covers migrants at all | A labour law leaves out domestic workers |
| `criminal` | A criminal case against the migrant | A worker prosecuted for working without a permit |
| `criminalisation` | Making migration itself a crime | Prison for illegal entry |
| `death` | A worker who died; compensation for the family | A worker died on a construction site |
| `debt` | Debts owed to recruiters or employers | Wages withheld to repay recruitment debt |
| `detention` | Locking up migrants: immigration detention, arrest | Detention pending deportation |
| `disability` | Disability of the worker | A worker was dismissed after becoming disabled |
| `discrimination` | Unequal treatment because of nationality, race, sex, religion or migrant status | Foreign workers paid less than nationals |
| `dismissal` | Unfair or unlawful firing | A worker fired for falling ill |
| `dismissed` | Do not use; use `dismissal` | |
| `employment` | Employment in general, when no narrower label fits | A dispute about employment status |
| `equality` | Equal treatment with nationals: same pay, same rights | A claim to equal benefits with citizens |
| `exit` | Leaving a country: exit permits, travel bans, passports held | An exit permit was required to leave |
| `expression` | Freedom of speech, protest or the press | A worker deported for organising a protest |
| `expulsion` | Being sent out of the country: deportation, removal | A deportation order |
| `extradition` | Being handed over to another country for a criminal case | A request to send a worker to face trial abroad |
| `family` | Family life: marriage, spouses, family reunion | A spouse is refused a visa |
| `fees` | Recruitment or placement fees charged to the worker | An agency charged six months' wages as a fee |
| `force` | Force used by police or officials | Police beat migrants during a raid |
| `forced` | Forced labour, bonded labour, servitude or slavery | A worker held and made to work without pay |
| `health` | Health care and medical treatment | A migrant refused emergency treatment |
| `hours` | Working hours, overtime and rest days | No weekly rest day |
| `housing` | Housing and living conditions | A worker forced to sleep in a storeroom |
| `injury` | Injury or illness at work, and compensation | A worker injured by a machine |
| `investigate` | Do not use; use `investigation` | |
| `investigation` | An investigation by police or inspectors, including the state's duty to investigate | Police failed to investigate a trafficking report |
| `mobility` | Freedom to change employer or move from job to job | A worker needs the employer's consent to change jobs |
| `nationality` | Citizenship and statelessness | A child born in the country is refused citizenship |
| `noncitizen` | Rights of non-citizens in general | Whether a constitutional right protects foreigners |
| `nonrefoulement` | The rule against sending someone back to a place where they face serious harm | A claim not to be returned to face torture |
| `political` | Political rights or political activity | A ban on migrants joining political parties |
| `pregnancy` | Pregnancy and maternity of the worker | A worker deported for becoming pregnant |
| `punish` | The state's duty to punish forced labour or trafficking | A claim that the state failed to prosecute traffickers |
| `recruitment` | Recruitment agencies and the recruitment process | An agency's licence is cancelled |
| `registration` | Registration of workers, agencies or employers with the authorities | A rule that workers must register before leaving |
| `repatriation` | Bringing workers home | Who pays for a stranded worker's flight home |
| `residence` | Permission to live in the country: visa, residence permit | A residence permit is not renewed |
| `retaliation` | Punishment for complaining | A worker reported for theft after asking for wages |
| `status` | Immigration status, including working without papers | A worker without a permit claims wages |
| `statusdisc` | Unequal treatment because of immigration status | Undocumented workers excluded from a union law |
| `study` | Foreign students | A student visa holder works too many hours |
| `trafficking` | Trafficking in persons | A trafficking prosecution |
| `union` | Trade unions; joining or forming a union | Migrant workers barred from union office |
| `violence` | Violence against the worker by officials or strangers | An attack on migrants by a crowd |
| `vote` | The right to vote | Workers abroad unable to vote at home |
| `wages` | Unpaid or underpaid wages | Three months' wages not paid |
| `welfare` | Social security, pensions and welfare benefits | Migrants left out of a pension scheme |
| `work` | Do not use; use `employment` | |
| `work permission` | Permission to work: work permit, employment pass | A work permit is refused |

Note: older rows contain the labels marked "Do not use". Treat each as the same as the label it points to.

### 4.11 `situations` (multi-value)

**What it records**: everyday descriptions used on the website, so that a worker can find decisions about a situation like theirs. It is a search aid. Do not use it in an analysis in place of `issues`.

| Code | Website wording | Example |
|---|---|---|
| `wages` | Wages not paid | Three months unpaid |
| `passport` | Passport kept by employer | The employer holds the passport |
| `employer` | Could not change employer | Consent needed to change jobs |
| `dismissed` | Dismissed or sent home | Fired and put on a plane |
| `forced` | Forced labour or trafficking | Locked in and made to work |
| `injury` | Hurt or injured at work | Injured by a machine |
| `fees` | Recruitment and the agency | Charged a large fee |
| `union` | Joining a union | Barred from a union |
| `discrimination` | Treated worse as a foreigner | Paid less than nationals |
| `housing` | Living in the employer's home | Forced to live in |
| `residence` | Residence and staying on | Permit not renewed |
| `arrest` | Arrested, detained or expelled | Detained for deportation |
| `health` | Health care | Refused treatment |
| `coverage` | Who the law protects | Domestic workers left out of labour law |
| `welfare` | Food and support in a crisis | No food aid during a lockdown |

Rule: give every situation that fits the facts. In machine-coded rows, situations were derived from the issues.

### 4.12 `arguments` (multi-value; full entries only)

**What it records**: the legal arguments made for the migrant side, and whether the court accepted each.

Rules for `arguments`:

1. Use only codes from `data/court-decisions/argument-codes.csv`. Each code stands for one sentence. Example: `status` = "Labour rights apply whatever a worker's immigration status".
2. Write each code, then `=1` if the court accepted the argument, or `=0` if the court rejected it.
3. Separate entries with a semicolon. Example: `status=1;equality=0`.
4. Code an argument only if the court answered it. Leave out arguments the court did not decide.
5. If the court accepted the argument's sentence but with limits, write `=1` and describe the limits in the notes.
6. If an argument fits no code, do not invent a code. Write the argument in your own words in the notes.
7. New codes are added only by IMR, in a new version of this codebook.

`arguments.csv` repeats the same information with one row per argument, for counting.

### 4.13 `reasoning_tools` (multi-value; full entries only)

**What it records**: the ways of reasoning the court used. The 17 codes are defined in `data/court-decisions/reasoning-tools.csv`: `exante`, `policy`, `lca`, `agency`, `rule`, `standard`, `slope`, `analogy`, `abstraction`, `remedy`, `baseline`, `procedure`, `text`, `precedent`, `authority`, `substance`, `proof`. Most come from Ward Farnsworth, *The Legal Analyst* (2007).

- These codes were set by computer rules from the argument codes and the wording of the question and holding (AI-assisted).
- They have not been checked against the judgments.
- They are not part of second coding.
- Use them to explore, not as tested measures.

### 4.14 Text written about the decision

| Column | What it holds | Example |
|---|---|---|
| `question` | The legal question the court answered, in one sentence | "Is the three-month cap on salary claims constitutional?" |
| `holding` | The court's answer, in one or two sentences | "No. The worker recovers salary for the unexpired term." |
| `plain_en` | A plain-language summary in English, for non-lawyers | |
| `plain_id` | The same summary in Indonesian | |
| `sources` | Links to the judgment and to where IMR found it, official sources first, separated by spaces | |

These texts are AI-assisted and edited by a person. Where `machine_coded` names `question` or `holding`, they were written from the court's own listing. Always check the judgment before quoting them.

### 4.15 Decisions known only from news reports

1. Search for up to 15 minutes for the decision itself: the court's website, the national case-law database, the official gazette.
2. If you find it, code from the decision. Put its link and docket number in the notes.
3. If you do not find it, code only what the news reports state plainly.
4. Where the reports say nothing, write `unclear`.
5. Never fill a gap from IMR's own record or from guesswork.
6. Start the notes with "NEWS ONLY:" and list the reports you used.
7. A row known only from news can never be marked `P`.

### 4.16 Bookkeeping columns

| Column | What it records | Example |
|---|---|---|
| `status` | `C`, `S` or `P` (section 3.1) | `S` |
| `last_checked` | The date IMR last checked or changed the row, `YYYY-MM-DD` | `2026-12-10` |
| `machine_coded` | The cells filled by the 8 December 2026 machine pass: any of `sector`, `issues`, `situations`, `question`, `holding`, separated by semicolons. Empty = no cell in the row came from that pass. It does not cover the rule-set columns of candidate rows (section 3.3) | `sector;issues` |

### 4.17 Worked example

*Sameer Overseas Placement Agency v. Cabiles*, Supreme Court of the Philippines, 5 August 2014.

Facts: a Philippine agency recruited a Filipina worker for a job in Taiwan. She was dismissed early and sent home. She claimed her salary for the rest of the contract. A law limited such claims to three months' salary. The operative part ("WHEREFORE ... SO ORDERED") declares the limit unconstitutional and orders the agency to pay.

| Column | Code | Why (rule) |
|---|---|---|
| `tier` | `national` | A court of one state (4.4) |
| `level` | `apex` | The highest court (4.4) |
| `forum` | `origin` | A court of the worker's own country (4.4, rule 3) |
| `branch` | `private` | It began as her claim against the agency (4.5, rule 9) |
| `outcome` | `won` | She was awarded the salary she claimed (4.6, rule 9) |
| `follow_up` | `unknown` | No source found on payment (4.7, rule 8) |
| `stages` | `1;4;5` | Agency liability, early dismissal, sent home (4.8) |
| `arguments` | `equality=1;reenact=1;recruiter=1` | Three arguments, all accepted (4.12) |

## 5. Migrant Domestic Workers database

**Files**:

- `data/domestic-workers/codings.csv`: one row per jurisdiction and feature;
- `data/domestic-workers/codebook.csv`: the 25 features, and what 2, 1 and 0 mean for each, in English and Indonesian;
- `data/domestic-workers/instruments.csv`: the international instruments used as benchmarks;
- `data/domestic-workers/treaty-status.csv`: whether each country has ratified C189 and related treaties.

### 5.1 Columns of `codings.csv`

| Column | What it records | Example |
|---|---|---|
| `country`, `country_name`, `iso3` | The jurisdiction, with two- and three-letter ISO codes | `AE`, `United Arab Emirates`, `ARE` |
| `role` | `destination` = the country where migrant domestic workers work; `origin` = their home country. A country can have rows in both roles | `destination` |
| `feature`, `feature_name` | What is measured: one of the 25 features (17 for destinations, 8 for origins) | `rest`, `Weekly rest` |
| `benchmark` | The international standard the feature is measured against | `C189 art 10(2)` |
| `value` | `2`, `1` or `0`, as defined for that feature in `codebook.csv`. Blank = not yet coded | `2` |
| `value_label` | The words that go with the value | "At least 24 consecutive hours ..." |
| `note` | What the law says, in short, and anything that made the choice hard | |
| `source` | The law and article relied on | `FDL 9/2022 art. 11` |
| `evidence` | `P` or `S` (section 3.1) | `P` |
| `coded` | The date of coding. The code describes the law in force on that date | `2026-11-11` |
| `last_checked` | The date IMR last checked or changed the row | `2026-11-11` |

### 5.2 How to choose 2, 1 or 0, step by step

1. Read `feature_name`: what is measured.
2. Read `benchmark`: the international standard.
3. Read what 2, 1 and 0 mean for that feature in `codebook.csv`. These are the only answers allowed.
4. Find the law in force on the coding date that applies to domestic workers in that jurisdiction. Check, in this order: a law only for domestic workers; the general labour law, if it covers domestic workers; regulations made under those laws.
5. Read the full text of each article you rely on, from the most detailed source (section 3.5). Use the consolidated text with all amendments. A table or summary (for example an ILO country profile) is a level 4 source: use it only to find the law, never to code, unless the text itself cannot be found.
6. Choose the highest level whose description the law fully meets.
7. Write the law and article in `source`. Start `note` with the source level and link (section 3.5, rule 7), then a short explanation.

### 5.3 Rules for hard cases

1. **Two conditions in one level.** If a level names two conditions, the law must meet both. Example: `con` (written contract) is 2 only if a written contract is required and it must be in a language the worker understands. If the law meets only one condition, go down to the next level whose description the law fully meets.
2. **Language rule without a written contract.** For `con`, if there is a language rule but no written contract is required, choose `0`, and explain in the note.
3. **No rule at all.** If no law deals with the matter, choose the level that describes "no rule" for that feature. That is usually 0.
4. **General rules count.** A rule for all workers that also covers domestic workers counts. Say so in the note.
5. **Law, not practice.** Code what the law requires, not what happens in practice. Write known gaps in practice in the note.
6. **Federal and local law.** Code the law of the jurisdiction in the row. If the matter is left to provinces, states or emirates, say so in the note and code the national rule, or its absence.
7. **A rule that only applies to some domestic workers** (for example only those hired through an agency): code the rule that applies to most migrant domestic workers, and explain in the note.
8. **Doubt between two levels.** If you cannot tell whether the law fully meets the higher level, choose the lower level and explain in the note.
9. **Law not found.** If you cannot find the law that applies, a coder writes `unclear` with a reason. IMR decides after discussion and records the reason in the note.

### 5.4 Worked example

Hong Kong, feature `rest` (weekly rest).

- Code 2 means: at least 24 hours in a row each week, which the employer cannot replace with money.
- The Employment Ordinance (Cap. 57), section 17, on the official e-Legislation website gives every worker one rest day of at least 24 continuous hours in every 7 days. It does not let the employer buy the rest day back.
- Domestic workers are covered by the Ordinance.
- Code = `2`. Source = "Employment Ordinance (Cap. 57) s 17". Evidence = `P`.

## 6. Second coding: how it works

This section is the guide for everyone who does second coding. Each coder's worksheet repeats it.

### 6.1 What second coding is for

- IMR has coded every item once. A second coder codes a sample of the same items again, alone, without seeing IMR's codes.
- IMR then compares the codes and measures agreement (section 2.4).
- Disagreement is useful. It shows where the codebook is unclear or where IMR made a mistake. It never counts against the coder.

### 6.2 The samples

| Sample | What it covers | How it was drawn |
|---|---|---|
| Data papers sample | 44 full court entries, 131 domestic-worker codings, 54 comparison-page codings | Stratified random sample, about 20% of each group; seed 20261120 (comparison pages: 18 November 2026) |
| PLOS sample | 300 candidate court decisions, to check `issues`, `sector` and `branch` | Stratified by region; seed 20261211 |

Some coders also code extra items outside these samples. Those are scored separately.

### 6.3 Rules for coders

1. Work without seeing IMR's answers. Do not open IMR's data pages, downloads or GitHub page while you code. Do not ask anyone at IMR what IMR's answer was.
2. Work alone. Do not discuss any item with other coders until IMR says that all sheets are back.
3. If you have already seen IMR's answer for an item, write `seen` in the notes, still give your own answer, and go on. IMR will leave that item out.
4. Code from the most detailed source you can find (section 3.5). Read the full text, not a summary. Start the notes with the source level and the link, for example "SOURCE 1: <link>". If you can only find a level 3, 4 or 5 source, code only what it says plainly and write `unclear` for the rest.
5. Follow this codebook. You may answer `unclear` in any answer column when the codebook and the sources do not settle the answer. Always say why in the notes. An honest `unclear` is better than a guess. Your `unclear` answers, and any disputed legal point, go to a lawyer on IMR's team, who decides (section 1). You do not need legal training to code.
6. For law questions (2/1/0), code the law as it stood on IMR's coding date. If the worksheet shows IMR's coding date for a row, use it. Otherwise use 20 November 2026.
7. Fill in every answer column of a row before you leave it.
8. Choose answers from the drop-down lists. Do not type your own words in those cells.
9. Write the page or paragraph you relied on, and roughly how many minutes the row took.
10. Allow about 1 hour per court decision and about 20 minutes per law question.
11. Use no AI to read or code. Do not use an AI tool (for example ChatGPT, Claude or Gemini) to read, translate, summarise or explain a decision, a law or any other source, or to choose or check your answers. Why: IMR's first coding was done with the help of an AI system (section 3.3), so second coding is only a real check if your answers come entirely from your own reading. A dictionary or translation website for a single word you do not know is fine. You may also use AI or translation tools for your own writing, for example to translate or polish the English of a note you wrote yourself. If you use any such tool, write in the notes which tool and what for.

### 6.4 Which columns are second-coded

| Database | Columns | Allowed answers on the worksheet |
|---|---|---|
| Court Decisions (data papers sample) | `branch`, `outcome`, `follow_up`, `stages`, `arguments` | As in section 4, plus `unclear`. `unknown` is not offered for `outcome`: use `unclear`. Stages are answered as yes or no for each of the five stages |
| Court Decisions (PLOS sample) | `branch`, `outcome`, `sector`, `issues` (up to 3 labels), `stages` | As in section 4, plus `unclear` |
| Domestic Workers and comparison pages | `value` | `2`, `1`, `0` or `unclear` |

### 6.5 How agreement is reported

1. Raw agreement for every column.
2. Cohen's kappa for each database and for each court column, with a 95% confidence interval.
3. Weighted kappa for the 2/1/0 scale.
4. Agreement between two human coders, reported separately from agreement between a coder and IMR's AI-assisted codes.
5. No kappa for a single domestic-worker feature: each feature has only 2 to 7 items in the sample, which is too few.
6. Items marked `seen` are left out. Items marked `unclear` are counted as disagreements and also reported on their own.
7. Coders who finished before 11 December 2026 used shorter instructions. Their results are reported separately.
8. Each worksheet says which version of this codebook it follows. When the rules for a column change (`stages` in version 1.3; `branch` and `outcome` in version 1.4), agreement on that column is reported separately for each version. Items already coded are not coded again; where an earlier answer would be different under the newer rules, the report says so.
9. Until results are published, every method table says "planned".

## 7. Other IMR databases

The other databases each have a `codebook.csv` in their folder under `data/`: Migration Law Atlas, national laws, Gulf States, East Asia, Southeast Asia, Countries of Origin, Government Hate Speech, International Standards and Ratifications. Their comparison-page codings use the same 2/1/0 rules as section 5. They will be added to this codebook in a later version.

## 8. Version history

| Version | Date | Changes |
|---|---|---|
| 1.5 | 2 January 2027 | Section 6.3: new rule 11. Coders use no AI tool to read, translate, summarise or explain a source, or to choose or check their answers, because IMR's first coding was AI-assisted and second coding must be an independent human check. A dictionary or translation website for a single word is allowed, and so are AI or translation tools for the coder's own writing; any such use is written in the notes. No definition, column or allowed answer changed. |
| 1.4 | 17 December 2026 | Section 4.5 (`branch`): rules 3 to 8 are now questions asked in a fixed order, so that only one answer fits. A case against the State or a public fund about its decision or a person's status is `administrative` in any court, including civil courts and writ petitions about one person's visa or permit; a complaint to a constitutional court (amparo, habeas corpus, tutela, individual application) is `constitutional`; a public-interest petition for a whole group stays `constitutional`. Section 4.6 (`outcome`): rule 1 now agrees with section 3.5 (when only a summary or news report can be found, code what it says the court decided); new rules on who the migrant side is when a migrant is accused of harming migrants, when an agency or employer is the party, and when no migrant is involved ("SCOPE?"); new rules for several kinds of money (main kind decides) and several complaints (a win only on a side complaint is `lost`), both marked "PARTLY:" in the notes; new rules for interim orders, requests sent back to a government body, withdrawals and settlements; the rule on challenges to several provisions now counts only provisions decided on their merits. Rules were renumbered. Section 1 now says the codebook is written so that a careful reader without legal training can apply it, that coders are asked for careful, close reading rather than legal credentials and are chosen for self-motivation and shared values, and that `unclear` answers and disputed legal points go to a lawyer on IMR's team; 6.3 rule 5 says the same. Section 6.5: agreement reported by version. The allowed answers did not change. Branch and outcome codes made under earlier versions can differ in these cases, so agreement figures say which version the coders used. |
| 1.3 | 17 December 2026 | Section 4.8 (`stages`): the rules are now more exact, and seven rules were added (rules 2, 6, 7, 8, 9, 10 and 12) to settle cases where coders, and two AI checks, disagreed: background facts do not count; going home after dismissal counts only if the decision deals with it; an agency being a party is not stage 1 by itself; entry is stage 2, removal and entry bans attached to it are stage 5; nationality cases are stage 5; when stages may be left empty. Three new examples. The allowed answers did not change. Stage codes made under version 1.2 can differ from version 1.3 in these cases, so agreement figures say which version the coders used. |
| 1.2 | 16 December 2026 | New section 3.6 on text features made by machine: kept apart from the codes, labelled as machine, source text recorded, the operative part and IMR's own summaries never read, word lists and instructions fixed in advance, two language models for model-made features, never shown IMR's codes, not a coder, full texts kept private. Three new words in 2.4 (text feature, leakage, out-of-sample test). Section 1 now points to section 6 for second coding (it said section 5). No code, column or allowed answer changed, so coders' work stays valid. |
| 1.1 | 12 December 2026 | New rule: every code must be based on the most detailed source that can be found (section 3.5), with five source levels; the source level is written at the start of the notes. Steps in 4.1, 5.2 and 6.3 changed to match. No code, column or allowed answer changed. |
| 1.0 | 11 December 2026 | First full codebook. Before this version, definitions were only in each database's `codebook.csv`, and the rules were only in coders' worksheets. This version adds: a glossary; an example for every code; written rules for `forum`, `branch`, `outcome`, `follow_up`, `stages`, `sector`, `issues` and `arguments`; rules for hard cases in the 2/1/0 scale; the second-coding guide (section 6); definitions of the 56 issue labels, with the overlapping labels resolved; the `forum` code `national`; the 17 reasoning-tool codes; which columns are set by rule or machine; and the fact that full entries were chosen by hand. The `codebook.csv` files were updated to match. |
