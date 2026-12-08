"""Rules for the 8 December 2026 machine-coding pass (sector, issues, situations).

Every rule reads only text already in the record: name, court, citation, the English summary and the
existing codes. Nothing here has been checked against a judgment. Used by fill_gaps_2026_12_08.py.
"""
import re

def R(p):
    return re.compile(p, re.I)

# ---------- sector (free text in the codebook; values reuse the ones already in the data) ----------
SECTOR_RULES = [
    ("seafarers", R(r"seafar|seam[ae]n\b|\bcrew\b|crewing|ship ?management|maritime|shipping|\bvessel|\bM/V\b|\bM/T\b|marine services|"
                    r"\bon board\b|POEA[- ]SEC|船員|海員|선원|anak buah kapal|pelaut|awak kapal")),
    ("fishing", R(r"\bfisher|fishing|fishermen|trawler|漁工|漁船|漁業|어선|어업|선원법.*어|nelayan|perikanan|ABK")),
    ("domestic work", R(r"domestic (worker|helper|work|servant|employee)|\bmaid\b|housemaid|household (worker|helper|service)|"
                        r"\bFDH\b|\bFDW\b|home caregiver|家庭看護|家庭幫傭|家事|外籍看護|看護工|幫傭|가사(근로|노동|도우미)|"
                        r"pekerja rumah tangga|pembantu rumah|\bPRT\b|amah|khadim|عاملة منزل|خادم")),
    ("care work", R(r"care ?worker|caregiver|nursing home|aged care|介護|요양보호|elderly care")),
    ("health", R(r"\bnurse|\bnursing\b|physician|\bdoctor\b|hospital staff|health (care )?worker|看護師|護理師|간호")),
    ("agriculture", R(r"\bfarm|agricultur|plantation|seasonal (agricultural )?worker|harvest|orchard|livestock|cattle|"
                      r"農業|農場|농업|농장|perkebunan|pertanian|ladang|estate worker")),
    ("construction", R(r"construction|building site|scaffold|營造|建設業|建築工|건설|konstruksi|pembinaan")),
    ("manufacturing", R(r"factory|manufactur|garment|製造|工廠|공장|제조|pabrik|kilang")),
    ("hospitality", R(r"\bhotel|restaurant|catering|餐廳|飲食店|식당|restoran")),
    ("entertainment", R(r"entertainer|\bdancer|artiste|興行|연예")),
    ("mining", R(r"\bmine\b|mining|quarr")),
    ("sex work (forced)", R(r"prostitut|sexual exploitation|commercial sex|brothel")),
]
REFUGEE = R(r"refugee|asylum|non-?refoulement|torture claim|protection visa|難民|난민|庇護|pengungsi|لاجئ")
REFUGEE_ISSUES = {"asylum", "nonrefoulement"}
TITP = R(r"技能実習|technical intern")
WORK = R(r"foreign worker|migrant worker|overseas worker|\bworkers?\b|employ|labou?r|wage|salary|overtime|severance|work injury|work pass|work permit|"
         r"就業服務法|勞動|勞工|労働|근로|노동|ketenagakerjaan|pekerja|buruh|عمال|عامل")
WORK_ISSUES = {"wages", "dismissal", "contract", "injury", "work permission", "recruitment", "fees", "forced", "union", "hours"}
LAND_OWN = R(r"agricultural (and (similar|desert) )?land|desert land|land ownership|own(ing)? land")
PH_LAND = R(r"overseas (filipino )?worker|\bOFW\b|land-based|POEA|recruitment agency|placement agency")


def sector(text, issues, cc, branch=""):
    text = LAND_OWN.sub(" ", text)
    found = [name for name, rx in SECTOR_RULES if rx.search(text)]
    if "seafarers" in found and "fishing" in found:
        found.remove("seafarers")
        found[found.index("fishing")] = "fishing and shipping"
    if "care work" in found and "domestic work" in found:
        found.remove("care work")
    if "health" in found and "care work" in found:
        found.remove("health")
    if found:
        return found[0] if len(found) == 1 else (" and ".join(found) if len(found) == 2 else ", ".join(found))
    if TITP.search(text):
        return "technical intern training (sector not specified)"
    if REFUGEE_ISSUES & set(issues) or REFUGEE.search(text):
        return "asylum seekers and refugees"
    if cc == "PH" and PH_LAND.search(text):
        return "land-based"
    if WORK.search(text) or WORK_ISSUES & set(issues):
        # constitutional review of a rule that covers every migrant worker: the value already used for such cases
        return "all sectors" if branch == "constitutional" else "work, sector not specified"
    return "not specified"


# ---------- issues (codes already in the data) ----------
ISSUE_RULES = [
    ("trafficking", R(r"traffick|人口販運|人身売買|인신매매|perdagangan orang|TPPO|ATIPSOM|\bATIP\b|اتجار")),
    ("recruitment", R(r"recruit|placement agenc|employment agenc|仲介|人力仲介|職業紹介|직업소개|penempatan|P3MI|PJTKI|manpower agenc")),
    ("fees", R(r"placement fee|recruitment fee|excessive fee|overcharg|仲介費|手續費|biaya penempatan")),
    ("asylum", REFUGEE),
    ("nonrefoulement", R(r"non-?refoulement|torture claim|refoul|送還禁止|強制送還.*迫害")),
    ("nationality", R(r"citizenship|nationality|naturali[sz]|stateless|國籍|国籍|국적|kewarganegaraan|جنسية")),
    ("expulsion", R(r"deport|removal order|\bremov(al|ed) from|expul|強制出境|驅逐出國|退去強制|강제퇴거|출국명령|deportasi|ترحيل|إبعاد")),
    ("detention", R(r"detention|detained|detainee|habeas|收容|収容|보호(명령|조치)|penahanan|immigration depot")),
    ("residence", R(r"residence|resident permit|visa\b|visas\b|entry permit|stay permit|right of abode|居留|在留|체류|izin tinggal|ITAS|ITAP|إقامة")),
    ("work permission", R(r"work permit|employment pass|work pass|employment permit|Employment Service Act|就業服務法|就業許可|聘僱許可|"
                          r"고용허가|외국인근로자의 고용|izin kerja|RPTKA|IMTA|labour market regulatory|LMRA|عمل.*تصريح")),
    ("injury", R(r"injur|accident|occupational disease|work-related (illness|death)|disability benefit|death benefit|"
                 r"職災|職業災害|労災|산재|산업재해|kecelakaan kerja|workmen'?s compensation|employees'? compensation")),
    ("wages", R(r"wage|salary|salaries|unpaid pay|overtime|money claim|back ?pay|工資|賃金|임금|퇴직금|gaji|upah|أجور|رواتب")),
    ("dismissal", R(r"dismiss(al|ed) (of|from|without)|illegal(ly)? dismiss|unfair dismiss|wrongful dismiss|terminat(ion|ed) of (employment|contract)|"
                    r"解僱|解雇|해고|pemutusan hubungan kerja|\bPHK\b")),
    ("contract", R(r"contract of employment|employment contract|standard employment contract|breach of contract|勞動契約|労働契約|근로계약|perjanjian kerja")),
    ("forced", R(r"forced labou?r|bonded|debt bondage|servitude|slavery|強制勞動|強制労働|강제노동|kerja paksa")),
    ("abuse", R(r"\babuse|assault|maltreat|rape|sexual (assault|harass)|虐待|폭행|penganiayaan")),
    ("criminal", R(r"\bcriminal|convict|accused|prosecut|offen[cs]e|sentence|\bPeople (of the Philippines )?v\.|Public Prosecutor v|"
                   r"刑事|형사|pidana|terdakwa|جزائي|جنائي")),
    ("family", R(r"family reunion|family reunification|spouse|marriage|children of|家族|配偶|결혼|keluarga")),
    ("welfare", R(r"social security|social insurance|pension|welfare|health insurance|社會保險|勞保|健保|年金|사회보험|BPJS|jaminan sosial")),
    ("equality", R(r"discriminat|equal treatment|equality|差別|차별|diskriminasi")),
    ("exit", R(r"passport|exit permit|travel ban|leave the country|出國|出境禁止|paspor|exit visa")),
    ("repatriation", R(r"repatriat|return to (his|her|their) country|送還|송환|pemulangan")),
]

# Fallback: the issue that goes with a situation most often in the data so far.
SIT_TO_ISSUE = {"wages": ["wages"], "dismissed": ["dismissal"], "fees": ["recruitment"], "forced": ["trafficking"],
                "injury": ["injury"], "arrest": ["detention"], "residence": ["residence"], "employer": ["contract"],
                "passport": ["exit"], "discrimination": ["equality"], "welfare": ["welfare"], "health": ["health"],
                "coverage": ["coverage"], "housing": ["housing"], "union": ["union"]}


def issues(text, situations):
    found = [code for code, rx in ISSUE_RULES if rx.search(text)]
    # a non-refoulement claim is an asylum-type claim in this data
    if "nonrefoulement" in found and "asylum" not in found:
        found.append("asylum")
    if not found:
        for s in situations:
            for c in SIT_TO_ISSUE.get(s, []):
                if c not in found:
                    found.append(c)
    return found[:4]


# ---------- situations (the 15 visitor-facing codes) ----------
ISSUE_TO_SIT = [("trafficking", "forced"), ("forced", "forced"), ("abuse", "injury"), ("injury", "injury"),
                ("recruitment", "fees"), ("fees", "fees"), ("wages", "wages"), ("dismissal", "dismissed"),
                ("detention", "arrest"), ("criminal", "arrest"), ("expulsion", "residence"), ("asylum", "residence"),
                ("nonrefoulement", "residence"), ("nationality", "residence"), ("residence", "residence"),
                ("work permission", "residence"), ("status", "residence"), ("family", "residence"),
                ("exit", "passport"), ("repatriation", "employer"), ("access", "employer"), ("contract", "employer"),
                ("equality", "discrimination"), ("discrimination", "discrimination"), ("welfare", "welfare"),
                ("coverage", "coverage"), ("health", "health"), ("housing", "housing"), ("union", "union"),
                ("disability", "welfare")]


def situations(issue_list):
    out = []
    for code, sit in ISSUE_TO_SIT:
        if code in issue_list and sit not in out:
            out.append(sit)
    return out[:3]
