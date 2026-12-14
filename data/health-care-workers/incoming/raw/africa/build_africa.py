"""Build data/health-care-workers/incoming/africa.csv (Africa crawl, 2026-12-06/07).

Run from the repository root:  python3 -I data/health-care-workers/incoming/raw/africa/build_africa.py

Method (see README.md in this folder):
- National and subnational laws/rules: Laws.Africa search API on africanlii.org (cross-LII search) and
  kenyalaw.org (county legislation), run same-origin in oto's Chrome. Terms in README.md.
- Court decisions: same API, nature=Judgment, screened on result snippets (foreign/Cuban/expatriate
  doctors, foreign-trained registration, endorsement, internship of non-citizens).
- Regional, bilateral and policy documents: official sites checked in oto's Chrome where they loaded
  (gov.uk, gov.za, who.int); others marked in notes.
Links use the work URI (no @expression date), which resolves to the latest consolidated text.
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, '..', '..', 'africa.csv'))

LII = {
    'ke': ('https://new.kenyalaw.org', 'official (Kenya Law, National Council for Law Reporting)'),
    'za': ('https://lawlibrary.org.za', 'secondary (LII: South African LawLibrary)'),
    'ug': ('https://ulii.org', 'secondary (LII: ULII)'),
    'tz': ('https://tanzlii.org', 'secondary (LII: TanzLII)'),
    'zm': ('https://zambialii.org', 'secondary (LII: ZambiaLII)'),
    'zw': ('https://zimlii.org', 'secondary (LII: ZimLII)'),
    'na': ('https://namiblii.org', 'secondary (LII: NamibLII)'),
    'mw': ('https://malawilii.org', 'secondary (LII: MalawiLII)'),
    'sz': ('https://eswatinilii.org', 'secondary (LII: EswatiniLII)'),
    'gh': ('https://ghalii.org', 'secondary (LII: GhaLII, judiciary partnership)'),
    'sl': ('https://sierralii.gov.sl', 'secondary (LII: SierraLII, judiciary partnership)'),
    'sc': ('https://seylii.org', 'secondary (LII: SeyLII)'),
    'mu': ('https://africanlii.org', 'secondary (LII: AfricanLII)'),
    'rw': ('https://rwandalii.org', 'secondary (LII: RwandaLII)'),
}

rows = []


def add(**kw):
    rows.append(kw)


def lii(akn, cc=None, **kw):
    """akn like 'ke/act/1983/3' or 'ke-016/act/2021/7'."""
    juris = akn.split('/')[0]
    country = juris.split('-')[0]
    base, tier = LII[country]
    if juris.startswith('ke-') or juris.startswith('za-'):
        base, tier = LII[country]
    kw.setdefault('source_tier', tier)
    add(country_iso2=country.upper(), url_official=f'{base}/akn/{akn}', **kw)


L, R, G, A, D, P = 'law', 'regulation', 'guidance', 'agreement', 'decision', 'report'
REG = 'registration and licensing'
FOR = 'foreign-trained registration'
REC = 'recognition of qualifications'

# ---------------------------------------------------------------- national laws and rules (LII)
lii('ke/act/1983/3', type=L, title_en='Nurses and Midwives Act (Cap. 257)', issuer_or_court='Parliament of Kenya', date='1983', status='in force',
    topics=f'{REG};{REC}', occupation='nurses;midwives',
    summary_en='Sets up the Nursing Council of Kenya and governs registration, enrolment and licensing of nurses and midwives, including persons trained outside Kenya.',
    notes='Consolidated to 2022 on Kenya Law. Foreign-trained nurses need Council assessment; check sections for exact wording.')
lii('ke/act/1977/20', type=L, title_en='Medical Practitioners and Dentists Act (Cap. 253)', issuer_or_court='Parliament of Kenya', date='1977', status='in force',
    topics=f'{REG};{FOR};temporary registration', occupation='doctors;dentists',
    summary_en='Governs registration and licensing of doctors and dentists by the Kenya Medical Practitioners and Dentists Council, including licences for foreign practitioners.',
    notes='Council issues a "temporary licence for foreign doctors" (seen in Rutaganda v KMPDC [2021] KEHC 13153 and Mtambwa [2022] KEELRC 395).')
lii('ke/act/ln/2022/172', type=R, title_en='Medical Practitioners and Dentists (Training, Assessment and Registration) Rules, 2022 (LN 172/2022)', issuer_or_court='Kenya Medical Practitioners and Dentists Council', date='2022', status='in force',
    topics=f'{FOR};{REC};internship', occupation='doctors;dentists',
    summary_en='Sets the pre-registration assessment, internship and registration route, including for graduates of foreign medical and dental schools.',
    notes='Appears to replace LN 97/2014 (row below); check revocation clause.')
lii('ke/act/ln/2014/97', type=R, title_en='Medical Practitioners and Dentists (Training, Assessment and Registration) Rules, 2014 (LN 97/2014)', issuer_or_court='Kenya Medical Practitioners and Dentists Board', date='2014', status='unknown',
    topics=f'{FOR};{REC}', occupation='doctors;dentists', summary_en='Earlier rules on assessment and registration of locally and foreign-trained doctors and dentists.',
    notes='Probably revoked by LN 172/2022.')
lii('ke/act/2017/20', type=L, title_en='Clinical Officers (Training, Registration and Licensing) Act, 2017', issuer_or_court='Parliament of Kenya', date='2017', status='in force',
    topics=f'{REG};{REC}', occupation='clinical officers', summary_en='Regulates training, registration and licensing of clinical officers through the Clinical Officers Council.', notes='')
lii('ke/act/1999/10', type=L, title_en='Medical Laboratory Technicians and Technologists Act, 1999', issuer_or_court='Parliament of Kenya', date='1999', status='in force',
    topics=REG, occupation='medical laboratory staff', summary_en='Regulates registration and licensing of medical laboratory technicians and technologists.', notes='')
lii('ke/act/2014/20', type=L, title_en='Physiotherapists Act, 2014', issuer_or_court='Parliament of Kenya', date='2014', status='in force',
    topics=REG, occupation='physiotherapists', summary_en='Sets up the Physiotherapy Council of Kenya and governs registration and licensing of physiotherapists.', notes='')
lii('ke/act/ln/2017/239', type=R, title_en='Physiotherapists (Registration and Licensing) Rules, 2017', issuer_or_court='Physiotherapy Council of Kenya', date='2017', status='in force',
    topics=f'{REG};{REC};{FOR}', occupation='physiotherapists', summary_en='Registration and licensing procedure for physiotherapists; rule 30 covers recognition and approval of foreign qualifications.', notes='Section hit "30. Recognition and approval of foreign qualifications".')
lii('ke/act/2022/28', type=L, title_en='Radiographers Act, 2022', issuer_or_court='Parliament of Kenya', date='2022', status='in force',
    topics=REG, occupation='radiographers', summary_en='Regulates training, registration and licensing of radiographers.', notes='')
lii('ke/act/2014/14', type=L, title_en='Counsellors and Psychologists Act, 2014', issuer_or_court='Parliament of Kenya', date='2014', status='in force',
    topics=REG, occupation='psychologists;counsellors', summary_en='Regulates registration and licensing of counsellors and psychologists.', notes='')
lii('ke/act/2017/21', type=L, title_en='Health Act, 2017', issuer_or_court='Parliament of Kenya', date='2017', status='in force',
    topics='public health workforce;health workforce planning', occupation='health workers (all)', summary_en='Framework health law: national and county health functions, health workforce planning and the rights and duties of health care workers.', notes='Consolidated to 2026 on Kenya Law.')
lii('ke/act/2023/13', type=L, title_en='Primary Health Care Act, 2023', issuer_or_court='Parliament of Kenya', date='2023', status='in force',
    topics='community health workers;public health workforce', occupation='community health promoters', summary_en='Organises primary health care networks and recognises community health promoters as part of the health workforce.', notes='')
lii('ke/act/2019/5', type=L, title_en='Health Laws (Amendment) Act, 2019', issuer_or_court='Parliament of Kenya', date='2019', status='in force',
    topics=REG, occupation='health workers (all)', summary_en='Amends several health profession statutes, including the regulators\' registration provisions.', notes='Which provisions touch foreign practitioners not yet checked.')

lii('ug/act/1996/2', type=L, title_en='Nurses and Midwives Act (Cap. 274)', issuer_or_court='Parliament of Uganda', date='1996', status='in force',
    topics=f'{REG};{REC};{FOR}', occupation='nurses;midwives', summary_en='Governs registration and enrolment of nurses and midwives; s.20 recognises other (including foreign) qualifications and s.21 sets eligibility where qualifications are not recognised.', notes='Section hits s.20-21.')
lii('ug/act/statute/1996/11', type=L, title_en='Medical and Dental Practitioners Act (Cap. 272)', issuer_or_court='Parliament of Uganda', date='1996', status='in force',
    topics=f'{REG};{FOR}', occupation='doctors;dentists', summary_en='Governs registration and licensing of doctors and dentists by the Uganda Medical and Dental Practitioners Council, including foreign-qualified practitioners.', notes='')
lii('ug/act/2001/15', type=L, title_en='Health Service Commission Act, 2001', issuer_or_court='Parliament of Uganda', date='2001', status='in force',
    topics='public health workforce;recruitment', occupation='health workers (all)', summary_en='Sets up the Health Service Commission, which recruits and manages health workers in the public service.', notes='')
lii('ug/act/si/2013/21', type=R, title_en='Health Service Commission Regulations, 2013 (SI 21/2013)', issuer_or_court='Minister of Health, Uganda', date='2013', status='in force',
    topics='public health workforce;recruitment', occupation='health workers (all)', summary_en='Procedures of the Health Service Commission for appointment, confirmation and discipline of public health workers.', notes='')

lii('tz/act/2017/11', type=L, title_en='Medical, Dental and Allied Health Professionals Act, 2017', issuer_or_court='Parliament of Tanzania', date='2017', status='in force',
    topics=f'{REG};{FOR};temporary registration', occupation='doctors;dentists;allied health professionals', summary_en='Sets up the Medical Council of Tanganyika regime for doctors, dentists and allied health professionals; s.27 provides for registration of foreigners and s.40 for enrolment or enlistment of foreigners.', notes='Section hits s.27, s.40. Repealed the Medical Practitioners and Dentists Act (Cap. 152).')
lii('tz/act/gn/2018/703', type=R, title_en='Medical, Dental and Allied Health Professionals (Internship) Regulations, 2018 (GN 703/2018)', issuer_or_court='Minister of Health, Tanzania', date='2018', status='in force',
    topics='internship;registration and licensing', occupation='doctors;dentists;allied health professionals', summary_en='Rules on compulsory internship before full registration.', notes='Whether foreign graduates are covered not checked.')
lii('tz/act/ord/1959/11', type=L, title_en='Medical Practitioners and Dentists Act (Cap. 152)', issuer_or_court='Legislative Council of Tanganyika', date='1959', status='repealed',
    topics=f'{FOR};temporary registration', occupation='doctors;dentists', summary_en='Former registration law; s.39 allowed permits for visiting medical practitioners and dentists.', notes='Repealed by Act 11 of 2017; kept for history.')
lii('tz/act/2010/1', type=L, title_en='Nursing and Midwifery Act, 2010', issuer_or_court='Parliament of Tanzania', date='2010', status='in force',
    topics=f'{REG};{REC}', occupation='nurses;midwives', summary_en='Sets up the Tanzania Nursing and Midwifery Council and governs registration, enrolment and licensing of nurses and midwives.', notes='Replaced the Nurses and Midwives Registration Act, 1997.')
lii('tz/act/2011/1', type=L, title_en='Pharmacy Act, 2011', issuer_or_court='Parliament of Tanzania', date='2011', status='in force',
    topics=REG, occupation='pharmacists', summary_en='Governs registration of pharmacists and pharmaceutical personnel by the Pharmacy Council.', notes='')
lii('tz/act/gn/2009/43', type=R, title_en='Pharmacy (Registration of Foreign Pharmacists) Regulations, 2009 (GN 43/2009)', issuer_or_court='Minister of Health, Tanzania', date='2009', status='unknown',
    topics=f'{FOR};temporary registration', occupation='pharmacists', summary_en='Conditions and procedure for registering foreign pharmacists to practise in Tanzania.', notes='Made under the Pharmacy Act 2002, which the 2011 Act replaced; check whether saved.')
lii('tz/act/2007/22', type=L, title_en='Health Laboratory Practitioners Act, 2007', issuer_or_court='Parliament of Tanzania', date='2007', status='in force',
    topics=REG, occupation='medical laboratory staff', summary_en='Governs registration of health laboratory practitioners.', notes='')
lii('tz/act/2007/21', type=L, title_en='Medical Radiology and Imaging Professionals Act, 2007', issuer_or_court='Parliament of Tanzania', date='2007', status='in force',
    topics=f'{REG};{FOR};temporary registration', occupation='radiographers', summary_en='Governs registration of radiology and imaging professionals; s.18 temporary registration and s.19 registration of persons qualified outside mainland Tanzania.', notes='Section hits s.18-19.')
lii('tz/act/2007/12', type=L, title_en='Optometry Act, 2007', issuer_or_court='Parliament of Tanzania', date='2007', status='in force',
    topics=f'{REG};{FOR}', occupation='optometrists', summary_en='Governs registration of optometrists; s.15 covers persons qualified outside Tanzania.', notes='Section hit s.15.')
lii('tz/act/2007/20', type=L, title_en='Environmental Health Practitioners (Registration) Act, 2007', issuer_or_court='Parliament of Tanzania', date='2007', status='in force',
    topics=f'{REG};{REC};temporary registration', occupation='environmental health practitioners', summary_en='Registration of environmental health practitioners; s.15 recognition of other qualifications and s.18 temporary registration.', notes='Section hits s.15, s.18.')
lii('tz/act/gn/2009/126', type=R, title_en='Health Service Scheme, 2009 (GN 126/2009)', issuer_or_court='Government of Tanzania', date='2009', status='unknown',
    topics='public health workforce;employment conditions', occupation='health workers (all)', summary_en='Scheme of service for public health workers.', notes='Check whether superseded.')

lii('zm/act/2024/17', type=L, title_en='Health Professions Act, 2024', issuer_or_court='Parliament of Zambia', date='2024', status='in force',
    topics=f'{REG};{FOR}', occupation='doctors;dentists;allied health professionals', summary_en='Governs registration and licensing of health practitioners by the Health Professions Council of Zambia, including disqualification grounds (s.15).', notes='Replaces the Health Professions Act 2009 (check repeal clause). Amended 2026 (Act 33 of 2026).')
lii('zm/act/2026/33', type=L, title_en='Health Professions (Amendment) Act, 2026', issuer_or_court='Parliament of Zambia', date='2026', status='in force',
    topics=REG, occupation='doctors;dentists;allied health professionals', summary_en='Amends the Health Professions Act.', notes='Content not checked; which principal Act (2009 or 2024) it amends to be confirmed.')
lii('zm/act/2009/24', type=L, title_en='Health Professions Act, 2009', issuer_or_court='Parliament of Zambia', date='2009', status='unknown',
    topics=REG, occupation='doctors;dentists;allied health professionals', summary_en='Earlier Health Professions Council of Zambia law (amended 2021).', notes='Likely repealed by Act 17 of 2024.')
lii('zm/act/2019/10', type=L, title_en='Nurses and Midwives Act, 2019', issuer_or_court='Parliament of Zambia', date='2019', status='in force',
    topics=f'{REG};{REC}', occupation='nurses;midwives', summary_en='Sets up the Nursing and Midwifery Council of Zambia and governs registration and licensing of nurses and midwives.', notes='Repealed the 1970 Act.')
lii('zm/act/2026/35', type=L, title_en='Nurses and Midwives (Amendment) Act, 2026', issuer_or_court='Parliament of Zambia', date='2026', status='in force',
    topics=REG, occupation='nurses;midwives', summary_en='Amends the Nurses and Midwives Act, 2019.', notes='Content not checked.')

lii('zw/act/2000/6', type=L, title_en='Health Professions Act [Chapter 27:19]', issuer_or_court='Parliament of Zimbabwe', date='2000', status='in force',
    topics=f'{REG};{FOR}', occupation='doctors;nurses;dentists;pharmacists;allied health professionals', summary_en='Sets up the Health Professions Authority and the councils that register doctors, nurses and other health practitioners, including foreign-qualified practitioners.', notes='Health Service Act amendment of 2023 (strike limits) not found on ZimLII; see README gaps.')

lii('na/act/2024/16', type=L, title_en='Health Professions Act, 2024', issuer_or_court='Parliament of Namibia', date='2024', status='in force',
    topics=f'{REG};{FOR}', occupation='doctors;nurses;pharmacists;allied health professionals', summary_en='New single law for the Health Professions Council of Namibia and registration of health practitioners.', notes='May replace the 2004 profession Acts below once in force; commencement to check.')
lii('na/act/2004/10', type=L, title_en='Medical and Dental Act, 2004', issuer_or_court='Parliament of Namibia', date='2004', status='unknown',
    topics=f'{REG};{FOR}', occupation='doctors;dentists', summary_en='Medical and Dental Council of Namibia and registration of doctors and dentists, including foreign-qualified.', notes='Status depends on commencement of the Health Professions Act 2024.')
lii('na/act/2004/8', type=L, title_en='Nursing Act, 2004', issuer_or_court='Parliament of Namibia', date='2004', status='unknown',
    topics=f'{REG};{REC}', occupation='nurses;midwives', summary_en='Nursing Council of Namibia; Part III on education, qualifications and registration.', notes='Status depends on the Health Professions Act 2024.')
lii('na/act/2004/7', type=L, title_en='Allied Health Professions Act, 2004', issuer_or_court='Parliament of Namibia', date='2004', status='unknown',
    topics=REG, occupation='allied health professionals', summary_en='Allied Health Professions Council and registration of allied health professionals.', notes='Status depends on the Health Professions Act 2024.')
lii('na/act/2004/9', type=L, title_en='Pharmacy Act, 2004', issuer_or_court='Parliament of Namibia', date='2004', status='unknown',
    topics=REG, occupation='pharmacists', summary_en='Pharmacy Council and registration of pharmacists.', notes='Status depends on the Health Professions Act 2024.')
lii('na/act/gn/2017/278', type=R, title_en='Regulations relating to Registration of Medical Practitioners, Qualifications that may be Registered as Specialities, 2017 (GN 278/2017)', issuer_or_court='Minister of Health and Social Services, Namibia', date='2017', status='in force',
    topics=f'{REG};{REC}', occupation='doctors', summary_en='Registration categories and registrable qualifications for medical practitioners.', notes='')
lii('na/act/gn/2017/220', type=R, title_en='Regulations relating to Registration of Nurses, Midwives and Accoucheurs, 2017 (GN 220/2017)', issuer_or_court='Minister of Health and Social Services, Namibia', date='2017', status='in force',
    topics=f'{REG};{REC}', occupation='nurses;midwives', summary_en='Registration of nurses and midwives, including qualifications obtained elsewhere.', notes='')
lii('na/act/gn/2008/51', type=R, title_en='Regulations relating to the Registration of Pharmacists, 2008 (GN 51/2008)', issuer_or_court='Minister of Health and Social Services, Namibia', date='2008', status='in force',
    topics=f'{REG};{REC}', occupation='pharmacists', summary_en='Registration of pharmacists and registrable qualifications.', notes='')
lii('na/act/gn/2015/24', type=R, title_en='Regulations relating to Minimum Requirements of Study for Registration and Registration of Clinical Officers, 2015 (GN 24/2015)', issuer_or_court='Minister of Health and Social Services, Namibia', date='2015', status='in force',
    topics=f'{REG};{REC}', occupation='clinical officers', summary_en='Study requirements and registration of clinical officers.', notes='')

lii('za/act/1974/56', type=L, title_en='Health Professions Act, 1974 (Act 56 of 1974)', issuer_or_court='Parliament of South Africa', date='1974', status='in force',
    topics=f'{REG};{FOR};{REC}', occupation='doctors;dentists;psychologists;allied health professionals', summary_en='HPCSA law: registration of medical practitioners, dentists and other professions, including persons with foreign qualifications (board examination, limited registration).', notes='Foreign-qualified route: FWMP endorsement + HPCSA curriculum review/board exam (see guidance rows).')
lii('za/act/1974/53', type=L, title_en='Pharmacy Act, 1974 (Act 53 of 1974)', issuer_or_court='Parliament of South Africa', date='1974', status='in force',
    topics=f'{REG};{FOR}', occupation='pharmacists', summary_en='South African Pharmacy Council law: registration of pharmacists, including persons qualified outside South Africa.', notes='')
lii('za/act/2003/61', type=L, title_en='National Health Act, 2003 (Act 61 of 2003)', issuer_or_court='Parliament of South Africa', date='2003', status='in force',
    topics='public health workforce;health workforce planning', occupation='health workers (all)', summary_en='Framework health law; Chapter 5 on human resources for health planning and development.', notes='')
lii('za/act/gn/2004/357', type=R, title_en='Registration of Medical Practitioners and Dentists Restricted to Non-Clinical Practice, 2004', issuer_or_court='Health Professions Council of South Africa', date='2004', status='in force',
    topics=REG, occupation='doctors;dentists', summary_en='Registration category for doctors and dentists limited to non-clinical work.', notes='')
lii('za/act/gn/1997/r1185', type=R, title_en='Recognition of Qualifications Obtained Outside the Republic for Purposes of Registration (pharmacists), 1997 (GN R1185)', issuer_or_court='South African Pharmacy Council / Minister of Health', date='1997', status='unknown',
    topics=f'{REC};{FOR}', occupation='pharmacists', summary_en='Lists foreign pharmacy qualifications recognised for registration in South Africa.', notes='Several earlier versions (1975, 1985-1987) also on LawLibrary.')
lii('za/act/gn/2001/554', type=R, title_en='Regulations Relating to the Qualifications Which Entitle Psychologists to Registration, 2001 (amended 2019)', issuer_or_court='Minister of Health, South Africa', date='2001', status='in force',
    topics=f'{REC};{REG}', occupation='psychologists', summary_en='Qualifications that entitle psychologists to registration.', notes='Amendment GN R1490 of 2019.')
lii('za/act/gn/2022/2599', type=R, title_en='Regulations Relating to the Qualifications for Registration of Optometrists, 2022 (amended 2026)', issuer_or_court='Minister of Health, South Africa', date='2022', status='in force',
    topics=f'{REC};{REG}', occupation='optometrists', summary_en='Qualifications that entitle optometrists to registration.', notes='')

lii('sc/act/1985/18', type=L, title_en='Nurses and Midwives Act (Cap. 145)', issuer_or_court='National Assembly of Seychelles', date='1985', status='in force',
    topics=f'{REG};{REC}', occupation='nurses;midwives', summary_en='Seychelles Nurses and Midwives Council and qualifications for registration (s.8).', notes='')
lii('sc/act/1994/15', type=L, title_en='Medical Practitioners and Dentists Act (Cap. 125)', issuer_or_court='National Assembly of Seychelles', date='1994', status='in force',
    topics=f'{REG};{FOR}', occupation='doctors;dentists', summary_en='Registration of doctors and dentists; Seychelles relies heavily on foreign doctors (incl. Cuban and Indian cooperation).', notes='')
lii('mw/act/1995/16', type=L, title_en='Nurses and Midwives Act (Cap. 36:02)', issuer_or_court='Parliament of Malawi', date='1995', status='in force',
    topics=f'{REG};temporary registration;{FOR}', occupation='nurses;midwives', summary_en='Nurses and Midwives Council of Malawi; s.35 provides limited registration.', notes='Section hit s.35.')
lii('mw/act/1987/17', type=L, title_en='Medical Practitioners and Dentists Act (Cap. 36:01)', issuer_or_court='Parliament of Malawi', date='1987', status='in force',
    topics=f'{REG};{FOR}', occupation='doctors;dentists', summary_en='Medical Council of Malawi and registration of doctors and dentists, including foreign-qualified.', notes='')
lii('sz/act/1965/16', type=L, title_en='Nurses and Midwives Act, 1965', issuer_or_court='Parliament of Eswatini', date='1965', status='in force',
    topics=REG, occupation='nurses;midwives', summary_en='Eswatini Nursing Council, examinations and registration of nurses and midwives.', notes='')
lii('sz/act/1970/3', type=L, title_en='Medical and Dental Practitioners Act, 1970', issuer_or_court='Parliament of Eswatini', date='1970', status='in force',
    topics=f'{REG};{FOR}', occupation='doctors;dentists', summary_en='Eswatini Medical and Dental Council and registration of doctors and dentists.', notes='See Mohale v Swaziland Medical and Dental Council [2018] SZHC 16 (lead).')
lii('gh/act/2013/857', type=L, title_en='Health Professions Regulatory Bodies Act, 2013 (Act 857)', issuer_or_court='Parliament of Ghana', date='2013', status='in force',
    topics=f'{REG};{FOR};{REC}', occupation='doctors;nurses;midwives;pharmacists;allied health professionals', summary_en='Single law for Ghana\'s health regulators (Medical and Dental Council, Nursing and Midwifery Council, Pharmacy Council, Allied Health Professions Council); s.59 registration of foreign trained practitioners.', notes='Section hits s.58-59.')
lii('gh/act/1996/525', type=L, title_en='Ghana Health Service and Teaching Hospitals Act, 1996 (Act 525)', issuer_or_court='Parliament of Ghana', date='1996', status='in force',
    topics='public health workforce;employment conditions', occupation='health workers (all)', summary_en='Sets up the Ghana Health Service, the main public employer of health workers.', notes='Amended by Act 1009 of 2019.')
lii('sl/act/2023/9', type=L, title_en='Sierra Leone Nursing and Midwifery Council Act, 2023', issuer_or_court='Parliament of Sierra Leone', date='2023', status='in force',
    topics=f'{REG};{REC}', occupation='nurses;midwives', summary_en='Nursing and Midwifery Council and registration of nurses and midwives.', notes='')
lii('sl/act/2022/3', type=L, title_en='Allied Health Professions Act, 2022', issuer_or_court='Parliament of Sierra Leone', date='2022', status='in force',
    topics=REG, occupation='allied health professionals', summary_en='Allied Health Professions Council and registration of allied health professionals.', notes='')
lii('mu/act/1999/30', type=L, title_en='Medical Council Act 1999', issuer_or_court='National Assembly of Mauritius', date='1999', status='in force',
    topics=f'{REG};temporary registration;{FOR}', occupation='doctors', summary_en='Medical Council of Mauritius; s.27 temporary registration of visiting medical practitioners.', notes='Section hit s.27.')
lii('mu/act/2003/47', type=L, title_en='Nursing Council Act 2003', issuer_or_court='National Assembly of Mauritius', date='2003', status='in force',
    topics=REG, occupation='nurses;midwives', summary_en='Nursing Council of Mauritius and registration of nurses and midwives.', notes='')
lii('mu/act/1999/31', type=L, title_en='Dental Council Act 1999', issuer_or_court='National Assembly of Mauritius', date='1999', status='in force',
    topics=REG, occupation='dentists', summary_en='Dental Council of Mauritius and registration of dentists.', notes='')
lii('rw/act/law/2012/44', type=L, title_en='Law No 44/2012 on the Organisation, Functioning and Competence of the Medical and Dental Council', issuer_or_court='Parliament of Rwanda', date='2012', status='in force',
    topics=REG, occupation='doctors;dentists', summary_en='Rwanda Medical and Dental Council and licensing of doctors and dentists.', notes='Original also in Kinyarwanda and French.')
lii('rw/act/mo/2011/24', type=R, title_en='Ministerial Order determining the List of Paramedical Professions and their Regulations, 2011', issuer_or_court='Minister of Health, Rwanda', date='2011', status='in force',
    topics=REG, occupation='allied health professionals', summary_en='Lists paramedical professions and their regulation.', notes='')

# ---------------------------------------------------------------- subnational (Kenyan counties, SA province)
COUNTY = [
    ('ke-016/act/2021/7', 'Machakos County', 'Machakos County Health Services Act, 2021', 'hs'),
    ('ke-041/act/2019/2', 'Siaya County', 'Siaya County Health Services Act, 2019', 'hs'),
    ('ke-019/act/2015/5b', 'Nyeri County', 'Nyeri County Health Services Act, 2015', 'hs'),
    ('ke-044/act/2019/3a', 'Migori County', 'Migori County Health Services Act, 2019', 'hs'),
    ('ke-012/act/2016/7', 'Meru County', 'Meru County Health Services Act, 2016', 'hs'),
    ('ke-022/act/2014/4', 'Kiambu County', 'Kiambu County Health Services Act, 2014', 'hs'),
    ('ke-010/act/2016/7', 'Marsabit County', 'Marsabit County Health Services Act, 2016', 'hs'),
    ('ke-035/act/2021/12', 'Kericho County', 'Kericho County Health Services Act, 2021', 'hs'),
    ('ke-001/act/2018/6', 'Mombasa County', 'Mombasa County Health Act, 2018', 'hs'),
    ('ke-005/act/2023/4', 'Lamu County', 'Lamu County Health Services and Community Health Act, 2023', 'ch'),
    ('ke-043/act/2020/4', 'Homa Bay County', 'Homa Bay County Community Health Services Act, 2020', 'ch'),
    ('ke-003/act/2023/6', 'Kilifi County', 'Kilifi County Community Health Services Act, 2023', 'ch'),
    ('ke-042/act/2022/5', 'Kisumu County', 'Kisumu County Community Health Services Act, 2022', 'ch'),
    ('ke-019/act/2024/6', 'Nyeri County', 'Nyeri County Community Health Services Act, 2024', 'ch'),
    ('ke-038/act/2022/4', 'Vihiga County', 'Vihiga County Community Health Services Act, 2022', 'ch'),
    ('ke-047/act/2019/1', 'Nairobi City County', 'Nairobi City County Community Health Service Act, 2019', 'ch'),
]
for akn, unit, title, kind in COUNTY:
    year = akn.split('/')[2]
    if kind == 'hs':
        lii(akn, subnational_unit=unit, type=L, title_en=title, issuer_or_court=f'{unit} Assembly', date=year, status='in force',
            topics='public health workforce;employment conditions', occupation='health workers (all)',
            summary_en=f'County law on health services in {unit}: county health facilities, management and the county health workforce (health is a devolved function in Kenya).',
            notes='Listed via Kenya Law county legislation search; workforce provisions not yet read.')
    else:
        lii(akn, subnational_unit=unit, type=L, title_en=title, issuer_or_court=f'{unit} Assembly', date=year, status='in force',
            topics='community health workers;employment conditions', occupation='community health promoters',
            summary_en=f'County law on community health services in {unit}: recruitment, training, stipends and supervision of community health promoters/volunteers.',
            notes='Listed via Kenya Law county legislation search; stipend and recruitment provisions not yet read.')
lii('za-kzn/act/2009/1', subnational_unit='KwaZulu-Natal', type=L, title_en='KwaZulu-Natal Health Act, 2009', issuer_or_court='KwaZulu-Natal Provincial Legislature', date='2009', status='in force',
    topics='public health workforce', occupation='health workers (all)', summary_en='Provincial health services law for KwaZulu-Natal (hospital boards, district health system, provincial health workforce).', notes='')

# ---------------------------------------------------------------- national guidance / policy (official sites)
add(country_iso2='ZA', type=G, title_en='Foreign Workforce Management Programme (FWMP): applications by foreign health professionals', issuer_or_court='National Department of Health, South Africa',
    date='2007-09-06', status='in force', url_official='https://www.gov.za/news/health-foreign-workforce-management-programme-06-sep-2007', source_tier='official (gov.za)',
    topics=f'recruitment;{FOR};ethical recruitment', occupation='health workers (all)',
    summary_en='All foreign health professionals seeking work in South Africa must first apply to the national Department of Health\'s FWMP for an endorsement letter before registering with the HPCSA or SANC; the page links the 2006 policy "Recruitment and Employment of Foreign Health Professionals in the RSA".',
    notes='Checked in browser 2026-12-06. 2006 policy says no active recruitment from developing countries without government-to-government agreements (secondary summary; policy PDF not yet located).')
add(country_iso2='ZA', type=G, title_en='HPCSA: foreign curricula requirements and review process (media release, 2024)', issuer_or_court='Health Professions Council of South Africa',
    date='2024', status='in force', url_official='https://hpcsa.co.za/Content/upload/publications/Media-Release/2024/Media_Release_HPCSA_FOREIGN_CURRICULA_REQUIREMENTS_AND_REVIEW_PROCESS.pdf', source_tier='official (regulator)',
    topics=f'{FOR};{REC}', occupation='doctors;dentists;allied health professionals',
    summary_en='Explains how foreign-qualified practitioners submit curricula for equivalence review; outcomes are registration, board examination or refusal; recognition valid for 3 years.', notes='URL from search result; not opened in browser.')
add(country_iso2='ZA', type=G, title_en='HPCSA Form 176: guidelines for registration of foreign qualified medical practitioners (2024)', issuer_or_court='Health Professions Council of South Africa',
    date='2024', status='in force', url_official='https://hpcsa.co.za/Content/upload/professional_boards/mdb/guidelines/Form_176_MP_2024.pdf', source_tier='official (regulator)',
    topics=f'{FOR};{REC}', occupation='doctors',
    summary_en='Document checklist and steps (FWMP endorsement, curriculum, English proficiency, board exam) for foreign-qualified doctors.', notes='URL from search result; not opened in browser.')
add(country_iso2='ZA', type=G, title_en='SANC revised guidelines for registration of foreign nurses (2016)', issuer_or_court='South African Nursing Council',
    date='2016-05-15', status='unknown', url_official='https://www.sanc.co.za/wp-content/uploads/2020/08/SANC-Revised-guidelines-Foreign-Registration-2016-05-15.pdf', source_tier='official (regulator)',
    topics=f'{FOR};{REC};temporary registration', occupation='nurses;midwives',
    summary_en='Criteria, applicant categories, SAQA evaluation, admission examination for foreign applicants, limited registration and appeals for internationally qualified nurses and midwives.', notes='Check for a newer version on sanc.co.za.')
add(country_iso2='KE', type=G, title_en='KMPDC press release: registration/recognition for EAC Partner States doctors', issuer_or_court='Kenya Medical Practitioners and Dentists Council',
    date='', status='in force', url_official='https://kmpdc.go.ke/resources/PRESS_RELEASE_REGISTRATION_RECOGNITION_FOR_EAC_PARTNER_STATES_DOCTORS.pdf', source_tier='official (regulator)',
    topics=f'{REC};free movement;regional integration', occupation='doctors;dentists',
    summary_en='EAC nationals trained at accredited EAC medical/dental schools who completed internship there are exempt from KMPDC pre-registration exams (reciprocal recognition under the EAC protocol).', notes='Date not shown in search result.')
add(country_iso2='NG', type=G, title_en='National Policy on Health Workforce Migration (2024)', issuer_or_court='Federal Ministry of Health and Social Welfare, Nigeria',
    date='2024-08-12', status='in force', url_official='https://channelstv.com/wp-content/uploads/2024/08/NATIONAL-POLICY-ON-HWF-MIGRATION_FINALCOPY_PDF.pdf', source_tier='secondary (copy hosted by Channels TV)',
    topics='emigration;ethical recruitment;retention;bilateral agreement', occupation='health workers (all)',
    summary_en='Approved by the Federal Executive Council in August 2024: better data on health worker movements, retention in underserved areas, and ethical, bilateral, whole-of-government managed migration aligned with the WHO Code.', notes='No copy found on health.gov.ng; replace link when official copy found.')

# ---------------------------------------------------------------- bilateral agreements
add(country_iso2='KE', type=A, title_en='Bilateral agreement between Kenya and the United Kingdom for collaboration on healthcare workforce (2021)', issuer_or_court='Government of Kenya; Government of the United Kingdom',
    date='2021', status='in force', url_official='https://www.gov.uk/government/publications/bilateral-agreement-between-the-uk-and-kenya-on-healthcare-workforce-collaboration/bilateral-agreement-between-the-government-of-the-republic-of-kenya-and-the-government-of-the-united-kingdom-of-great-britain-and-northern-ireland-for',
    source_tier='official (gov.uk)', topics='bilateral agreement;recruitment;ethical recruitment;employment conditions', occupation='nurses;health workers (all)',
    summary_en='Government-to-government framework for recruiting (mainly unemployed) Kenyan nurses and other health workers to the UK: objective, implementing agencies, cooperation, employment conditions, regulation of recruitment, joint implementation committee, dispute resolution and termination.',
    notes='Text checked in browser 2026-12-06 (13 articles). Published on gov.uk 11 Nov 2021; signed July 2021 per press. Makes Kenya "amber" under the UK Code.')
add(country_iso2='GH', type=A, title_en='Agreement between Ghana and Barbados on the recruitment of Ghanaian nurses (2019)', issuer_or_court='Government of Ghana; Government of Barbados',
    date='2019-11-15', status='unknown', url_official='', source_tier='secondary (press reports)',
    topics='bilateral agreement;recruitment;employment conditions', occupation='nurses',
    summary_en='Signed at Jubilee House: Ghana supplies registered nurses (initially 120, at least three years\' experience in specialties); Barbados provides safe working conditions and pay on par with Barbadian nurses.',
    notes='Official presidency.gov.gh page now 404. Later deployments reported 2020-2024.')
add(country_iso2='KE', type=A, title_en='Migration and mobility agreement between Kenya and Germany (2024)', issuer_or_court='Government of Kenya; Federal Government of Germany',
    date='2024-09-13', status='in force', url_official='https://www.bmi.bund.de/SharedDocs/pressemitteilungen/EN/2024/09/kenia_migrationsabkommen.html', source_tier='official (German Federal Interior Ministry press release)',
    topics='bilateral agreement;recruitment;return', occupation='skilled workers (health not confirmed)',
    summary_en='Comprehensive skilled-labour migration and returns agreement; Germany says sectors were chosen where no brain drain is expected for Kenya, so coverage of nurses is unclear.', notes='Agreement text not published; press release only.')

# ---------------------------------------------------------------- regional and international instruments
add(country_iso2='XR', type=A, title_en='Protocol to the Treaty Establishing the African Economic Community Relating to Free Movement of Persons, Right of Residence and Right of Establishment (2018)', issuer_or_court='African Union Assembly',
    date='2018-01-29', status='unknown', url_official='https://archives.au.int/handle/123456789/7185', source_tier='official (AU archive)',
    topics='free movement;recognition of qualifications;regional integration', occupation='health workers (all)',
    summary_en='AU free movement protocol in three phases (entry, residence, establishment); provides for free movement of workers (art. 14) and mutual recognition of qualifications (art. 18).', notes='Not yet in force (ratifications below threshold as of last check); article numbers from ILO summary, confirm on text.')
add(country_iso2='XR', type=G, title_en='Migration Policy Framework for Africa and Plan of Action (2018-2030)', issuer_or_court='African Union Commission',
    date='2018-05', status='in force', url_official='https://au.int/sites/default/files/newsevents/workingdocuments/32718-wd-english_revised_au_migration_policy_framework_for_africa.pdf', source_tier='official (au.int, working-document copy)',
    topics='labour migration;emigration;ethical recruitment', occupation='health workers (all)',
    summary_en='AU policy framework on nine migration themes, including labour migration and brain drain of skilled workers such as health professionals.', notes='au.int copy is a draft labelled 2018-2027; final 2018-2030 text on pap.au.int/faolex.')
add(country_iso2='XR', type=A, title_en='Protocol on the Establishment of the East African Community Common Market (2009), art. 11', issuer_or_court='East African Community',
    date='2009-11-20', status='in force', url_official='https://repository.eac.int/items/0c053322-aae8-4f81-a505-a3fe23eff295', source_tier='official (EAC repository)',
    topics='free movement;recognition of qualifications;regional integration', occupation='health workers (all)',
    summary_en='Free movement of workers in the EAC; art. 11 commits Partner States to mutual recognition and harmonisation of academic and professional qualifications (implemented by Annex VI MRA Regulations 2011).', notes='In force 1 Jan 2010. Basis of EAC reciprocal recognition of doctors (KMPDC row).')
add(country_iso2='XR', type=G, title_en='EAC mutual recognition agreements (professional qualifications)', issuer_or_court='East African Community Secretariat',
    date='', status='unknown', url_official='https://eac.int/education/mutual-recognition-agreements', source_tier='official (eac.int)',
    topics='recognition of qualifications;regional integration', occupation='doctors;dentists;nurses',
    summary_en='EAC page on MRAs negotiated under the Common Market Protocol; medical/dental joint school inspections underpin reciprocal recognition; nursing and midwifery harmonisation still in progress.', notes='Page undated.')
add(country_iso2='XR', type=A, title_en='SADC Protocol on Health (1999)', issuer_or_court='Southern African Development Community',
    date='1999-08-18', status='in force', url_official='https://sadc.int/document/protocol-health-1999', source_tier='official (sadc.int)',
    topics='health workforce planning;regional integration;training', occupation='health workers (all)',
    summary_en='Regional health cooperation, including education and training of health personnel and harmonised approaches to human resources for health.', notes='Article on human resources/training to cite after reading text.')
add(country_iso2='XR', type=A, title_en='SADC Protocol on Employment and Labour (2014)', issuer_or_court='Southern African Development Community',
    date='2014', status='unknown', url_official='https://www.sadc.int/sadc-protocols', source_tier='official (sadc.int)',
    topics='labour migration;migrant worker rights;regional integration', occupation='health workers (all)',
    summary_en='Art. 19 on protection of migrant workers\' rights; legal basis of the SADC Labour Migration Policy Framework (2014) and Labour Migration Action Plan 2020-2025.', notes='Entry into force to check.')
add(country_iso2='XR', type=A, title_en='ECOWAS Protocol A/P1/5/79 relating to Free Movement of Persons, Residence and Establishment (1979)', issuer_or_court='Economic Community of West African States',
    date='1979-05-29', status='in force', url_official='', source_tier='',
    topics='free movement;regional integration', occupation='health workers (all)',
    summary_en='Free movement of community citizens with supplementary protocols on residence (1986) and establishment (1990); basis for intra-ECOWAS mobility of health professionals.', notes='Official ECOWAS link not yet found; add.')
add(country_iso2='XR', type=G, title_en='Africa Health Workforce Investment Charter (2024)', issuer_or_court='WHO Regional Office for Africa with Member States and partners',
    date='2024-05', status='in force', url_official='https://www.afro.who.int/sites/default/files/2023-08/Africa%20Health%20Workforce%20Investment%20Charter_v6_May%202023.pdf', source_tier='official (WHO AFRO)',
    topics='retention;health workforce planning;emigration', occupation='health workers (all)',
    summary_en='Commitment by African governments and investors to halve inequities in access to health workers by 2030, including retention and migration management; launched at Windhoek forum, May 2024.', notes='Link is the May 2023 draft (v6); final launch version to add.')
add(country_iso2='XW', type=G, title_en='WHO Global Code of Practice on the International Recruitment of Health Personnel (WHA63.16, 2010)', issuer_or_court='World Health Assembly',
    date='2010-05-21', status='in force', url_official='https://www.who.int/publications/i/item/wha6316', source_tier='official (who.int)',
    topics='ethical recruitment;emigration;bilateral agreement', occupation='health workers (all)',
    summary_en='Voluntary global code on ethical international recruitment of health personnel, with special protection for developing countries and a three-year national reporting cycle.', notes='Global instrument; other regional threads may list it too (dedupe at publish).')
add(country_iso2='XW', type=P, title_en='WHO health workforce support and safeguards list 2023', issuer_or_court='World Health Organization',
    date='2023-03-08', status='in force', url_official='https://www.who.int/publications/i/item/9789240069787', source_tier='official (who.int)',
    topics='ethical recruitment;emigration', occupation='health workers (all)',
    summary_en='Lists 55 countries (37 in Africa) with the most pressing health workforce needs; destination countries are asked not to actively recruit from them without government-to-government agreements.', notes='Checked in browser 2026-12-06. Check whether a 2026 update exists. Global; dedupe at publish.')
add(country_iso2='GB', type=G, title_en='Code of practice for the international recruitment of health and social care personnel in England (red/amber country list)', issuer_or_court='Department of Health and Social Care, United Kingdom',
    date='2025-03-27', status='in force', url_official='https://www.gov.uk/government/publications/code-of-practice-for-the-international-recruitment-of-health-and-social-care-personnel/code-of-practice-for-the-international-recruitment-of-health-and-social-care-personnel-in-england',
    source_tier='official (gov.uk)', topics='ethical recruitment;bilateral agreement', occupation='health workers (all);care workers',
    summary_en='Destination-country code: no active recruitment from WHO safeguards-list ("red") countries, most of them African, unless a government-to-government agreement makes them "amber" (e.g. Kenya).', notes='UK instrument kept here because it sets rules for recruitment from African states; Europe thread may also list it.')

# ---------------------------------------------------------------- court decisions (LII search snippets)
def dec(akn, title, court, date, summary, topics, occ, notes=''):
    lii(akn, type=D, title_en=title, issuer_or_court=court, date=date, status='unknown', topics=topics, occupation=occ, summary_en=summary, notes=notes)


dec('ke/judgment/keelrc/2018/1951', 'Samuel Nduati & 2 others v Cabinet Secretary, Ministry of Health & 4 others [2018] KEELRC 1951 (KLR)', 'Employment and Labour Relations Court, Kenya', '2018-05-31',
    'Petition against hiring of Cuban specialist doctors under the Kenya-Cuba health cooperation; petitioners argued urgency and that local doctors were available.', 'bilateral agreement;recruitment;work permits', 'doctors', 'Interlocutory ruling.')
dec('ke/judgment/keelrc/2018/1776', 'Nduati & 3 others v Cabinet Secretary Ministry of Health & 9 others [2018] KEELRC 1776 (KLR)', 'Employment and Labour Relations Court, Kenya', '2018-06-19',
    'Challenge to employment of Cuban doctors (and other foreign medical practitioners) in Kenyan health facilities, including claims that Cuban doctors were paid more than Kenyan doctors.', 'bilateral agreement;non-discrimination;employment conditions', 'doctors')
dec('za/judgment/zalcjhb/2018/459', 'Aleaga v MEC for Health and Welfare Gauteng Province and Others [2018] ZALCJHB 459', 'Labour Court of South Africa, Johannesburg', '2018-10-24',
    'Cuban doctor employed under the South Africa-Cuba cooperation treaty; effect of treaty visa cancellation on employment; Public Service Act and LRA held not applicable in the usual way; unfair dismissal must go through the LRA.', 'bilateral agreement;work permits;employment conditions', 'doctors')
dec('ke/judgment/kehc/2019/5244', 'Stanley Khainga v Kenya Medical Practitioners & Dentists Board & 5 others [2019] KEHC 5244 (KLR)', 'High Court of Kenya', '2019-07-29',
    'Plastic surgeons challenged the licensing of foreign doctors (e.g. for medical camps), arguing it denied local doctors income and jobs.', f'{FOR};temporary registration', 'doctors')
dec('ke/judgment/kehc/2020/10322', 'Stanley Khainga & 2 others (Kenya Society of Plastic Surgery) v ... [2020] KEHC 10322 (KLR)', 'High Court of Kenya', '2020-11-26',
    'Continuation of the plastic surgeons\' challenge to the influx of foreign doctors practising under foreign doctors\' licences.', f'{FOR};temporary registration', 'doctors')
dec('ke/judgment/kehc/2021/13153', 'Rutaganda Viateur v Kenya Medical Practitioners and Dentists Council [2021] KEHC 13153 (KLR)', 'High Court of Kenya', '2021-07-08',
    'Foreign doctor issued a temporary licence for foreign doctors challenged the Council\'s licensing decisions; Council\'s power to assess and license foreign nationals.', f'{FOR};temporary registration', 'doctors', 'Related employment case: Rutaganda Viateur v Embu Children\'s Hospital [2020] KEELRC 1101.')
dec('ke/judgment/keelrc/2022/395', 'Leon Kabangela Mtambwa v St. Orsola Catholic Hospital-Matiri [2022] eKLR', 'Employment and Labour Relations Court, Kenya', '2022-03-23',
    'Employment claim by a foreign doctor holding a KMPDC temporary licence for foreign doctors and work permits.', 'work permits;employment conditions;temporary registration', 'doctors')
dec('ke/judgment/keelrc/2014/352', 'Dr. Samson Gwer & 5 others v Kenya Medical Research Institute (KEMRI) & 3 others [2014] KEELRC 352 (KLR)', 'Employment and Labour Relations Court, Kenya', '2014',
    'Kenyan doctors at a KEMRI research programme alleged pay and career discrimination in favour of expatriate (European) researchers and doctors.', 'non-discrimination;employment conditions', 'doctors')
dec('ke/judgment/keca/2019/988', 'Kenya Medical Research Institute v Gwer & 8 others [2019] KECA 988 (KLR)', 'Court of Appeal of Kenya', '2019-02-08',
    'Appeal in the KEMRI doctors\' discrimination case (local vs expatriate staff).', 'non-discrimination;employment conditions', 'doctors')
dec('ke/judgment/kesc/2020/66', 'Gwer & 5 others v Kenya Medical Research Institute & 3 others [2020] KESC 66 (KLR)', 'Supreme Court of Kenya', '2020-01-10',
    'Supreme Court on alleged discrimination favouring EEA residents and "white expatriates" in pay and promotion of research doctors.', 'non-discrimination;employment conditions', 'doctors')
dec('za/judgment/zasca/2000/29', 'Minister of Health and Another v Maliszewski and Others [2000] ZASCA 29', 'Supreme Court of Appeal of South Africa', '2000-05-30',
    'Whether foreign-qualified doctors (citizens after 1991) were entitled to full registration without passing the evaluation examination under a once-off 1991 dispensation.', f'{FOR};{REC}', 'doctors')
dec('za-nw/judgment/zanwhc/2025/363', 'L N K v MEC for Health North West [2025] ZANWHC 363', 'High Court of South Africa, North West', '2025-05-02',
    'Case of a foreign doctor in a provincial hospital; court describes the Foreign Workforce Management endorsement certificate that foreign doctors need.', f'{FOR};employment conditions', 'doctors', 'Snippet only; facts to read.')
dec('za-gp/judgment/zagpphc/2022/1452', 'Leyka v Minister of Health and Others [2022] ZAGPPHC 1452', 'High Court of South Africa, Pretoria', '2022-07-18',
    'Allocation of medical internship posts; places for non-citizens, including refugees and asylum seekers, wishing to register as medical interns.', 'internship;refugees;registration and licensing', 'doctors')
dec('za-ec/judgment/zaecbhc/2023/75', 'Ndjibu and Others v MEC for Health, Eastern Cape Province and Others [2023] ZAECBHC 75', 'High Court of South Africa, Bhisho', '2023-10-10',
    'Appointments of foreign nationals (health professionals) in the provincial health department set aside as unlawful under s.10(1)(a) Public Service Act.', 'public health workforce;work permits;non-discrimination', 'doctors;health workers (all)')
dec('za-ec/judgment/zaecbhc/2025/33', 'Njibu and Others v MEC for Health, Eastern Cape Province and Others [2025] ZAECBHC 33', 'High Court of South Africa, Bhisho (full court appeal)', '2025',
    'Appeal from Ndjibu (2023) on appointment of foreign nationals in the Eastern Cape health department.', 'public health workforce;work permits', 'doctors;health workers (all)', 'Outcome to read.')
dec('zm/judgment/zmhc/2013/24', 'Wang v Health Professionals Council of Zambia [2013] ZMHC 24', 'High Court of Zambia', '2013-09-10',
    'Foreign practitioner\'s dispute with the Health Professions Council of Zambia over registration/licensing.', f'{FOR}', 'doctors', 'Found on "foreign health professionals" search; snippet not read, confirm facts.')

COLS = ['id', 'region', 'country_iso2', 'subnational_unit', 'type', 'title_original', 'title_en', 'issuer_or_court', 'date', 'status',
        'url_official', 'source_tier', 'topics', 'occupation', 'summary_en', 'notes']

counter = {}
out = []
for r in rows:
    cc = r['country_iso2']
    counter[cc] = counter.get(cc, 0) + 1
    rec = {c: r.get(c, '') for c in COLS}
    rec['id'] = f"hcw-af-{cc.lower()}-{counter[cc]:03d}"
    rec['region'] = 'africa'
    rec['topics'] = ';'.join(t.strip() for t in rec['topics'].split(';') if t.strip())
    if not rec['notes']:
        rec['notes'] = 'Listed on the source on 2026-12-06.'
    out.append(rec)

with open(OUT, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=COLS)
    w.writeheader()
    w.writerows(out)
print(len(out), 'rows ->', OUT)
