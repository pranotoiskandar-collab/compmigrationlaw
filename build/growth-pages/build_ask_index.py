"""Build the search index behind "Ask IMR" (Tanya IMR) on the Legal Clinic page.

Reads only the published databases in data/ and the legal-help directory, and writes
site/legal-clinic/ask/ask-index.json. Nothing is generated or paraphrased here: every
record keeps the database's own wording, its source and its checking status.

Run from the repository root:  python3 build/growth-pages/build_ask_index.py
Rerun after any change to data/ or site/legal-help/places.js.
"""
import csv
import datetime
import json
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA = ROOT / "data"
OUT = ROOT / "site" / "legal-clinic" / "ask" / "ask-index.json"
# The site's full country table (English and Indonesian names, other spellings), used for
# countries that are not in COUNTRIES below.
WORLD = {c["iso2"]: c for c in json.loads((ROOT / "tools" / "publish" / "countries.json").read_text(encoding="utf-8"))}


def rows(path):
    with open(DATA / path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def optional(path):
    """Rows of a data file that may not exist in every checkout; missing means none."""
    return rows(path) if (DATA / path).exists() else []


def iso2(name):
    """Two-letter code for a country written out in full ("Indonesia", "United Kingdom")."""
    n = (name or "").strip().lower()
    for code, c in WORLD.items():
        if n in (c["en"].lower(), c["id"].lower()) or n in (a.lower() for a in c.get("aliases", [])):
            return code
    return ""


# Short names people use for international rules.
NORM_ALIASES = [("Rights of All Migrant Workers", "icrmw un migrant workers convention konvensi pekerja migran"),
                ("Global Compact for Safe", "gcm global compact migration"), ("Status of Refugees", "refugee convention konvensi pengungsi"),
                ("Trafficking in Persons (Paler", "palermo protocol trafficking"), ("Domestic Workers Convention", "konvensi pekerja rumah tangga"),
                ("Universal Declaration of Human Rights", "udhr duham")]


# Regions, for regional treaties and declarations ("ASEAN Consensus" is shown for ASEAN countries only).
REGIONS = {
    "asean": "BN KH ID LA MY MM PH SG TH VN",
    "europe": "AL AD AM AT AZ BE BA BG HR CY CZ DK EE FI FR GE DE GR HU IS IE IT LV LI LT LU MT MD MC ME NL MK NO PL PT RO SM RS SK SI ES SE CH TR UA GB",
    "africa": "DZ AO BJ BW BF BI CV CM CF TD KM CG CD CI DJ EG GQ ER SZ ET GA GM GH GN GW KE LS LR LY MG MW ML MR MU MA MZ NA NE NG RW ST SN SC SL SO ZA SS SD TZ TG TN UG ZM ZW",
    "americas": "AR BO BR CL CO CR CU DO EC SV GT HT HN JM MX NI PA PY PE TT UY VE US CA BS BB BZ DM GD GY KN LC VC SR AG",
    "eurasia": "RU KZ KG AM BY",
}
REGION_WORDS = [
    ("asean", r"\basean\b|bangkok principles"),
    ("eurasia", r"eurasian"),
    ("europe", r"\beu\b|europe|echr|hirsi|chowdury|european"),
    ("africa", r"africa|\bau\b|\boau\b|ecowas|comesa|eccas|sadc|kampala|abuja|maputo|east african"),
    ("americas", r"americ|mercosur|andean|cartagena|caracas|naalc|caricom|chaguaramas|oc-\d|iachr|resolution \d+/\d+|human mobility|decision \d{3}"),
]


def region_of(text):
    low = (text or "").lower()
    for rg, pat in REGION_WORDS:
        if re.search(pat, low):
            return rg
    return ""


def short(text, n=320):
    text = re.sub(r"\s+", " ", (text or "")).strip()
    return text if len(text) <= n else text[: n - 1].rsplit(" ", 1)[0] + "…"


# Country names in English and Indonesian, and the words people type for them.
# Only countries that appear somewhere in the databases are kept in the output.
COUNTRIES = {
    "MY": ("Malaysia", "Malaysia", "malaysia kuala lumpur sabah sarawak johor penang selangor"),
    "SG": ("Singapore", "Singapura", "singapore singapura"),
    "TH": ("Thailand", "Thailand", "thailand bangkok"),
    "BN": ("Brunei", "Brunei", "brunei"),
    "HK": ("Hong Kong", "Hong Kong", "hong kong hongkong hk"),
    "MO": ("Macao", "Makau", "macao macau makau"),
    "TW": ("Taiwan", "Taiwan", "taiwan taipei"),
    "KR": ("South Korea", "Korea Selatan", "korea korsel korea selatan south korea seoul"),
    "JP": ("Japan", "Jepang", "japan jepang tokyo osaka"),
    "SA": ("Saudi Arabia", "Arab Saudi", "saudi arab saudi saudi arabia riyadh jeddah jeddah mekkah makkah madinah"),
    "AE": ("United Arab Emirates", "Uni Emirat Arab", "uae uea emirat emirates dubai abu dhabi sharjah"),
    "QA": ("Qatar", "Qatar", "qatar doha"),
    "KW": ("Kuwait", "Kuwait", "kuwait"),
    "BH": ("Bahrain", "Bahrain", "bahrain"),
    "OM": ("Oman", "Oman", "oman muscat"),
    "JO": ("Jordan", "Yordania", "jordan yordania amman"),
    "LB": ("Lebanon", "Lebanon", "lebanon libanon beirut"),
    "IL": ("Israel", "Israel", "israel"),
    "ID": ("Indonesia", "Indonesia", "indonesia uu perpres permenaker kemnaker bp2mi kp2mi bnp2tki bpjs disnaker p3mi"),
    "PH": ("Philippines", "Filipina", "philippines filipina dmw poea owwa"),
    "VN": ("Vietnam", "Vietnam", "vietnam viet nam"),
    "NP": ("Nepal", "Nepal", "nepal"),
    "BD": ("Bangladesh", "Bangladesh", "bangladesh"),
    "IN": ("India", "India", "india"),
    "LK": ("Sri Lanka", "Sri Lanka", "sri lanka srilanka"),
    "PK": ("Pakistan", "Pakistan", "pakistan"),
    "AU": ("Australia", "Australia", "australia"),
    "NZ": ("New Zealand", "Selandia Baru", "new zealand selandia baru"),
    "US": ("United States", "Amerika Serikat", "united states amerika usa"),
    "CA": ("Canada", "Kanada", "canada kanada"),
    "GB": ("United Kingdom", "Inggris", "united kingdom uk inggris britain"),
    "ZA": ("South Africa", "Afrika Selatan", "south africa afrika selatan"),
    "KE": ("Kenya", "Kenya", "kenya"),
    "ZW": ("Zimbabwe", "Zimbabwe", "zimbabwe"),
    "GH": ("Ghana", "Ghana", "ghana"),
    "UG": ("Uganda", "Uganda", "uganda"),
    "NG": ("Nigeria", "Nigeria", "nigeria"),
    "CO": ("Colombia", "Kolombia", "colombia kolombia"),
    "CL": ("Chile", "Chili", "chile chili"),
    "AR": ("Argentina", "Argentina", "argentina"),
    "MX": ("Mexico", "Meksiko", "mexico meksiko"),
    "DE": ("Germany", "Jerman", "germany jerman"),
    "FR": ("France", "Prancis", "france prancis perancis"),
    "IT": ("Italy", "Italia", "italy italia"),
    "ES": ("Spain", "Spanyol", "spain spanyol"),
    "NL": ("Netherlands", "Belanda", "netherlands belanda"),
    "CY": ("Cyprus", "Siprus", "cyprus siprus"),
}

DEMONYMS = {
    "ID": "indonesian tki tkw pmi wni", "PH": "filipino filipina filipinos pinoy pinay ofw", "NP": "nepali nepalese",
    "BD": "bangladeshi", "IN": "indian", "LK": "sri lankan lankan", "PK": "pakistani", "VN": "vietnamese",
    "MM": "burmese rohingya", "KH": "cambodian khmer", "LA": "lao laotian", "TH": "thai", "MY": "malaysian",
    "KE": "kenyan", "UG": "ugandan", "GH": "ghanaian", "NG": "nigerian", "ET": "ethiopian", "ZW": "zimbabwean",
    "CN": "chinese", "MX": "mexican", "GT": "guatemalan", "VE": "venezuelan", "TL": "timorese",
}

# Topic tags. Each record gets the tags whose codes or words it matches; the page
# matches the visitor's question to the same tags with its own word lists.
FEATURE_TAGS = {
    "wage": "wage", "pay": "wage", "hours": "hours", "hrs": "hours", "rest": "hours", "leave": "hours",
    "doc": "passport", "mob": "employer", "fees": "fees", "fee": "fees", "ofee": "fees", "rec": "fees",
    "agen": "fees", "contract": "fees", "ocon": "fees", "con": "fees", "predep": "fees",
    "union": "union", "org": "union", "ins": "health", "soc": "health", "death": ["health", "death"],
    "comp": "complain", "disp": "complain", "insp": "complain", "legalaid": "complain", "redress": "complain",
    "hotline": "complain", "res": "status", "fam": "family", "viol": "violence", "gender": "violence",
    "traffic": "trafficking", "live": "housing", "shelter": "violence", "welfare": "return",
    "return": "return", "home": "return", "exit": "status", "attache": "complain", "pdo": "fees",
    "wel": "return", "att": "complain", "bil": "fees", "lab": "coverage", "cov": "coverage",
}
SITUATION_TAGS = {
    "wages": "wage", "fees": "fees", "forced": "trafficking", "arrest": "status", "residence": "status",
    "injury": "health", "health": "health", "discrimination": "equality", "dismissed": "employer",
    "welfare": "return", "housing": "housing", "union": "union", "passport": "passport",
    "coverage": "coverage", "employer": "employer",
    # issues column
    "equality": "equality", "expulsion": "status", "detention": "status", "asylum": ["status", "asylum"],
    "recruitment": "fees", "nationality": ["status", "citizen"], "status": "status", "family": "family",
    "children": "family", "mobility": "employer", "abuse": "violence", "violence": "violence",
    "trafficking": "trafficking", "dismissal": "employer", "contract": "fees", "hours": "hours",
    "exit": "status", "punish": ["status", "criminal"], "criminal": ["status", "criminal"], "nonrefoulement": ["status", "asylum"],
    "work permission": "status", "repatriation": "return", "consular": "complain", "debt": "fees", "retaliation": "complain",
    "study": "status", "pregnancy": "health", "extradition": "criminal", "criminalisation": "criminal", "statusdisc": "asylum",
    "death": "death",
}
WORD_TAGS = [
    ("wage", r"\b(wage|salar|pay|paid|unpaid)"), ("hours", r"\b(hours|rest day|day off|leave)\b"),
    ("passport", r"passport"), ("fees", r"(recruit|agenc|placement fee|debt bondage)"),
    ("violence", r"(violence|abuse|harass|rape|assault)"), ("trafficking", r"(traffick|forced labo)"),
    ("status", r"(deport|detention|detain|visa|overstay|immigration|residence permit)"),
    ("union", r"\bunion"), ("health", r"(injur|accident|insurance|sick|death|died)"),
    ("family", r"(family|child|spouse)"), ("housing", r"(housing|dormitor|accommodation)"),
    ("domestic", r"(domestic work|domestic employee|household|maid)"),
    ("farm", r"(agricultur|plantation|farm|estate worker|palm)"), ("fishing", r"(fish|seafar|crew|vessel|ship)"),
    ("asylum", r"(refugee|asylum|refoulement|unhcr|pengungsi|suaka)"),
    ("citizen", r"(nationality|citizenship|stateless|birth regist|birth certificate|naturali[sz]|kewarganegaraan|akta kelahiran)"),
    ("criminal", r"(criminal|death penalty|capital punishment|death sentence|narcotic|drug traffick|prosecut|accused|pidana|hukuman mati)"),
    ("disability", r"(disab|incapacit|invalidity|cacat|disabilitas)"),
    ("death", r"(death|died|deceased|fatal|funeral|mortal remains|meninggal|kematian|jenazah)"),
    ("health", r"(social security|pension|maternity|pregnan|heat stress)"), ("family", r"(school|education|child labo)"),
    ("trafficking", r"(online scam|scam compound|scam cent)"), ("status", r"(work permit|work pass|amnesty)"),
]


def tags_for(codes=(), text=""):
    tags = set()
    for c in codes:
        t = FEATURE_TAGS.get(c) or SITUATION_TAGS.get(c)
        tags.update(t if isinstance(t, list) else [t])
    low = (text or "").lower()
    for tag, pat in WORD_TAGS:
        if re.search(pat, low):
            tags.add(tag)
    tags.discard(None)
    return sorted(tags)


def codebook(path, key, en, idn, levels):
    """Return {feature: (name_en, name_id, {value: (label_en, label_id)})} for the codebook layouts in data/."""
    out = {}
    for r in rows(path):
        labels = {}
        for v in "210":
            le = r.get(levels[0].format(v), "")
            li = r.get(levels[1].format(v), "")
            labels[v] = (le, li)
        out[r[key]] = (r.get(en, ""), r.get(idn, ""), labels)
    return out


def main():
    rules, laws, decisions, help_places = [], [], [], []

    # 1. Coded rules (what the law says, feature by feature)
    sea = codebook("southeast-asia/codebook.csv", "feature", "name", "name_id", ("value_{}", "value_{}_id"))
    for r in rows("southeast-asia/codings.csv"):
        cb = sea.get(r["feature"], ("", "", {}))
        rules.append(dict(c=r["state"], g=r["group_name"], f=r["feature_name"], fi=cb[1],
                          v=r["value_label"], vi=cb[2].get(r["value"], ("", ""))[1], n=short(r["note"], 420),
                          s=short(r["source"], 220), e=r["evidence"], p="/southeast-asia/",
                          t=tags_for([r["feature"]], r["group_name"])))
    ea = codebook("east-asia/codebook.csv", "k", "en", "id", ("l{}", "l{}_id"))
    for r in rows("east-asia/codings.csv"):
        rules.append(dict(c=r["state"], g=r["group_name"], f=r["feature_name"], fi=sea.get(r["feature"], ("", "", {}))[1],
                          v=r["value_label"], vi=sea.get(r["feature"], ("", "", {}))[2].get(r["value"], ("", ""))[1],
                          n=short(r["note"], 420), s=short(r["source"], 220), e=r["evidence"], p="/east-asia/",
                          t=tags_for([r["feature"]], r["group_name"])))
    for path, cbpath, page in (("countries-of-origin/codings.csv", "countries-of-origin/codebook.csv", "/countries-of-origin/"),
                               ("countries-of-origin/protection.csv", "countries-of-origin/protection-codebook.csv", "/countries-of-origin/")):
        cb = codebook(cbpath, "k", "en", "id", ("l{}", "l{}_id"))
        for r in rows(path):
            f = cb.get(r["feature"], ("", "", {}))
            rules.append(dict(c=r["country"], g=r["country_name"] + " · " + "country of origin", gi=r["country_name"] + " · negara asal",
                              f=r["feature_name"], fi=f[1], v=r["value_label"], vi=f[2].get(r["value"], ("", ""))[1],
                              n=short(r["note"], 420), s=short(r["source"], 220), e=r["evidence"], p=page,
                              t=tags_for([r["feature"]]), o=1))
    dw = {}
    for r in rows("domestic-workers/codebook.csv"):
        dw[(r["role"], r["feature"])] = (r["label_id"], {v: r.get(v + "_id", "") for v in "210"})
    for r in rows("domestic-workers/codings.csv"):
        f = dw.get((r["role"], r["feature"]), ("", {}))
        role = "domestic workers" if r["role"] == "destination" else "domestic workers going abroad"
        role_id = "pekerja rumah tangga" if r["role"] == "destination" else "pekerja rumah tangga yang berangkat"
        rules.append(dict(c=r["country"], g=r["country_name"] + " · " + role, gi=r["country_name"] + " · " + role_id,
                          f=r["feature_name"], fi=f[0], v=r["value_label"], vi=f[1].get(r["value"], ""),
                          n=short(r["note"], 420), s=short(r["source"], 220), e=r["evidence"], p="/domestic-workers/",
                          t=sorted(set(tags_for([r["feature"]])) | {"domestic"}), o=1 if r["role"] != "destination" else 0))

    # 2. Laws and policies, with the official link the database gives
    # International standards each law and decision is tagged to (data/international-standards/).
    def std_codes(r):
        return [x.strip() for col in ("ilo", "icrmw", "gcm", "other_un") for x in r.get(col, "").split(";") if x.strip()]
    law_std = {(r["database"], r["law_id"]): std_codes(r) for r in optional("international-standards/laws.csv")}
    dec_std = {r["id"]: std_codes(r) for r in optional("international-standards/decisions.csv")}
    # Two-line Indonesian summaries of laws (data/plain-summaries/laws-id.csv), shown when the page is in Indonesian.
    plain_id = {r["key"]: (r["line1"] + " " + r["line2"]).strip() for r in optional("plain-summaries/laws-id.csv")}
    for path, page in (("southeast-asia/domestic-laws.csv", "/southeast-asia/"), ("east-asia/domestic-laws.csv", "/east-asia/"),
                       ("gcc/domestic-laws.csv", "/gcc/"), ("countries-of-origin/laws-policies.csv", "/countries-of-origin/"),
                       ("migration-law/national-laws.csv", "/migration-law/national-laws/")):
        db = path.split("/")[0]
        for r in rows(path):
            rec = dict(c=r["s"], ti=r["title"], or_=r.get("orig", ""), y=r.get("year", ""),
                       tp=short(r.get("topic", ""), 240), u=r.get("url", ""), p=page,
                       t=tags_for([], r.get("topic", "") + " " + r["title"] + " " + r.get("groups", "")))
            sd = law_std.get((db, r.get("id", "")))
            if sd:
                rec["sd"] = sd
            pi = plain_id.get(db + "|" + r["s"] + "|" + r["title"])
            if pi:
                rec["pi"] = short(pi, 300)
            laws.append(rec)
    # Gulf treaties, bilateral agreements and memoranda (data/gcc/frameworks.csv)
    for r in optional("gcc/frameworks.csv"):
        kind = {"international": "International treaty", "regional": "Regional instrument",
                "interregional": "Interregional declaration"}.get(r["level"], "Agreement with " + r["partner"])
        laws.append(dict(c=r["s"], ti=r["title"], or_="", y=(r.get("in_force") or r.get("signed") or "")[:4],
                         tp=short(kind + ". " + r.get("scope", ""), 240), u=r.get("url", ""), p="/gcc/",
                         t=tags_for([], r["title"] + " " + r.get("scope", ""))))

    # 3. Court decisions (plain-language summaries in English and Indonesian)
    for r in rows("court-decisions/decisions.csv"):
        codes = [x for x in (r["issues"] + ";" + r["situations"]).split(";") if x]
        decisions.append(dict(id=r["id"], c=r["country"], nm=short(r["name"], 160), ct=r["court"], d=r["date"][:4],
                              oc=r["outcome"], st=r["status"], pe=short(r["plain_en"]), pi=short(r["plain_id"]),
                              t=tags_for(codes, r["name"] + " " + r["sector"] + " " + r["plain_en"])))
        if dec_std.get(r["id"]):
            decisions[-1]["sd"] = dec_std[r["id"]]
    # International and foreign cases on farmworkers (data/atlas/cases.csv), linked to the court's own page
    for r in optional("atlas/cases.csv"):
        code = iso2(r["country"])
        if code:
            decisions.append(dict(id="", c=code, nm=short(r["case"], 160), ct=r["forum"], d=r["year"][:4], oc="",
                                  st="", pe=short(r["decision"]), pi="", u=r.get("link", ""),
                                  t=sorted(set(tags_for([], r["case"] + " " + r["decision"])) | ({"farm"} if r.get("farm_relevant") == "yes" else set()))))

    # 3b. Treaties each country has joined, how they are applied, and recent changes in the law
    treaties, impl, devs = [], [], []
    for r in optional("ratifications/ratifications.csv"):
        treaties.append(dict(c=r["iso2"], k=r["instrument"], st=r["status"], d=(r["date_ratified"] or r["date_signed"])[:4],
                             b=r["binding_now"], u=r.get("source_url", "")))
    seen = {(x["c"], x["k"]) for x in treaties}
    dw_names = {"C97": "C097", "P29": "P029"}
    for r in optional("domestic-workers/treaty-status.csv"):
        k = dw_names.get(r["instrument"], r["instrument"])
        if (r["country"], k) in seen or r["status"] != "yes":
            continue
        seen.add((r["country"], k))
        treaties.append(dict(c=r["country"], k=k, st="ratified", d=r.get("date", "")[:4], b="", u=""))
    for r in optional("atlas/implementation.csv"):
        code = iso2(r["country"])
        if code:
            impl.append(dict(c=code, ins=r["instrument"], st=r["status"], sc=r["status_code"], dm=short(r["domestic_measures"], 200),
                             n=short(r["note"], 320), t=tags_for([], r["instrument"] + " " + r["note"])))
    for path, col, page in (("southeast-asia/developments.csv", "state", "/southeast-asia/"),
                            ("east-asia/developments.csv", "jurisdiction", "/east-asia/"),
                            ("countries-of-origin/developments.csv", "country", "/countries-of-origin/")):
        for r in optional(path):
            devs.append(dict(c=r[col], d=r["date"], x=r["change"], xi=r.get("change_id", ""), p=page,
                             t=tags_for([], r["change"])))

    # 3b2. Statistics, shown only when a question asks for numbers. Every figure keeps its source,
    # year and link; nothing is estimated or combined here.
    stats = []
    iso3 = {c["iso3"]: k for k, c in WORLD.items()}
    WDI = {"SP.POP.TOTL": ("Population", "Jumlah penduduk", "persons"),
           "NY.GDP.PCAP.PP.KD": ("GDP per person (PPP, constant international $)", "PDB per kapita (PPP, dolar internasional konstan)", "usd"),
           "SL.UEM.TOTL.ZS": ("Unemployment (% of labour force, ILO estimate)", "Pengangguran (% angkatan kerja, perkiraan ILO)", "pct"),
           "SL.UEM.1524.ZS": ("Youth unemployment, ages 15-24 (%)", "Pengangguran usia muda, 15-24 tahun (%)", "pct"),
           "BX.TRF.PWKR.DT.GD.ZS": ("Remittances received (% of GDP)", "Remitansi yang diterima (% PDB)", "pct"),
           "SP.POP.1564.TO.ZS": ("Working-age population, 15-64 (% of total)", "Penduduk usia kerja, 15-64 tahun (% total)", "pct")}
    latest = {}
    for r in optional("gcc/economic-indicators.csv"):
        code = iso3.get(r["iso3"])
        if code and r["indicator"] in WDI and r["value"]:
            key = (code, r["indicator"])
            if key not in latest or r["year"] > latest[key]["year"]:
                latest[key] = r
    for (code, ind), r in latest.items():
        en, idn, unit = WDI[ind]
        stats.append(dict(c=code, en=en, id=idn, v=float(r["value"]), u=unit, y=r["year"], src=r["source"],
                          url="https://data.worldbank.org/indicator/" + ind, g="country"))
    paid = {}
    for r in optional("gcc/remittances-paid.csv"):
        code = iso3.get(r["iso3"])
        if code and r["remittances_paid_usd"] and (code not in paid or r["year"] > paid[code]["year"]):
            paid[code] = r
    for code, r in paid.items():
        stats.append(dict(c=code, en="Remittances sent out of the country (US$)", id="Remitansi yang dikirim ke luar negeri (US$)",
                          v=float(r["remittances_paid_usd"]), u="usd", y=r["year"], src=r["source"], url="", g="migration"))
    dsrc = {r["key"]: r for r in optional("gcc/demography-sources.csv")}
    pop = {}
    for r in optional("gcc/demography.csv"):
        code = iso2(r["gcc_state"])
        if code and r["indicator"] == "population_by_nationality" and r["category"] in ("nationals", "non-nationals") and r["value"]:
            key = (code, r["category"])
            if key not in pop or r["year"] > pop[key]["year"]:
                pop[key] = r
    for (code, cat), r in pop.items():
        src = dsrc.get(r["src"], {})
        stats.append(dict(c=code, en="Population: " + cat, id="Penduduk: " + ("warga negara" if cat == "nationals" else "bukan warga negara"),
                          v=float(r["value"]), u="persons", y=r["year"], src=src.get("source", ""), url=src.get("url", ""), g="migration"))
    for path, en, idn in (("countries-of-origin/outflows.csv", "Workers leaving to work abroad", "Pekerja yang berangkat bekerja ke luar negeri"),
                          ("countries-of-origin/deaths-recorded.csv", "Deaths of migrant workers abroad, as recorded", "Kematian pekerja migran di luar negeri yang tercatat")):
        for r in optional(path):
            if r["value"]:
                stats.append(dict(c=r["country"], en=en + " (" + r["counts"] + ")", id=idn, v=float(r["value"]), u="persons", y=r["period"],
                                  src=r["source"], url=r.get("url", ""), n=short(r.get("note", ""), 300), g="migration"))
    # Corridors: how many workers from one country are in another, from the database's own tables.
    for r in optional("countries-of-origin/corridors.csv"):
        if r["workers"]:
            stats.append(dict(c=r["origin"], en="Workers going to " + r["destination"], id="Pekerja yang berangkat ke " + r["destination"],
                              v=float(r["workers"]), u="persons", y=r["period"], src="IMR countries-of-origin database (corridors)", url="/countries-of-origin/", g="corridor",
                              n=(r["share"] + "% of the country's recorded departures" if r.get("share") else "")))
    for r in optional("east-asia/corridors.csv"):
        code = iso2(r["destination"])
        if code and r["workers"]:
            stats.append(dict(c=code, en="Workers from " + r["origin"] + " (" + r["population"] + ")", id="Pekerja dari " + r["origin"],
                              v=float(r["workers"]), u="persons", y=r["year"], src="IMR East Asia database (corridors)", url="/east-asia/", g="corridor"))
    for r in optional("gcc/migrant-stock-2024.csv"):
        if r["v"]:
            stats.append(dict(c=r["s"], en="Migrants born in " + r["o"], id="Migran kelahiran " + r["o"], v=float(r["v"]), u="persons", y="2024",
                              src="UN DESA International Migrant Stock 2024, via IMR Gulf database", url="/gcc/", g="corridor"))

    # 3c. International rules, not tied to one country: migration and farmworker norms, and the
    # ILO / ICRMW / GCM standards the records are tagged to. One shared file, loaded with the first answer.
    norms = []
    for path, page in (("migration-law/migration-norms.csv", "/migration-law/"), ("atlas/farmworker-norms.csv", "")):
        for r in optional(path):
            # National statutes and publications are not international rules; regional ones are shown
            # only for countries of that region.
            if r["tier"] in ("N", "P", "national"):
                continue
            rg = region_of(r["name"] + " " + r["citation"] + " " + r["family"]) if r["tier"] in ("R", "international or regional") else ""
            if r["tier"] == "R" and not rg:
                print("ask index: regional norm with no region, left out:", r["name"])
                continue
            al = " ".join(a for k, a in NORM_ALIASES if k in r["name"])
            norms.append(dict(rg=rg, al=al, nm=r["name"], ci=r["citation"], fa=r["family"], y=r["adopted"][:4], pv=short(r["provisions"], 300),
                              u=r.get("link", ""), p=page, w=int(r.get("relevance_R") or 0) + int(r.get("authority_B") or 0),
                              t=sorted(set(tags_for([], r["name"] + " " + r["provisions"] + " " + r.get("topics", "")))
                                       | ({"farm"} if "atlas" in path else set()))))
    standards = {r["code"]: dict(en=r["short_en"], id=r["short_id"], u=r["url"]) for r in optional("international-standards/standards.csv")}

    # 4. Free legal assistance (verified phone numbers only, as on /legal-help/)
    places_js = str(ROOT / "site" / "legal-help" / "places.js")
    script = ("global.window={};global.document={addEventListener(){},querySelector(){return null}};"
              "try{require(process.argv[1])}catch(e){};process.stdout.write(JSON.stringify(window.LEGAL_HELP))")
    dump = subprocess.run(["node", "-e", script, places_js],
                          capture_output=True, text=True, check=True).stdout
    lh = json.loads(dump)
    for p in lh["places"]:
        help_places.append(dict(c=p["c"], ty=p["t"], nm=p["n"], city=p.get("city_id") or p.get("city", ""),
                                tel=p.get("tel", []), web=p.get("web", ""), de=short(p.get("d", ""), 220),
                                di=short(p.get("d_id", ""), 220)))

    used = {r["c"] for r in rules} | {r["c"] for r in laws} | {r["c"] for r in decisions} | {r["c"] for r in help_places} \
        | {r["c"] for r in impl} | {r["c"] for r in devs}
    countries = {k: dict(en=v[0], id=v[1], a=v[2]) for k, v in COUNTRIES.items() if k in used}
    for k, v in lh["countries"].items():
        if k in used and k not in countries:
            countries[k] = dict(en=v["en"], id=v["id"], a=v["en"].lower() + " " + v["id"].lower())
    # Every other country in the databases gets its names from the site's country table, so a
    # question about Türkiye, Brazil or Nauru finds its records. Before 5 Dec 2026 these were
    # left out, and Ask IMR knew only 49 of the 118 countries with court decisions.
    # Only one-word names go in the alias list (the page splits it on spaces and tries the
    # full English and Indonesian names whole anyway), and never the
    # three-letter codes, which are also English words ("can", "per", "are").
    for k, v in WORLD.items():
        if k in used and k not in countries:
            names = [v["en"], v["id"]] + [a for a in v.get("aliases", []) if a != v.get("iso3")]
            one = list(dict.fromkeys(n.lower() for n in names if " " not in n.strip()))
            countries[k] = dict(en=v["en"], id=v["id"], a=" ".join(one))

    # Words for people of a country. The page counts them less than a place name, so that
    # "Filipino helper in Hong Kong" is about Hong Kong.
    for rg, codes in REGIONS.items():
        for code in codes.split():
            if code in countries:
                countries[code]["rg"] = rg
    for code, dm in DEMONYMS.items():
        if code in countries:
            countries[code]["dm"] = dm

    # One small file per country, loaded only when a visitor asks about that country,
    # so the page stays light on weak phone connections.
    def dumps(obj):
        return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    (OUT.parent / "c").mkdir(exist_ok=True)
    for old in (OUT.parent / "c").glob("*.json"):
        old.unlink()
    for code in countries:
        part = dict(rules=[r for r in rules if r["c"] == code], laws=[r for r in laws if r["c"] == code],
                    decisions=[r for r in decisions if r["c"] == code], help=[r for r in help_places if r["c"] == code],
                    treaties=[r for r in treaties if r["c"] == code], impl=[r for r in impl if r["c"] == code],
                    dev=sorted([r for r in devs if r["c"] == code], key=lambda r: r["d"], reverse=True),
                    stats=sorted([r for r in stats if r["c"] == code], key=lambda r: (r["g"] != "country", r["g"] == "corridor", -r["v"] if r["g"] == "corridor" else 0)))
        countries[code]["n"] = [len(part["rules"]), len(part["laws"]), len(part["decisions"]), len(part["help"])]
        (OUT.parent / "c" / f"{code}.json").write_text(dumps(part), encoding="utf-8")
    # Help that works across borders is shown with every country.
    cross = [r for r in help_places if r["c"] == "XB"]
    # Counts across the whole collection, for questions such as "how often do courts in the Gulf rule
    # for workers?" or "how many countries that ratified C189 cover domestic workers by labour law?".
    # Only counts of what is in data/; the page says what they cover and what they do not.
    agg = dict(dec={}, rat={}, rules=[], names={})
    for r in decisions:
        a = agg["dec"].setdefault(r["c"], dict(n=0, won=0, lost=0, t={}, y={}))
        a["n"] += 1
        if r["oc"] in ("won", "lost"):
            a[r["oc"]] += 1
        for tg in r["t"]:
            x = a["t"].setdefault(tg, [0, 0, 0])
            x[0] += 1
            if r["oc"] == "won":
                x[1] += 1
            elif r["oc"] == "lost":
                x[2] += 1
        if r["d"][:4].isdigit():
            a["y"][r["d"][:4]] = a["y"].get(r["d"][:4], 0) + 1
    for r in optional("ratifications/ratifications.csv"):
        if r["status"] == "ratified":
            agg["rat"].setdefault(r["iso2"], []).append(r["instrument"])
    feats = {}
    def add_rule(db, page, group, feature, fname, fname_id, code, value, label, tags):
        if value not in ("0", "1", "2"):
            return
        key = db + "|" + group + "|" + feature
        f = feats.setdefault(key, dict(k=key, db=page, g=group, f=fname, fi=fname_id, t=tags, lv={}))
        lv = f["lv"].setdefault(value, dict(l=label, c=[]))
        if code not in lv["c"]:
            lv["c"].append(code)
    for r in rows("southeast-asia/codings.csv"):
        add_rule("sea", "/southeast-asia/", r["group_name"].split(" · ")[-1], r["feature"], r["feature_name"], sea.get(r["feature"], ("", "", {}))[1],
                 r["state"], r["value"], r["value_label"], tags_for([r["feature"]], r["group_name"]))
    for r in rows("east-asia/codings.csv"):
        add_rule("ea", "/east-asia/", r["group_name"].split(" · ")[-1], r["feature"], r["feature_name"], sea.get(r["feature"], ("", "", {}))[1],
                 r["state"], r["value"], r["value_label"], tags_for([r["feature"]], r["group_name"]))
    for path in ("countries-of-origin/codings.csv", "countries-of-origin/protection.csv"):
        for r in rows(path):
            add_rule("coo", "/countries-of-origin/", "countries of origin", r["feature"], r["feature_name"], "",
                     r["country"], r["value"], r["value_label"], tags_for([r["feature"]]))
    for r in rows("domestic-workers/codings.csv"):
        g = "domestic workers" if r["role"] == "destination" else "domestic workers going abroad"
        add_rule("dw", "/domestic-workers/", g, r["feature"], r["feature_name"], dw.get((r["role"], r["feature"]), ("",))[0],
                 r["country"], r["value"], r["value_label"], sorted(set(tags_for([r["feature"]])) | {"domestic"}))
    agg["rules"] = list(feats.values())
    # Corridor figures (workers from one country in another), for "how many Bangladeshis work in Saudi Arabia?"
    agg["st"] = [dict(c=r["c"], en=r["en"], id=r["id"], v=r["v"], y=r["y"], src=r["src"], url=r["url"], n=r.get("n", ""))
                 for r in stats if r["g"] == "corridor"]
    for code, c in WORLD.items():
        if code in agg["rat"] or code in agg["dec"] or code in countries:
            agg["names"][code] = [c["en"], c["id"]]
    (OUT.parent / "agg.json").write_text(dumps(agg), encoding="utf-8")

    (OUT.parent / "intl.json").write_text(dumps(dict(norms=norms, standards=standards)), encoding="utf-8")
    # Pages the answer can point to, if this build has them (some arrive in later pull requests).
    pages = [p for p in ("field-guide", "international-standards", "ratifications", "rights-checklist", "search", "legal-clinic/what-works")
             if (ROOT / "site" / p / "index.html").exists()]
    index = dict(built=datetime.date.today().isoformat(), countries=countries, cross=cross, pages=pages,
                 totals=[len(rules), len(laws), len(decisions), len(help_places), len(treaties), len(impl), len(devs), len(norms)])
    OUT.write_text(dumps(index), encoding="utf-8")
    print(f"{OUT.relative_to(ROOT)}: {len(rules)} rules, {len(laws)} laws, {len(decisions)} decisions, "
          f"{len(help_places)} help places, {len(treaties)} treaty records, {len(impl)} implementation notes, "
          f"{len(devs)} changes, {len(norms)} international norms, {len(countries)} countries, index {OUT.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
