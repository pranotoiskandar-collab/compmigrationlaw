"""Vietnamese laws from the National Database of Legal Documents (vbpl.vn, Ministry of Justice), 3 December 2026.

Usage: python3 build/merge-incoming/laws_vn_vbpl_2026_12_03.py SITE
Writes data/countries-of-origin/incoming/laws-vn-vbpl-2026-12-03.csv (the rows below), then publishes them as
unverified rows to site/countries-of-origin/oc-data.js and data/countries-of-origin/laws-policies.csv. Two rows on the
site that pointed at the vbpl.vn front page now link to the document. vbpl.vn detail pages open by document id
(/van-ban/chi-tiet/<slug>--<id>); the slug is made from the Vietnamese title. Idempotent.
"""
import csv, json, re, sys, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SITE = Path(sys.argv[1])
DATE = "2026-12-03"
J = lambda v: json.dumps(v, ensure_ascii=False)


def vslug(s):
    s = s.replace("đ", "d").replace("Đ", "D")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", s)).strip("-")


def link(title_vi, doc_id):
    return f"https://vbpl.vn/van-ban/chi-tiet/{vslug(title_vi)[:120]}--{doc_id}"


# (title, Vietnamese title, vbpl id, year, amended, type, topic)
NEW = [
    ("Law on Exit and Entry of Vietnamese Citizens (No. 49/2019/QH14)", "Luật Xuất cảnh, nhập cảnh của công dân Việt Nam số 49/2019/QH14", "139880", "2019", "2023 (No. 23/2023/QH15)", "statute", "Exit and entry of citizens, passports, exit bans"),
    ("Law on Vietnamese Nationality (No. 24/2008/QH12)", "Luật Quốc tịch Việt Nam số 24/2008/QH12", "12331", "2008", "2014 (No. 56/2014/QH13); 2025 (No. 79/2025/QH15)", "statute", "Nationality, including Vietnamese people living abroad and stateless persons"),
    ("Law amending the Law on Vietnamese Nationality (No. 56/2014/QH13)", "Luật Sửa đổi, bổ sung một số điều của Luật Quốc tịch Việt Nam số 56/2014/QH13", "36891", "2014", "", "statute", "Nationality"),
    ("Law amending the Law on Vietnamese Nationality (No. 79/2025/QH15)", "Luật Sửa đổi, bổ sung một số điều của Luật Quốc tịch Việt Nam số 79/2025/QH15", "179405", "2025", "", "statute", "Nationality, including restoration of nationality for people abroad"),
    ("Penal Code (No. 100/2015/QH13)", "Bộ luật Hình sự số 100/2015/QH13", "96122", "2015", "2017 (No. 12/2017/QH14)", "statute", "Trafficking in persons (Arts. 150-151); illegal exit and entry, and organising or brokering illegal emigration or stay abroad (Arts. 347-349)"),
    ("Law amending the Penal Code (No. 12/2017/QH14)", "Luật Sửa đổi, bổ sung một số điều của Bộ luật Hình sự số 100/2015/QH13 số 12/2017/QH14", "122826", "2017", "", "statute", "Criminal law"),
    ("Decision 34/2025/QD-TTg on the Overseas Employment Support Fund", "Quyết định số 34/2025/QĐ-TTg về Quỹ Hỗ trợ việc làm ngoài nước", "187115", "2025", "", "regulation", "Contributions and benefits; replaces Decision 40/2021/QD-TTg"),
    ("Decree 282/2025/ND-CP on administrative sanctions for security, order and social safety", "Nghị định số 282/2025/NĐ-CP Quy định xử phạt vi phạm hành chính trong lĩnh vực an ninh, trật tự, an toàn xã hội", "185254", "2025", "", "regulation", "Fines, including for exit, entry and residence violations; replaces Decree 144/2021/ND-CP"),
    ("Law on Social Insurance (No. 41/2024/QH15)", "Luật Bảo hiểm xã hội số 41/2024/QH15", "175027", "2024", "", "statute", "Social security, including workers abroad and foreign workers"),
    ("Law on Employment (No. 74/2025/QH15)", "Luật Việc làm số 74/2025/QH15", "179273", "2025", "", "statute", "Employment services and unemployment insurance"),
    ("Law on Residence (No. 68/2020/QH14)", "Luật Cư trú số 68/2020/QH14", "146648", "2020", "", "statute", "Residence registration, including internal migrants"),
    ("Law amending the Law on Overseas Representative Missions (No. 8/2026/QH16)", "Luật sửa đổi, bổ sung một số điều của Luật Cơ quan đại diện nước Cộng hòa xã hội chủ nghĩa Việt Nam ở nước ngoài số 8/2026/QH16", "f6e54110-4b5c-11f1-8c06-b5d7fb756254", "2026", "", "statute", "Embassies and consulates, protection of citizens abroad"),
]
UPGRADE = {"Circular 21/2021/TT-BLDTBXH detailing the Law": ("Thông tư số 21/2021/TT-BLĐTBXH Quy định chi tiết và hướng dẫn thi hành một số điều của Luật Người lao động Việt Nam đi làm việc ở nước ngoài theo hợp đồng", "162453"),
           "Decision 40/2021/QD-TTg on the Overseas Employment Support Fund": ("Quyết định số 40/2021/QĐ-TTg về Quỹ Hỗ trợ việc làm ngoài nước", "162454")}

# incoming record (same columns as the other incoming law files)
inc = ROOT / "data/countries-of-origin/incoming/laws-vn-vbpl-2026-12-03.csv"
cols = ["country", "regional_body", "title", "title_original", "number", "type", "topic", "adopted", "in_force", "amended",
        "covers_farm_or_domestic_work", "official_link", "source_tier", "site_status", "checked_on", "note"]
with open(inc, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, cols); w.writeheader()
    for t, vi, i, y, am, ty, tp in NEW:
        w.writerow(dict(country="VN", title=t, title_original=vi, type=ty, topic=tp, adopted=y, amended=am, official_link=link(vi, i),
                        source_tier="official (National Database of Legal Documents, Ministry of Justice)", site_status="new", checked_on=DATE,
                        note="Found on vbpl.vn on 2026-12-03 in IMR's Chrome; title and number as listed there. English title is IMR's working translation."))
    for t, (vi, i) in UPGRADE.items():
        w.writerow(dict(country="VN", title=t, title_original=vi, type="regulation", official_link=link(vi, i),
                        source_tier="official (National Database of Legal Documents, Ministry of Justice)", site_status="ON SITE (link upgrade)",
                        checked_on=DATE, note="Replaces the vbpl.vn front-page link. vbpl.vn lists Decision 40/2021 as no longer in force." if "40/2021" in t else "Replaces the vbpl.vn front-page link."))

# publish
p = SITE / "countries-of-origin/oc-data.js"; js = p.read_text(encoding="utf-8")
L = js.split("\n")
for t, (vi, i) in UPGRADE.items():
    for k, ln in enumerate(L):
        if ln.lstrip().startswith('{s:"VN"') and f"title:{J(t)}" in ln:
            L[k] = re.sub(r'url:"[^"]*", link:"[^"]*"', f'url:{J(link(vi, i))}, link:"text"', ln)
a = next(k for k, ln in enumerate(L) if ln.strip() == "laws: [")
b = next(k for k in range(a, len(L)) if L[k].strip() in ("],", "]"))
last = max(k for k in range(a, b) if L[k].lstrip().startswith('{s:"VN"'))
new_lines = []
for t, vi, i, y, am, ty, tp in NEW:
    if f"title:{J(t)}" in js:
        continue
    new_lines.append("    {" + ", ".join(f"{k}:{J(v)}" for k, v in dict(s="VN", title=t, orig=vi, year=y, amended=am, type=ty,
                     topic=f"{tp} (added {DATE}, unverified)", url=link(vi, i)).items()) + ', link:"text"},')
L[last + 1:last + 1] = [x if L[last].rstrip().endswith(",") else x for x in new_lines]
if new_lines and not L[last].rstrip().endswith(","):
    L[last] += ","; L[last + len(new_lines)] = L[last + len(new_lines)].rstrip(",")
p.write_text("\n".join(L), encoding="utf-8")

OCP = ROOT / "data/countries-of-origin/laws-policies.csv"
R = list(csv.DictReader(open(OCP, encoding="utf-8-sig"))); fields = list(R[0].keys())
used = {r["id"] for r in R}; have = {(r["s"], r["title"]) for r in R}
for r in R:
    if r["s"] == "VN" and r["title"] in UPGRADE:
        vi, i = UPGRADE[r["title"]]; r["url"], r["link"], r["last_checked"] = link(vi, i), "text", DATE
for t, vi, i, y, am, ty, tp in NEW:
    if ("VN", t) in have:
        continue
    rid = f"vn-{y}-{vslug(t)}"[:48]
    while rid in used:
        rid = rid[:45] + "-2"
    used.add(rid)
    R.append(dict(id=rid, s="VN", title=t, orig=vi, year=y, amended=am, type=ty, topic=f"{tp} (added {DATE}, unverified)",
                  url=link(vi, i), link="text", last_checked=DATE))
eol = "\r\n" if b"\r\n" in OCP.read_bytes()[:4000] else "\n"
with open(OCP, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fields, lineterminator=eol); w.writeheader(); w.writerows(R)
print("added", len(new_lines), "| upgraded", len(UPGRADE))
