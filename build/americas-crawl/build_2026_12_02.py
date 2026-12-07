"""Build the Americas incoming CSVs of 2 December 2026 from the raw search exports.

Run from the repository root:  python3 build/americas-crawl/build_2026_12_02.py

Inputs: data/americas/incoming/raw/*.txt (pipe-separated rows copied from the official
search results; see README in data/americas/incoming/). Laws, regional instruments and
Inter-American Court rows are listed in this file because they were looked up one by one.
Writes the CSV files in data/americas/incoming/.
"""
import csv
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
INC = ROOT / "data" / "americas" / "incoming"
RAW = INC / "raw"
TODAY = "2026-12-02"

DEC_COLS = ["country", "court", "level", "date", "case_no", "name", "topic_from_official_summary",
            "scope", "search_terms", "official_link", "source_tier", "status", "site_status", "checked_on", "note"]


def write(name, cols, rows):
    with (INC / name).open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, lineterminator="\n")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in cols})
    print(name, len(rows))


# ---------------------------------------------------------------- Canada
CA_TERMS = ['"seasonal agricultural worker"', '"Seasonal Agricultural Worker Program"',
            '"temporary foreign worker" AND (farm OR agricultural OR agriculture)', '"agricultural stream"',
            '"farm worker" AND "work permit"', '"migrant worker"', '"LMIA" AND (farm OR agricultural)',
            '"live-in caregiver" AND abuse',
            '"temporary foreign worker program" AND (compliance OR "administrative monetary penalty")',
            '"vulnerable worker" AND "work permit"', '"agricultural worker"', 'farmworker OR farmworkers',
            '"temporary foreign worker" AND (abuse OR exploitation OR trafficking)',
            '"employer-specific work permit"', '"caregiver program" AND exploitation']
FARM = {0, 1, 2, 3, 4, 6, 10, 11}
CARE = {7, 14}
COURTS = {"fc-cf": ("Federal Court of Canada", "first instance"),
          "fca-caf": ("Federal Court of Appeal, Canada", "appeal"),
          "tcc-cci": ("Tax Court of Canada", "first instance")}
ON_SITE = {"2013 FCA 264": ""}
ca = []
for line in (RAW / "ca_fc_raw.txt").read_text(encoding="utf-8").splitlines():
    cit, date, name, col, item, tags = line.split("|")
    tags = {int(t) for t in tags.split(".")}
    if tags & FARM:
        scope = "farm work (SAWP / agricultural stream / farm worker)"
    elif tags & CARE:
        scope = "caregiver / domestic work"
    elif 8 in tags:
        scope = "TFWP employer compliance"
    else:
        scope = "temporary foreign workers (other)"
    court, level = COURTS[col]
    ca.append(dict(country="CA", court=court, level=level, date=date, case_no=cit or "(no neutral citation)",
                   name=name, topic_from_official_summary="",
                   scope=scope, search_terms="; ".join(CA_TERMS[t] for t in sorted(tags)),
                   official_link=f"https://decisions.fct-cf.gc.ca/{col}/decisions/en/item/{item}/index.do",
                   source_tier="official (Federal Courts decisions database)", status="Unverified",
                   site_status="new", checked_on=TODAY,
                   note="Listing only; judgment not read. Found by full-text search of the Federal Court and Federal Court of Appeal database. Scope is a guess from the search terms that matched."))
SCC = [("2026 SCC 7", "2026-03-06", "Quebec (Attorney General) v. Kanyinda", 21399,
        "Matched \"temporary foreign worker\": eligibility of refugee claimants for subsidised childcare (equality)"),
       ("2020 SCC 5", "2020-02-28", "Nevsun Resources Ltd. v. Araya", 18169,
        "Matched \"migrant worker\": civil claims in Canada over forced labour at an Eritrean mine (customary international law)"),
       ("2015 SCC 4", "2015-01-30", "Saskatchewan Federation of Labour v. Saskatchewan", 14610,
        "Matched \"agricultural workers\"/\"farm workers\": right to strike (Charter s. 2(d)); context for Dunmore and Fraser"),
       ("2007 SCC 27", "2007-06-08", "Health Services and Support - Facilities Subsector Bargaining Assn. v. British Columbia", 2366,
        "Matched \"agricultural workers\"/\"farm workers\": collective bargaining protected by Charter s. 2(d); context for Fraser")]
for cit, date, name, item, topic in SCC:
    ca.append(dict(country="CA", court="Supreme Court of Canada", level="apex", date=date, case_no=cit, name=name,
                   topic_from_official_summary=topic, scope="context", search_terms="see topic",
                   official_link=f"https://decisions.scc-csc.ca/scc-csc/scc-csc/en/item/{item}/index.do",
                   source_tier="official (Supreme Court of Canada judgments)", status="Unverified", site_status="new",
                   checked_on=TODAY, note="Not read. Dunmore (2001 SCC 94) and Fraser (2011 SCC 20) are already on theimr.org."))
for r in ca:
    if r["case_no"] == "2010 FC 810":
        r["note"] += " The Federal Court of Appeal ruling in Toussaint (2011 FCA 213) is already on theimr.org; this is the first-instance ruling."
write("court-decisions-ca-2026-12-02.csv", DEC_COLS, ca)

# ---------------------------------------------------------------- Brazil
br = []
for line in (RAW / "br_stf_raw.txt").read_text(encoding="utf-8").splitlines():
    case, date, organ, uf, sid, topic, scope = line.split("|")
    on_site = case in ("ADPF 509", "RE 587970")
    br.append(dict(country="BR", court=f"Supreme Federal Court of Brazil ({organ})", level="apex", date=date,
                   case_no=case, name=case, topic_from_official_summary=topic + f" (origin: {uf})" if uf else topic,
                   scope=scope, search_terms="ementa: migrants/foreign workers + work or welfare; slave-like labour",
                   official_link=f"https://jurisprudencia.stf.jus.br/pages/search/{sid}/false",
                   source_tier="official (STF jurisprudence search)", status="Unverified",
                   site_status="ON SITE" if on_site else "new", checked_on=TODAY,
                   note=("Already on theimr.org (see decisions.csv). " if on_site else "") +
                   "Topic is our English summary of the first line of the official headnote (ementa); full text not read."))
for line in (RAW / "br_tst_raw.txt").read_text(encoding="utf-8").splitlines():
    case, date, organ, topic = line.split("|")
    m = re.search(r"(\d+)-(\d+)\.(\d{4})\.5\.(\d+)\.(\d+)", case)
    num, dig, year, trt, vara = m.groups()
    link = ("https://consultaprocessual.tst.jus.br/consultaProcessual/consultaTstNumUnica.do?consulta=Consultar"
            f"&conscsjt=&numeroTst={int(num)}&digitoTst={dig}&anoTst={year}&orgaoTst=5&tribunalTst={trt}&varaTst={vara}")
    br.append(dict(country="BR", court=f"Superior Labour Court of Brazil ({organ})", level="apex", date=date,
                   case_no=case, name=case, topic_from_official_summary=topic, scope="migrant workers",
                   search_terms="ementa: imigrante, migrante, estrangeiro trabalhador rural, venezuelano, haitiano, boliviano, paraguaio, refugiado",
                   official_link=link, source_tier="official (TST case record)", status="Unverified", site_status="new",
                   checked_on=TODAY,
                   note="Found on jurisprudencia.tst.jus.br; link opens the official case record by unified number. Topic is our English summary of the matching headnote passage; full text not read."))
write("court-decisions-br-2026-12-02.csv", DEC_COLS, br)

# ---------------------------------------------------------------- Ecuador
ec = []
for line in (RAW / "ec_cc_raw.txt").read_text(encoding="utf-8").splitlines():
    no, date, decision, topic = line.split("|")
    q = '{"textoSentencia":"","numSentencia":"%s","numeroCausa":"","flag":false}' % no
    ec.append(dict(country="EC", court="Constitutional Court of Ecuador", level="apex", date=date or "20" + no[-2:],
                   case_no=f"Sentencia {no}", name=f"Sentencia {no}", topic_from_official_summary=f"{topic}. Decision: {decision}.",
                   scope="migration", search_terms="movilidad humana trabajador; personas migrantes extranjeras deportación refugio",
                   official_link="https://buscador.corteconstitucional.gob.ec/buscador-externo/principal/resultadoSentencia?search=" + q.replace('"', "%22").replace(" ", "%20"),
                   source_tier="official (Corte Constitucional search)", status="Unverified", site_status="new", checked_on=TODAY,
                   note="Listing only. Date blank in the search list where only the year (from the sentence number) is given."))
write("court-decisions-ec-2026-12-02.csv", DEC_COLS, ec)

# ---------------------------------------------------------------- Inter-American Court
IA = [("AR", 463, "2022-08-31", "Habbal y otros Vs. Argentina", "migration",
       "Revocation of the residence and nationality-related status of a Syrian-born woman and her children (preliminary objections and merits). The IACHR report on the same facts (Raghda Habal and son v. Argentina) is already on theimr.org"),
      ("BR", 407, "2020-07-15", "Empleados de la Fábrica de Fuegos de Santo Antônio de Jesus y sus familiares Vs. Brasil",
       "labour exploitation", "Explosion at an informal fireworks factory: State duty to inspect hazardous work; poverty and discrimination of women workers"),
      ("HN", 432, "2021-08-31", "Buzos Miskitos (Lemoth Morris y otros) Vs. Honduras", "labour exploitation",
       "Miskito lobster divers: unsafe work, business and human rights, right to just and favourable conditions of work"),
      ("AR", 404, "2020-06-09", "Spoltore Vs. Argentina", "labour rights (context)",
       "Delay in a labour lawsuit for occupational disease: right to just, equitable and satisfactory working conditions (art. 26)"),
      ("PE", 340, "2017-08-31", "Lagos del Campo Vs. Perú", "labour rights (context)",
       "First ruling applying art. 26 to labour stability and freedom of expression of a worker representative"),
      ("PE", 344, "2017-11-23", "Trabajadores Cesados de Petroperú y otros Vs. Perú", "labour rights (context)",
       "Collective dismissals of public-sector workers: right to work and judicial protection"),
      ("PE", 448, "2022-02-01", "Federación Nacional de Trabajadores Marítimos y Portuarios (FEMAPOR) Vs. Perú", "labour rights (context)",
       "Non-payment of pension adjustments to port workers"),
      ("PE", 526, "2024-06-06", "Miembros del Sindicato Único de Trabajadores de ECASA (SUTECASA) Vs. Perú", "labour rights (context)",
       "Non-enforcement of collective bargaining wage gains"),
      ("PE", 590, "2026-04-21", "Bravo Garvich y otros (Trabajadores Cesados de la Empresa Nacional de Puertos S.A.) Vs. Perú",
       "labour rights (context)", "Dismissed port workers (title as listed by the Court; not read)"),
      ("CR", 453, "2022-06-22", "Guevara Díaz Vs. Costa Rica", "labour rights (context)",
       "Discrimination on grounds of disability in public employment"),
      ("GT", 445, "2021-11-17", "Extrabajadores del Organismo Judicial Vs. Guatemala", "labour rights (context)",
       "Dismissal of judicial employees after a strike: freedom of association and right to strike")]
ia = [dict(country=c, court="Inter-American Court of Human Rights", level="regional", date=d, case_no=f"Serie C No. {n}",
           name=f"Caso {nm}", topic_from_official_summary=t, scope=s, search_terms="titles on corteidh.or.cr/casos_sentencias.cfm",
           official_link=f"https://www.corteidh.or.cr/docs/casos/articulos/seriec_{n}_esp.pdf",
           source_tier="official (Inter-American Court)", status="Unverified", site_status="new", checked_on=TODAY,
           note="Picked from the Court's list of judgments by title. Topic line is our working summary from the title and the Court's published case summaries; check against the judgment.")
      for c, n, d, nm, s, t in IA]
write("court-decisions-iacthr-2026-12-02.csv", DEC_COLS, ia)

# ---------------------------------------------------------------- national laws
LAW_COLS = ["country", "title", "title_local", "number", "kind", "adopted", "in_force", "amended",
            "covers_farm_or_domestic_work", "official_link", "checked_on", "note"]
NO = ""  # checked_on blank = link not opened in this crawl
L = [
 ("CA", "Immigration and Refugee Protection Act", "", "S.C. 2001, c. 27", "statute", "2001-11-01", "2002-06-28", "", "no",
  "https://laws-lois.justice.gc.ca/eng/acts/I-2.5/", TODAY, "Already listed in migration-norms.csv; here for the national-laws table."),
 ("CA", "Immigration and Refugee Protection Regulations", "", "SOR/2002-227", "regulation", "2002-06-11", "2002-06-28", "", "yes",
  "https://laws-lois.justice.gc.ca/eng/regulations/SOR-2002-227/", TODAY, "Temporary Foreign Worker Program rules: employer conditions and inspections (ss. 209.2-209.997), open work permits for vulnerable workers (s. 207.1), international agreements such as SAWP (s. 204)."),
 ("CA", "Agricultural Employees Protection Act, 2002 (Ontario)", "", "S.O. 2002, c. 16", "statute", "2002", "2003-06-17", "2019-04-03", "yes",
  "https://www.ontario.ca/laws/statute/02a16", TODAY, "Limited associational regime for farm workers upheld in Ontario (AG) v. Fraser, 2011 SCC 20."),
 ("CA", "Employment Protection for Foreign Nationals Act, 2009 (Ontario)", "", "S.O. 2009, c. 32", "statute", "2009", "2010-03-22", "", "yes",
  "https://www.ontario.ca/laws/statute/09e32", NO, "Recruitment fee ban; first covered live-in caregivers, extended to all foreign nationals working under an immigration program. Link not opened."),
 ("CA", "Ontario Regulation 285/01 under the Employment Standards Act, 2000 (exemptions, including farm employees)", "", "O. Reg. 285/01", "regulation", "2001", "", "", "excluded",
  "https://www.ontario.ca/laws/regulation/010285", NO, "Excludes farm employees from hours of work, overtime, and some holiday rules. Link not opened."),
 ("CA", "Temporary Foreign Worker Protection Act (British Columbia)", "", "S.B.C. 2018, c. 45", "statute", "2018", "", "", "yes",
  "https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/18045", TODAY, "Licensing of recruiters and registration of employers of foreign workers."),
 ("CA", "The Worker Recruitment and Protection Act (Manitoba)", "", "C.C.S.M. c. W197", "statute", "2008", "", "", "yes",
  "https://web2.gov.mb.ca/laws/statutes/ccsm/w197.php", TODAY, "Licensing of foreign worker recruiters and employer registration."),
 ("CA", "Seasonal Agricultural Worker Program (official programme guidance, Employment and Social Development Canada)", "", "", "official guidance", "1966", "", "", "yes",
  "https://www.canada.ca/en/employment-social-development/services/foreign-workers/agricultural/seasonal-agricultural.html", NO,
  "Official guidance, not legislation (second tier). Programme runs under bilateral MOUs with Mexico and Caribbean states. Link not opened."),
 ("MX", "Migration Law", "Ley de Migración", "DOF 25-05-2011", "statute", "2011-05-25", "", "", "no",
  "https://www.diputados.gob.mx/LeyesBiblio/pdf/LMigra.pdf", NO, "Already in migration-norms.csv. Chamber of Deputies portal did not load from oto's computer on 2026-12-02; link not opened."),
 ("MX", "Regulations of the Migration Law", "Reglamento de la Ley de Migración", "DOF 28-09-2012", "regulation", "2012-09-28", "", "", "yes",
  "https://www.diputados.gob.mx/LeyesBiblio/regley/Reg_LMigra.pdf", NO, "Includes the Border Worker Visitor Card used by Guatemalan and Belizean farm workers in southern Mexico. Link not opened."),
 ("MX", "Law on Refugees, Complementary Protection and Political Asylum", "Ley sobre Refugiados, Protección Complementaria y Asilo Político", "DOF 27-01-2011", "statute", "2011-01-27", "", "", "no",
  "https://www.diputados.gob.mx/LeyesBiblio/pdf/LRPCAP.pdf", NO, "Link not opened."),
 ("MX", "Federal Labour Law (chapters on field workers and domestic workers)", "Ley Federal del Trabajo", "DOF 01-04-1970", "statute", "1970-04-01", "1970-05-01", "", "yes",
  "https://www.diputados.gob.mx/LeyesBiblio/pdf/LFT.pdf", NO, "Title Six, Chapter VIII (field workers) and Chapter XIII (domestic workers, 2019 reform). Chapter on field workers already in farmworker-norms.csv. Link not opened."),
 ("CL", "Law 21.325 on Migration and Foreigners", "Ley 21.325 de Migración y Extranjería", "Ley 21.325", "statute", "2021-04-20", "", "", "no",
  "https://www.bcn.cl/leychile/navegar?idNorma=1158549", TODAY, "Replaced Decree-Law 1094 of 1975."),
 ("CL", "Labour Code (chapter on seasonal agricultural workers, arts. 93-97)", "Código del Trabajo (DFL 1)", "DFL 1, 2002", "statute", "2003-01-16", "", "", "yes",
  "https://www.bcn.cl/leychile/navegar?idNorma=207436", NO, "Link not opened; confirm the idNorma."),
 ("AR", "Migration Law No. 25.871", "Ley 25.871 de Migraciones", "Ley 25.871", "statute", "2003-12-17", "2004-01-21", "", "no",
  "https://servicios.infoleg.gob.ar/infolegInternet/anexos/90000-94999/92016/norma.htm", TODAY, "Already in migration-norms.csv."),
 ("AR", "Decree 616/2010 regulating the Migration Law", "Decreto 616/2010", "Decreto 616/2010", "regulation", "2010-05-03", "", "", "no",
  "https://servicios.infoleg.gob.ar/infolegInternet/anexos/165000-169999/167004/norma.htm", TODAY, ""),
 ("AR", "Agricultural Labour Regime", "Ley 26.727 Régimen de Trabajo Agrario", "Ley 26.727", "statute", "2011-12-21", "", "", "yes",
  "https://servicios.infoleg.gob.ar/infolegInternet/anexos/190000-194999/192152/norma.htm", TODAY, "Promulgated 2011-12-27. Covers permanent, seasonal and discontinuous farm work."),
 ("AR", "Special Regime for Domestic Workers", "Ley 26.844 Régimen Especial de Contrato de Trabajo para el Personal de Casas Particulares", "Ley 26.844", "statute", "2013-03-13", "", "", "yes",
  "https://servicios.infoleg.gob.ar/infolegInternet/anexos/210000-214999/210489/norma.htm", TODAY, "Promulgated 2013-04-03."),
 ("AR", "General Law on Recognition and Protection of Refugees", "Ley 26.165", "Ley 26.165", "statute", "2006", "", "", "no",
  "https://servicios.infoleg.gob.ar/infolegInternet/anexos/120000-124999/122609/norma.htm", TODAY, ""),
 ("BR", "Migration Law", "Lei de Migração", "Lei nº 13.445", "statute", "2017-05-24", "2017-11-21", "", "no",
  "https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2017/lei/l13445.htm", TODAY, "Already in migration-norms.csv."),
 ("BR", "Decree regulating the Migration Law", "Decreto nº 9.199", "Decreto nº 9.199", "regulation", "2017-11-20", "", "", "no",
  "https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2017/decreto/d9199.htm", TODAY, "Planalto notes later changes (see Decreto nº 11.515 of 2023)."),
 ("BR", "Rural Labour Law", "Lei nº 5.889", "Lei nº 5.889", "statute", "1973-06-08", "", "", "yes",
  "https://www.planalto.gov.br/ccivil_03/leis/l5889.htm", TODAY, "Already in farmworker-norms.csv."),
 ("BR", "Refugee Law", "Lei nº 9.474", "Lei nº 9.474", "statute", "1997-07-22", "", "", "no",
  "https://www.planalto.gov.br/ccivil_03/leis/l9474.htm", TODAY, ""),
 ("BR", "Domestic Workers Law", "Lei Complementar nº 150", "LC nº 150", "statute", "2015-06-01", "", "", "yes",
  "https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp150.htm", TODAY, ""),
 ("UY", "Migration Law No. 18.250", "Ley 18.250 de Migración", "Ley 18.250", "statute", "2008", "", "", "no",
  "https://www.impo.com.uy/bases/leyes/18250-2008", TODAY, ""),
 ("UY", "Decree 394/009 regulating the Migration Law", "Decreto 394/009", "Decreto 394/009", "regulation", "2009", "", "", "no",
  "https://www.impo.com.uy/bases/decretos/394-2009", TODAY, ""),
 ("UY", "Law 18.441 on working hours of rural workers", "Ley 18.441 Jornada laboral y régimen de descansos en el sector rural", "Ley 18.441", "statute", "2008", "", "", "yes",
  "https://www.impo.com.uy/bases/leyes/18441-2008", TODAY, ""),
 ("UY", "Law 18.065 on domestic work", "Ley 18.065 Trabajo doméstico", "Ley 18.065", "statute", "2006", "", "", "yes",
  "https://www.impo.com.uy/bases/leyes/18065-2006", TODAY, ""),
 ("UY", "Law 18.076 on refugees", "Ley 18.076 Derecho al refugio y a los refugiados", "Ley 18.076", "statute", "2006", "", "", "no",
  "https://www.impo.com.uy/bases/leyes/18076-2006", TODAY, ""),
 ("CO", "Law 2136 of 2021 on the Comprehensive Migration Policy", "Ley 2136 de 2021 (Política Integral Migratoria)", "Ley 2136 de 2021", "statute", "2021-08-04", "", "", "no",
  "http://www.secretariasenado.gov.co/senado/basedoc/ley_2136_2021.html", TODAY, "Senate consolidated text."),
 ("CO", "Substantive Labour Code", "Código Sustantivo del Trabajo", "Decreto 2663 de 1950", "statute", "1950", "", "", "yes",
  "http://www.secretariasenado.gov.co/senado/basedoc/codigo_sustantivo_trabajo.html", TODAY, "Senate consolidated text."),
 ("CO", "Law 2466 of 2025 (labour reform)", "Ley 2466 de 2025", "Ley 2466 de 2025", "statute", "2025", "", "", "yes",
  "http://www.secretariasenado.gov.co/senado/basedoc/ley_2466_2025.html", TODAY, "Labour reform; check its provisions on farm work (agricultural employment contract) and domestic work."),
]
laws = [dict(zip(LAW_COLS, r)) for r in L]
write("laws-2026-12-02.csv", LAW_COLS, laws)

# laws for which no official link could be opened from here: a person should find them
TL_COLS = ["country", "title", "title_local", "number", "year", "kind", "covers_farm_or_domestic_work", "where_to_look", "note"]
TL = [
 ("PE", "Migration Law", "Decreto Legislativo 1350, Ley de Migraciones", "DL 1350", "2017", "statute", "no", "El Peruano / SPIJ (spij.minjus.gob.pe)", "gob.pe answered 'Acceso restringido' (HTTP 418) from oto's computer."),
 ("PE", "Law on the Agrarian Labour Regime", "Ley 31110, Ley del Régimen Laboral Agrario", "Ley 31110", "2020", "statute", "yes", "El Peruano / SPIJ", "Replaced Ley 27360 after the 2020 farmworker protests."),
 ("PE", "Law on the hiring of foreign workers", "Decreto Legislativo 689", "DL 689", "1991", "statute", "no", "SPIJ", ""),
 ("PE", "Domestic Workers Law", "Ley 31047, Ley de las Trabajadoras y Trabajadores del Hogar", "Ley 31047", "2020", "statute", "yes", "SPIJ", ""),
 ("CR", "General Law on Migration and Foreigners", "Ley General de Migración y Extranjería", "Ley 8764", "2009", "statute", "no", "SCIJ (sinalevi.go.cr)", "SCIJ search is a form; no stable link found from here."),
 ("CR", "Labour Code", "Código de Trabajo", "Ley 2", "1943", "statute", "yes", "SCIJ (sinalevi.go.cr)", "Check the chapter on domestic work and the seasonal coffee-harvest rules."),
 ("EC", "Organic Law on Human Mobility", "Ley Orgánica de Movilidad Humana", "R.O. Suplemento 938", "2017", "statute", "no", "Registro Oficial / Cancillería", "Several articles struck down or reformed by the Constitutional Court (see court-decisions-ec-2026-12-02.csv)."),
 ("EC", "Labour Code", "Código del Trabajo", "", "2005", "statute", "yes", "Ministerio del Trabajo", ""),
 ("PY", "Migration Law", "Ley 6984/2022 de Migraciones", "Ley 6984", "2022", "statute", "no", "BACN (bacn.gov.py)", ""),
 ("BO", "Migration Law", "Ley 370 de Migración", "Ley 370", "2013", "statute", "no", "Gaceta Oficial de Bolivia", ""),
 ("VE", "Law on Foreigners and Migration", "Ley de Extranjería y Migración", "G.O. 37.944", "2004", "statute", "no", "Gaceta Oficial / TSJ", ""),
 ("GT", "Migration Code", "Código de Migración", "Decreto 44-2016", "2016", "statute", "no", "Congreso de la República / Instituto Guatemalteco de Migración", "Main origin state for Mexico's southern farm work and Canada's agricultural stream."),
 ("HN", "Migration and Foreigners Law", "Ley de Migración y Extranjería", "Decreto 208-2003", "2003", "statute", "no", "La Gaceta / Congreso Nacional", ""),
 ("SV", "Special Law on Migration and Foreigners", "Ley Especial de Migración y de Extranjería", "Decreto Legislativo 286", "2019", "statute", "no", "Asamblea Legislativa", "asamblea.gob.sv is blocked from the cloud."),
 ("NI", "General Law on Migration and Foreigners", "Ley General de Migración y Extranjería", "Ley 761", "2011", "statute", "no", "Asamblea Nacional (legislacion.asamblea.gob.ni)", ""),
 ("PA", "Decree-Law creating the National Migration Service", "Decreto Ley 3 de 2008", "DL 3", "2008", "statute", "no", "Gaceta Oficial de Panamá", "gacetaoficial.gob.pa is blocked from the cloud."),
 ("DO", "General Migration Law", "Ley General de Migración", "Ley 285-04", "2004", "statute", "no", "Consultoría Jurídica del Poder Ejecutivo", ""),
 ("DO", "Regulations of the General Migration Law", "Reglamento de aplicación de la Ley 285-04", "Decreto 631-11", "2011", "regulation", "no", "Consultoría Jurídica del Poder Ejecutivo", ""),
 ("DO", "National Regularisation Plan for Foreigners", "Plan Nacional de Regularización de Extranjeros", "Decreto 327-13", "2013", "regulation", "yes", "Consultoría Jurídica / Ministerio de Interior y Policía", "Haitian agricultural and construction workers."),
 ("DO", "Special regime for persons born in the country (naturalisation)", "Ley 169-14", "Ley 169-14", "2014", "statute", "no", "Consultoría Jurídica del Poder Ejecutivo", "Response to Constitutional Tribunal TC/0168/13."),
 ("DO", "Labour Code", "Código de Trabajo", "Ley 16-92", "1992", "statute", "yes", "Ministerio de Trabajo", "80% nationals hiring quota (art. 135); farm workers in sugar (bateyes)."),
 ("JM", "Foreign Nationals and Commonwealth Citizens (Employment) Act", "", "", "1964", "statute", "no", "Ministry of Justice laws portal (laws.moj.gov.jm)", "Jamaica is a SAWP origin state; the Ministry of Labour runs its Overseas Employment Programme."),
 ("TT", "Immigration Act", "", "Chap. 18:01", "1969", "statute", "no", "laws.gov.tt", ""),
 ("HT", "Labour Code", "Code du travail", "", "1984", "statute", "yes", "Le Moniteur", "Haiti as origin state for the Dominican Republic and Brazil."),
]
write("laws-to-locate-2026-12-02.csv", TL_COLS, [dict(zip(TL_COLS, r)) for r in TL])

# ---------------------------------------------------------------- regional instruments
RI_COLS = ["body", "tier", "title", "title_original", "adopted", "in_force", "status_on_portal", "migration_provisions",
           "official_link", "source_tier", "checked_on", "site_status"]
RI = [
 ("Inter-American Commission on Human Rights", "R", "Resolution 4/19: Inter-American Principles on the Human Rights of All Migrants, Refugees, Stateless Persons and Victims of Human Trafficking", "Resolución 4/19", "2019-12-07", "", "listed on IACHR resolutions page",
  "Soft-law principles covering labour rights of migrants regardless of status, non-discrimination, detention as exception, access to justice.",
  "https://www.oas.org/en/iachr/decisions/pdf/resolution-4-19-en.pdf", "official (IACHR)", TODAY, "new"),
 ("Inter-American Commission on Human Rights", "R", "Resolution 2/18: Forced Migration of Venezuelans", "Resolución 2/18", "2018-03-02", "", "listed on IACHR resolutions page",
  "Calls on states to regularise, admit and protect Venezuelans, including labour market access.",
  "https://www.oas.org/en/iachr/decisions/pdf/resolution-2-18-en.pdf", "official (IACHR)", TODAY, "new"),
 ("Inter-American Commission on Human Rights", "R", "Resolution 2/21: Protection of Haitians in Human Mobility: Inter-American Solidarity", "Resolución 2/21", "2021", "", "listed on IACHR resolutions page",
  "Protection, regularisation and non-return for Haitians on the move.",
  "https://www.oas.org/en/iachr/decisions/pdf/2021/res-2-21-en.pdf", "official (IACHR)", TODAY, "new"),
 ("Inter-American Commission on Human Rights", "R", "Resolution 2/24 on Human Mobility Induced by Climate Change", "Resolución 2/24", "2024", "", "listed on IACHR resolutions page",
  "Standards on climate-induced displacement and migration.",
  "https://www.oas.org/en/iachr/decisions/pdf/2024/resolution_climate_change.pdf", "official (IACHR)", TODAY, "new"),
 ("Inter-American Commission on Human Rights", "R", "Resolution 3/08: Human Rights of Migrants, International Standards and the Return Directive", "Resolución 3/08", "2008", "", "listed on IACHR resolutions page",
  "Detention and return standards for migrants.",
  "https://www.oas.org/resoluciones/resolution.03.08.eng.pdf", "official (IACHR)", TODAY, "new"),
 ("Inter-American Commission on Human Rights", "R", "Human Mobility: Inter-American Standards (thematic report)", "Movilidad Humana: Estándares Interamericanos", "2015-12-31", "", "",
  "Compilation of Inter-American standards on migrants, refugees and other persons in human mobility.",
  "https://www.oas.org/en/iachr/reports/pdfs/HumanMobility.pdf", "official (IACHR)", "", "new"),
 ("MERCOSUR", "R", "Multilateral Agreement on Social Security of MERCOSUR (CMC Decision 19/97)", "Acuerdo Multilateral de Seguridad Social del MERCOSUR", "1997-12-15", "2005-06-01", "",
  "Totalisation of contribution periods and equal treatment for workers moving between member states.",
  "https://normas.mercosur.int/", "official (MERCOSUR norms database)", "", "new"),
 ("MERCOSUR", "R", "MERCOSUR Socio-Labour Declaration (2015 revision)", "Declaración Sociolaboral del MERCOSUR", "2015-07-17", "", "",
  "Rights of migrant and frontier workers to equal treatment and labour protection (arts. on migrant and border workers).",
  "https://normas.mercosur.int/", "official (MERCOSUR norms database)", "", "new"),
 ("MERCOSUR", "R", "Action Plan for the MERCOSUR Citizenship Statute (CMC Decision 64/10)", "Estatuto de la Ciudadanía del MERCOSUR: Plan de Acción", "2010-12-16", "", "",
  "Free movement, equal civil, social, cultural and economic rights, labour and social security for nationals of member states.",
  "https://normas.mercosur.int/", "official (MERCOSUR norms database)", "", "new"),
 ("Andean Community", "R", "Decision 503: Recognition of national identity documents", "Decisión 503: Reconocimiento de documentos nacionales de identificación", "2001-06-22", "", "",
  "Andean nationals may travel within the subregion with national ID cards.",
  "https://www.comunidadandina.org/normativa-andina/decisiones/1/?q=503", "official (CAN normative portal)", "", "new"),
 ("CARICOM", "R", "Revised Treaty of Chaguaramas (Chapter Three, free movement of skilled community nationals, arts. 45-46)", "", "2001-07-05", "", "",
  "Free movement of skilled nationals and of services, right of establishment.",
  "https://caricom.org/documents/4906-revised_treaty-text.pdf", "official (CARICOM Secretariat)", "", "new"),
 ("Organization of American States", "R", "Inter-American Convention against Racism, Racial Discrimination and Related Forms of Intolerance (A-68)", "Convención Interamericana contra el Racismo, la Discriminación Racial y Formas Conexas de Intolerancia", "2013-06-05", "2017-11-11", "",
  "Covers discrimination against migrants, refugees and displaced persons.",
  "https://www.oas.org/en/sla/dil/inter_american_treaties_A-68_racism.asp", "official (OAS Department of International Law)", "", "new"),
]
write("regional-instruments-2026-12-02.csv", RI_COLS, [dict(zip(RI_COLS, r)) for r in RI])
