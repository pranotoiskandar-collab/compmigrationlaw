"""Shared facts for IMR certificates: where the files are and what a credential says."""
import csv
import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
DATA = ROOT / "records" / "certificates"   # not under data/: these are records, not an open dataset
CSV = DATA / "certificates.csv"
ISSUED = DATA / "issued"
PDF = DATA / "pdf"
PUBLIC_KEY = DATA / "issuer-public-key.jwk.json"
SITE = ROOT / "site"

SITE_URL = "https://theimr.org"
ORG = "Institute for Migrant Rights"
ISSUER_ID = f"{SITE_URL}/certificates/issuer.json"
KEY_ID = f"{ISSUER_ID}#key-1"
BADGE_IMAGE = f"{SITE_URL}/certificates/badge-internship.png"
CONTEXT = ["https://www.w3.org/ns/credentials/v2",
           "https://purl.imsglobal.org/spec/ob/v3p0/context-3.0.3.json"]

SIGNERS = [("Saru Arifin", "Executive Director", "Direktur Eksekutif"),
           ("Beth Lyon", "Chair, Advisory Board", "Ketua Dewan Penasihat")]

# One entry per kind of certificate IMR gives. The key is the CSV's "programme" column.
PROGRAMMES = {
    "internship": {
        "slug": "internship",
        "name": "Institute for Migrant Rights Internship",
        "name_id": "Program Magang Institute for Migrant Rights",
        "title": "Certificate of Internship",
        "title_id": "Sertifikat Magang",
        "description": ("A supervised, unpaid research internship of about twelve weeks on IMR's open databases "
                        "Migration Jurisprudence from the South. Interns find court decisions and laws about "
                        "migrant workers, check them against official sources, and write plain summaries."),
        "description_id": ("Program magang riset tanpa bayaran selama sekitar dua belas minggu, dengan pendampingan, "
                           "pada basis data terbuka IMR Pandangan Hukum Migrasi dari Dunia Berkembang. Peserta mencari "
                           "putusan pengadilan dan peraturan tentang pekerja migran, memeriksanya terhadap sumber resmi, "
                           "dan menulis ringkasan dengan bahasa sederhana."),
        "criteria": ("Chosen through a written selection task. Works 8 to 10 hours a week for the whole cohort, "
                     "completes the assigned track, and has the work reviewed by IMR staff."),
    },
}

FIELDS = ["id", "status", "name", "study", "programme", "cohort", "start", "end", "track", "track_id",
          "work", "work_id", "hours", "skills", "skills_id", "number", "issued", "place", "withdrawn_on", "note",
          "grade", "supervisor", "work_links", "cosigner", "honour"]

GRADES = {"satisfactory": ("Satisfactory", "Cukup"), "good": ("Good", "Baik"), "very good": ("Very good", "Sangat baik"),
          "excellent": ("Excellent", "Istimewa")}

# Special recognition (oto 30 Dec 2026). "distinction" needs the grade "excellent";
# "outstanding" is chosen by the supervisors, at most two interns per cohort. Full criteria: /internship/.
HONOURS = {"distinction": ("With Distinction", "Dengan Pujian"),
           "outstanding": ("Outstanding Contributor", "Kontributor Terbaik")}

MONTHS_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
             "October", "November", "December"]
MONTHS_ID = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September",
             "Oktober", "November", "Desember"]


def rows():
    with CSV.open(encoding="utf-8", newline="") as f:
        out = [r for r in csv.DictReader(f) if (r.get("id") or "").strip()]
    for r in out:
        for k in FIELDS:
            r[k] = (r.get(k) or "").strip()
        if r["honour"] and r["honour"] not in HONOURS:
            raise SystemExit(f"{r['id']}: honour must be empty, 'distinction' or 'outstanding', not {r['honour']!r}")
        if r["honour"] == "distinction" and r["grade"] != "excellent":
            raise SystemExit(f"{r['id']}: 'distinction' needs the grade 'excellent'")
    return out


def date(s):
    return datetime.date.fromisoformat(s)


def unix(s):
    return int(datetime.datetime.combine(date(s), datetime.time(0, 0), datetime.timezone.utc).timestamp())


def nice(s, lang="en"):
    d = date(s)
    return f"{d.day} {(MONTHS_EN if lang == 'en' else MONTHS_ID)[d.month - 1]} {d.year}"


def span(row, lang="en"):
    a, b = date(row["start"]), date(row["end"])
    months = MONTHS_EN if lang == "en" else MONTHS_ID
    joiner = " to " if lang == "en" else " sampai "
    left = f"{a.day} {months[a.month - 1]}" + ("" if a.year == b.year else f" {a.year}")
    return left + joiner + nice(row["end"], lang)


def links(row):
    return [u.strip() for u in row["work_links"].split(";") if u.strip().startswith("https://")]


def cosigner(row):
    parts = [x.strip() for x in row["cosigner"].split(";")]
    return parts if len(parts) == 3 and all(parts) else None


def check_url(cid):
    return f"{SITE_URL}/v/{cid}/"


def subject_id(row):
    return check_url(row["id"]) + "#holder"


def achievement(row):
    p = PROGRAMMES[row["programme"]]
    return {
        "id": f"{SITE_URL}/certificates/achievements/{p['slug']}.json",
        "type": ["Achievement"],
        "achievementType": "Certificate",
        "name": p["name"],
        "description": p["description"],
        "criteria": {"narrative": p["criteria"]},
        "image": {"id": BADGE_IMAGE, "type": "Image", "caption": "IMR seal"},
        "creator": issuer_ref(),
        "inLanguage": "en",
        "resultDescription": [{"id": f"{SITE_URL}/certificates/achievements/{p['slug']}.json#assessment",
                               "type": ["ResultDescription"], "name": "Supervisor's overall assessment",
                               "resultType": "PerformanceLevel",
                               "allowedValue": [v[0] for v in GRADES.values()]},
                              {"id": f"{SITE_URL}/certificates/achievements/{p['slug']}.json#honour",
                               "type": ["ResultDescription"], "name": "Special recognition (only some interns receive one)",
                               "resultType": "PerformanceLevel",
                               "allowedValue": [v[0] for v in HONOURS.values()]}],
    }


def issuer_ref():
    return {"id": ISSUER_ID, "type": ["Profile"], "name": ORG, "url": SITE_URL + "/",
            "email": "secretariat@theimr.org"}


def issuer_profile():
    return {"@context": CONTEXT, **issuer_ref(),
            "description": ("The Institute for Migrant Rights (IMR), established in Cianjur, Indonesia, in 2007, "
                            "builds open databases of court decisions and laws on migrant workers."),
            "image": {"id": f"{SITE_URL}/favicon-512.png", "type": "Image"},
            "address": {"type": ["Address"], "addressLocality": "Cianjur", "addressRegion": "Jawa Barat",
                        "addressCountry": "Indonesia"}}


def credential(row):
    p = PROGRAMMES[row["programme"]]
    cid = row["id"]
    skills = [s.strip() for s in row["skills"].split(";") if s.strip()]
    narrative = (f"{p['name']}, Cohort {row['cohort']}, {span(row)}. Track: {row['track']}. "
                 f"Work done: {row['work']}. About {row['hours']} hours of work.")
    return {
        "@context": CONTEXT,
        "id": f"{check_url(cid)}credential.json",
        "type": ["VerifiableCredential", "OpenBadgeCredential"],
        "issuer": issuer_ref(),
        "validFrom": f"{row['issued']}T00:00:00Z",
        "name": f"{p['title']}: {row['name']}",
        "description": narrative,
        "credentialSubject": {
            "id": subject_id(row),
            "type": ["AchievementSubject"],
            "identifier": [{"type": "IdentityObject", "identityType": "name", "hashed": False,
                            "identityHash": row["name"]}],
            "achievement": {**achievement(row),
                            "tag": skills,
                            "humanCode": f"IMR-{p['slug'].upper()}-C{row['cohort']}"},
            "activityStartDate": f"{row['start']}T00:00:00Z",
            "activityEndDate": f"{row['end']}T00:00:00Z",
            "narrative": narrative,
            **({"result": ([{"type": ["Result"], "resultDescription": f"{SITE_URL}/certificates/achievements/{p['slug']}.json#assessment",
                             "value": GRADES[row["grade"]][0]}] if row["grade"] in GRADES else [])
                          + ([{"type": ["Result"], "resultDescription": f"{SITE_URL}/certificates/achievements/{p['slug']}.json#honour",
                               "value": HONOURS[row["honour"]][0]}] if row.get("honour") in HONOURS else [])}
               if row["grade"] in GRADES or row.get("honour") in HONOURS else {}),
        },
        "evidence": [{"id": check_url(cid), "type": ["Evidence"], "name": "IMR check page",
                      "description": f"Certificate number {row['number']}, issued {nice(row['issued'])} in {row['place']}."}]
                    + [{"id": u, "type": ["Evidence"], "name": "Work gathered or checked by the holder"} for u in links(row)],
    }
