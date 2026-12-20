"""Country pages for /legal-clinic/problems/<cc>/ (oto, 20 December 2026: "1001 common problems").

Each country page repeats the common problems that IMR's databases code a rule for in that country, and shows
the rule as coded (site/legal-clinic/ask/c/<CC>.json, field 'rules'), with its source. A problem appears on a
country page only when at least one rule matches it, so every country entry adds something the general page
does not. Local help comes from site/legal-help/places.js and emergency numbers from site/legal-help/emergency.js,
both checked on the sources they name. Nothing here is written by hand except the mapping and the embassy names.
"""
import json
import os
import subprocess

# Destination countries where most Indonesian migrant workers go: (code, EN, ID, embassy step EN, embassy step ID)
COUNTRIES = [
    ('MY', 'Malaysia', 'Malaysia', 'the Indonesian embassy in Kuala Lumpur (KBRI Kuala Lumpur) or an Indonesian consulate (KJRI) in Malaysia', 'KBRI Kuala Lumpur atau KJRI di Malaysia'),
    ('SG', 'Singapore', 'Singapura', 'the Indonesian embassy in Singapore (KBRI Singapura)', 'KBRI Singapura'),
    ('HK', 'Hong Kong', 'Hong Kong', 'the Indonesian consulate in Hong Kong (KJRI Hong Kong)', 'KJRI Hong Kong'),
    ('TW', 'Taiwan', 'Taiwan', 'the Indonesian Economic and Trade Office in Taipei (KDEI Taipei), which does the work of an embassy in Taiwan', 'Kantor Dagang dan Ekonomi Indonesia (KDEI) di Taipei, yang menjalankan tugas perwakilan Indonesia di Taiwan'),
    ('JP', 'Japan', 'Jepang', 'the Indonesian embassy in Tokyo (KBRI Tokyo) or the consulate in Osaka (KJRI Osaka)', 'KBRI Tokyo atau KJRI Osaka'),
    ('KR', 'South Korea', 'Korea Selatan', 'the Indonesian embassy in Seoul (KBRI Seoul)', 'KBRI Seoul'),
    ('SA', 'Saudi Arabia', 'Arab Saudi', 'the Indonesian embassy in Riyadh (KBRI Riyadh) or the consulate in Jeddah (KJRI Jeddah)', 'KBRI Riyadh atau KJRI Jeddah'),
    ('AE', 'United Arab Emirates', 'Uni Emirat Arab', 'the Indonesian embassy in Abu Dhabi (KBRI Abu Dhabi) or the consulate in Dubai (KJRI Dubai)', 'KBRI Abu Dhabi atau KJRI Dubai'),
    ('QA', 'Qatar', 'Qatar', 'the Indonesian embassy in Doha (KBRI Doha)', 'KBRI Doha'),
    ('KW', 'Kuwait', 'Kuwait', 'the Indonesian embassy in Kuwait City (KBRI Kuwait City)', 'KBRI Kuwait City'),
    ('BH', 'Bahrain', 'Bahrain', 'the Indonesian embassy in Manama (KBRI Manama)', 'KBRI Manama'),
    ('OM', 'Oman', 'Oman', 'the Indonesian embassy in Muscat (KBRI Muscat)', 'KBRI Muscat'),
    ('BN', 'Brunei', 'Brunei Darussalam', 'the Indonesian embassy in Bandar Seri Begawan (KBRI Bandar Seri Begawan)', 'KBRI Bandar Seri Begawan'),
    ('JO', 'Jordan', 'Yordania', 'the Indonesian embassy in Amman (KBRI Amman)', 'KBRI Amman'),
]

# General problem id -> rule fields ('f' in the country files) that speak to it.
WAGE = ['Wage payment protection', 'Minimum wage']
HOURS = ['Hours of work', 'Working time and rest']
CONTRACT = ['Written contract in a language understood']
ABUSE = ['Protection from abuse, harassment and violence']
LIVING = ['Living arrangements and privacy']
DOCS = ['Keeping own identity and travel documents']
CHANGE = ['Changing employer']
FEES = ['Recruitment fees']
AGENCY = ['Agency licensing and liability']
COMPLAIN = ['Complaint channel', 'Dispute resolution', 'Labor inspection']
COVER = ['Coverage by labor law', 'Coverage by labor statute']
SOCIAL = ['Social insurance', 'Social security and maternity']
MAP = {
    'passport': DOCS, 'residence-card': DOCS, 'passport-lost': DOCS,
    'wages': WAGE + COMPLAIN, 'less-pay': WAGE + CONTRACT, 'minimum-wage': ['Minimum wage'],
    'savings-kept': WAGE, 'pay-held-end': WAGE, 'pay-agency-hands': WAGE + AGENCY,
    'bank-card': WAGE + DOCS, 'charged-food': WAGE + LIVING,
    'loan-deductions': FEES + WAGE, 'fees': FEES + AGENCY, 'pay-broker-monthly': FEES, 'pay-levy': FEES,
    'overtime': HOURS + WAGE, 'long-hours': HOURS,
    'no-day-off': ['Weekly rest', 'Working time and rest'], 'pay-holiday': ['Paid annual leave', 'Weekly rest'],
    'no-phone': LIVING, 'locked-in': LIVING + ABUSE, 'no-food': LIVING, 'bad-housing': LIVING,
    'harassment': ABUSE, 'abuse': ABUSE + COMPLAIN, 'insults': ABUSE, 'rape': ABUSE,
    'job': CONTRACT + AGENCY, 'new-contract': CONTRACT, 'no-contract': CONTRACT,
    'union': ['Freedom of association'], 'change-employer': CHANGE, 'no-release': CHANGE, 'status': CHANGE,
    'absconding': CHANGE + COMPLAIN, 'fired': COMPLAIN + COVER, 'fired-complaint': COMPLAIN,
    'sick': SOCIAL, 'no-doctor': SOCIAL, 'pregnant': ['Social security and maternity', 'Social insurance'],
    'work-disease': SOCIAL, 'unsafe-work': ['Labor inspection'] + COVER,
    'labour-court-how': COMPLAIN, 'police-no-action': COMPLAIN, 'no-job-on-arrival': AGENCY,
    'farm-excluded': COVER, 'birth-abroad': ['Family may accompany'], 'dual-status': ['Route to long-term residence'],
}

# Group labels the country files give only in English: Indonesian added here.
GI = {
    'Japan · technical intern trainees': 'Jepang · peserta pemagangan teknis',
    'Japan · specified skilled workers': 'Jepang · pekerja berketerampilan spesifik',
    'South Korea · crew of vessels of 20 tons and over (E-10)': 'Korea Selatan · awak kapal 20 ton ke atas (E-10)',
    'South Korea · coastal fishers and aquaculture (E-9)': 'Korea Selatan · nelayan pesisir dan budi daya perikanan (E-9)',
    'Brunei · construction and farm workers': 'Brunei · pekerja konstruksi dan pertanian',
    'Hong Kong · foreign domestic helpers': 'Hong Kong · pekerja rumah tangga asing',
    'Malaysia · migrant domestic workers': 'Malaysia · pekerja rumah tangga migran',
    'Malaysia · plantation and farm workers': 'Malaysia · pekerja perkebunan dan pertanian',
    'Singapore · Work Permit holders': 'Singapura · pemegang Work Permit (izin kerja)',
    'Singapore · migrant domestic workers': 'Singapura · pekerja rumah tangga migran',
    'Taiwan · coastal and offshore fishers': 'Taiwan · nelayan pesisir dan lepas pantai',
    'Taiwan · distant-water fishing crew': 'Taiwan · awak kapal perikanan laut jauh',
}


def load(site):
    """Rules per country, help places and emergency numbers, read from the site's own data files."""
    rules = {}
    for cc, *_ in COUNTRIES:
        rules[cc] = json.load(open(os.path.join(site, 'legal-clinic', 'ask', 'c', cc + '.json'), encoding='utf-8'))['rules']
    js = ("global.window={};require(%s);require(%s);"
          "process.stdout.write(JSON.stringify({p:window.LEGAL_HELP.places,e:window.IMR_EMERGENCY}))") % (
        json.dumps(os.path.join(site, 'legal-help', 'places.js')), json.dumps(os.path.join(site, 'legal-help', 'emergency.js')))
    d = json.loads(subprocess.check_output(['node', '-e', js]))
    places = {}
    for p in d['p']:
        # Standing rule: never show Taiwan's 1955 line.
        p['tel'] = [x for x in p.get('tel', []) if '1955' not in x]
        places.setdefault(p['c'], []).append(p)
    return rules, places, d['e']


# Sources corrected after a check on the official text. The Domestic Workers database cites Taiwan's
# Employment Service Act "art. 54" for passports; the article that bars keeping a worker's passport is 57(8),
# fined under art. 67 (law.moj.gov.tw, checked 18 December 2026). Fix the database too, then remove this.
SRC_FIX = {('TW', 'Keeping own identity and travel documents'): 'Employment Service Act arts. 57(8) and 67 (law.moj.gov.tw, checked 18 Dec 2026)'}


def matches(rules, pid):
    fields = MAP.get(pid, [])
    return [r for r in rules if r['f'] in fields]
