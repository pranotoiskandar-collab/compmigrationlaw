"""Rights discourse word lists, version rights-v1.2 (31 Dec 2026; v1.1 + MASK_FOR_HR at the end).
v1.0 was fixed before any result was seen (copy kept: lexicon_v1_0_as_first_written.py). v1.1 makes three precision
fixes found by reading matched passages, before comparing with outcomes again: (1) Chinese 人權 no longer matches
他人權益 ("others' rights and interests"); (2) Arabic boilerplate "كلية الحقوق" (Faculty of Law, on every Legiliban
page) and الحقوقية ("civil", as in civil courts) are removed before matching; (3) Turkish operative marker
"Açıklanan gerekçelerle" added.

Machine-made text features (Codebook 3.6), not codes. Each pattern is a regular expression, case-insensitive.
Groups:
  HR    human rights, named as such
  FUND  fundamental / constitutional / basic rights
  ANY   any 'right(s)' noun use (broad; ambiguous in several languages, see notes)
  STD_GLOBAL   UN and ILO instruments and bodies, universal declarations, refugee convention, non-refoulement
  STD_REGIONAL regional human rights systems (European, Inter-American, African, ASEAN, Arab)
  STD_GENERIC  'international law', 'international convention/treaty' without a name
Ambiguities handled: Arabic haqq (also truth/law/claim, 'bi-haqq' = against): only plural huquq or 'al-haqq fi'.
Spanish derecho / French droit / Portuguese direito also mean 'law': only plural or 'right to'. Turkish
'hakkinda' (= about) and 'hakim' (judge) excluded. Indonesian 'hak' kept as word.
"""
L = {
 "HR": [
  r"\bhuman rights?\b", r"(?<!他)人權", r"人権", r"인권", r"حقوق\s+(ال)?[إا]نسان", r"insan\s+hak",
  r"hak\s+asasi", r"זכויות\s+ה?אדם", r"derechos\s+humanos", r"droits\s+de\s+l['’]homme", r"droits\s+humains",
  r"direitos\s+humanos",
 ],
 "FUND": [
  r"\bfundamental (human )?rights?\b", r"\bconstitutional(ly)? (protected )?rights?\b", r"\bbill of rights\b",
  r"\bbasic (human )?rights?\b", r"基本權", r"基本人權", r"憲法所?保障", r"基本的人権", r"憲法上の権利", r"기본권",
  r"الحقوق\s+(الدستورية|الأساسية)", r"حق\s+دستوري", r"كفله?ا?\s+الدستور", r"temel\s+hak", r"anayasal\s+hak",
  r"hak\s+ve\s+özgürlük", r"hak\s+konstitusional", r"זכות\s+(חוקתית|יסוד)", r"חוק[- ]יסוד", r"derechos?\s+fundamental",
  r"droits?\s+fondamenta", r"direitos?\s+fundamenta",
 ],
 "ANY": [
  r"\brights\b", r"\bright (to|of)\b", r"權利", r"權益", r"権利", r"권리", r"حقوق", r"الحق\s+في", r"حقه\s+في",
  r"(?<![a-zçğıöşü])hak(kı|kını|kının|ları|larını|larının|lar)?(?![a-zçğıöşü])", r"\bhak(-hak)?\b",
  r"זכו(ת|יות)", r"derechos\b", r"derecho\s+(a|al)\b", r"droits\b", r"droit\s+(à|au|aux)\b", r"direitos\b", r"direito\s+(a|ao|à)\b",
 ],
 "STD_GLOBAL": [
  r"\bILO\b", r"International Labou?r Organi[sz]ation", r"\bICCPR\b", r"\bICESCR\b", r"International Covenant",
  r"Universal Declaration", r"\bCEDAW\b", r"Rights of the Child", r"\bCRC\b", r"Refugee Convention",
  r"Convention relating to the Status of Refugees", r"non-?refoulement", r"Convention against Torture", r"\bUNCAT\b",
  r"Migrant Workers Convention", r"\bICRMW\b", r"Palermo", r"Trafficking Protocol", r"United Nations Convention",
  r"\bUN Human Rights Committee\b", r"Human Rights Committee", r"Convention No\.? ?\d+", r"\bC ?189\b",
  r"公民與政治權利國際公約", r"經濟社會文化權利國際公約", r"兩公約", r"國際勞工組織", r"消除對婦女一切形式歧視公約",
  r"兒童權利公約", r"世界人權宣言", r"禁止酷刑", r"難民地位", r"不遣返", r"聯合國",
  r"市民的及び政治的権利に関する国際規約", r"自由権規約", r"社会権規約", r"国際人権規約", r"難民条約", r"拷問等禁止条約",
  r"児童の権利に関する条約", r"子どもの権利条約", r"国際労働機関", r"国際連合",
  r"자유권규약", r"시민적 및 정치적 권리에 관한 국제규약", r"국제노동기구", r"난민협약",
  r"العهد\s+الدولي", r"الإعلان\s+العالمي", r"منظمة\s+العمل\s+الدولية", r"الأمم\s+المتحدة", r"اتفاقية\s+مناهضة\s+التعذيب",
  r"اتفاقية\s+حقوق\s+الطفل", r"اتفاقية\s+القضاء\s+على\s+جميع\s+أشكال",
  r"Birleşmiş\s+Milletler", r"Uluslararası\s+Çalışma\s+Örgütü", r"Medeni\s+ve\s+Siyasi\s+Haklar", r"geri\s+göndermeme",
  r"Mültecilerin\s+Hukuki\s+Durumuna", r"Çocuk\s+Haklar[ıi]na\s+Dair",
  r"Deklarasi\s+Universal", r"Kovenan\s+Internasional", r"Konvensi\s+ILO", r"Perserikatan\s+Bangsa",
  r"אמנת\s+הפליטים", r"האמנה\s+בדבר\s+מעמדם\s+של\s+פליטים", r"האו\"ם", r"ארגון\s+העבודה\s+הבינלאומי",
  r"Pacto\s+Internacional", r"Declaración\s+Universal", r"\bOIT\b", r"Naciones\s+Unidas", r"Pacte\s+international",
  r"Déclaration\s+universelle", r"Nations\s+Unies", r"Declaração\s+Universal", r"Nações\s+Unidas",
 ],
 "STD_REGIONAL": [
  r"European Convention", r"\bECHR\b", r"European Court of Human Rights", r"\bECtHR\b", r"American Convention",
  r"Inter-American", r"African Charter", r"African Commission", r"ASEAN Human Rights", r"Arab Charter",
  r"歐洲人權公約", r"欧州人権条約", r"الميثاق\s+العربي", r"الميثاق\s+الأفريقي",
  r"Avrupa\s+İnsan\s+Hakları\s+(Sözleşmesi|Mahkemesi)", r"\bAİHS\b", r"\bAİHM\b", r"\bSözleşme'?n?in\s+\d+",
  r"Convención\s+Americana", r"Corte\s+Interamericana", r"Comisión\s+Interamericana", r"control\s+de\s+convencionalidad",
  r"Convention\s+européenne", r"Cour\s+européenne", r"Convenção\s+Americana", r"Charte\s+africaine",
 ],
 "STD_GENERIC": [
  r"\binternational law\b", r"\bcustomary international\b", r"\binternational (convention|covenant|treaty|treaties|instruments?|obligations?|standards?)\b",
  r"國際法", r"國際公約", r"国際法", r"国際条約", r"국제법", r"국제조약", r"القانون\s+الدولي", r"(الاتفاقيات|المواثيق|المعاهدات)\s+الدولية",
  r"اتفاقية\s+دولية", r"uluslararası\s+(hukuk|sözleşme|antlaşma)", r"hukum\s+internasional", r"konvensi\s+internasional",
  r"המשפט\s+הבינלאומי", r"derecho\s+internacional", r"tratados?\s+internacional", r"droit\s+international",
  r"direito\s+internacional", r"tratados?\s+internaciona",
 ],
}
# Operative-part markers (Codebook 2.2, 3.6 rule 4): text from the marker to the end is removed,
# except for 主文 in Chinese/Japanese/Korean judgments, where the operative block comes first and runs to the reasons.
TAIL = [r"\bWHEREFORE\b", r"\bSO ORDERED\b", r"\bFor (all )?(these|the foregoing) reasons\b", r"فلهذه\s+الأسباب", r"لهذه\s+الأسباب",
        r"\bHÜKÜM\s*:", r"Açıklanan\s+(nedenlerle|gerekçelerle)", r"\bRESUELVE\b", r"\bFALLA\b", r"PAR CES MOTIFS", r"MENGADILI", r"\bAMAR PUTUSAN\b"]
HEAD = [(r"主\s*文", r"(事\s*實\s*及\s*理\s*由|理\s*由|事\s*實|事実及び理由)"), (r"주\s*문", r"이\s*유")]

# Removed from the text before matching (boilerplate or a non-rights sense of the same word).
STRIP = [r"كلية\s+الحقوق", r"ال?حقوقي(ة|ين)?"]

# rights-v1.2 (31 Dec 2026): names of treaties, courts and bodies that contain the words "human rights" are
# masked before HR is counted, so a judgment that only cites, say, the European Convention on Human Rights is not
# counted as human-rights talk (it still counts as citing international law). National bodies (Commission on
# Human Rights, Ministry of Law and Human Rights) are masked too. Other features are counted on the unmasked text.
MASK_FOR_HR = [
 r"European\s+(Convention|Court|Commission)\s+(on|of|for\s+the\s+Protection\s+of)\s+Human\s+Rights(\s+and\s+Fundamental\s+Freedoms)?",
 r"Universal\s+Declaration\s+of\s+Human\s+Rights", r"Inter-American\s+(Court|Commission)\s+(on|of)\s+Human\s+Rights",
 r"American\s+Convention\s+on\s+Human\s+Rights", r"African\s+(Charter|Court|Commission)\s+on\s+Human\s+and\s+Peoples['’]?\s+Rights",
 r"Human\s+Rights\s+(Committee|Council|Watch|Commission)", r"(High\s+Commissioner|Commission|Council|Ministry\s+of\s+Law\s+and)\s+(for|on|of)?\s*Human\s+Rights",
 r"Arab\s+Charter\s+on\s+Human\s+Rights", r"ASEAN\s+(Intergovernmental\s+Commission\s+on\s+)?Human\s+Rights(\s+Declaration)?",
 r"Avrupa\s+İnsan\s+Hakları\s+(Sözleşmesi|Mahkemesi|Komisyonu)\w*", r"İnsan\s+Hakları\s+Evrensel\s+Beyannamesi\w*",
 r"(BM\s+)?İnsan\s+Hakları\s+(Komitesi|Konseyi)\w*", r"Türkiye\s+İnsan\s+Hakları\s+ve\s+Eşitlik\s+Kurumu\w*",
 r"世界人權宣言", r"歐洲人權(公約|法院)", r"國家人權委員會", r"世界人権宣言", r"欧州人権(条約|裁判所)", r"国家人権委員会", r"국가인권위원회",
 r"الإعلان\s+العالمي\s+لحقوق\s+(ال)?[إا]نسان", r"(المحكمة|الاتفاقية)\s+الأوروبية\s+لحقوق\s+(ال)?[إا]نسان", r"الميثاق\s+العربي\s+لحقوق\s+(ال)?[إا]نسان",
 r"(مجلس|لجنة|المجلس\s+القومي\s+ل|المفوضية\s+السامية\s+ل)\s*حقوق\s+(ال)?[إا]نسان",
 r"Deklarasi\s+Universal\s+Hak(-hak)?\s+Asasi\s+Manusia", r"Komisi\s+Nasional\s+Hak\s+Asasi\s+Manusia", r"Kementerian\s+Hukum\s+dan\s+Hak\s+Asasi\s+Manusia",
 r"Convención\s+Americana\s+sobre\s+Derechos\s+Humanos", r"(Corte|Comisión)\s+Interamericana\s+de\s+Derechos\s+Humanos", r"Declaración\s+Universal\s+de\s+(los\s+)?Derechos\s+Humanos",
 r"Convention\s+européenne\s+des\s+droits\s+de\s+l['’]homme", r"Cour\s+européenne\s+des\s+droits\s+de\s+l['’]homme", r"Déclaration\s+universelle\s+des\s+droits\s+de\s+l['’]homme",
 r"Declaração\s+Universal\s+dos\s+Direitos\s+Humanos", r"(Corte|Comissão)\s+Interamericana\s+de\s+Direitos\s+Humanos",
]
