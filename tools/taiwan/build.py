"""Build the IMR Taiwan pages (taiwan.theimr.org) into site/tw/.

PRIVATE DRAFT. The pages are built only on Netlify deploy previews and branch deploys, and
locally; a production deploy of theimr.org skips them until PUBLIC is set to True (oto,
6 December 2026: "make it unavailable for public for now"). Every page also carries noindex.

Runs last in the Netlify build, just before Pagefind (see netlify.toml), so no other publish
step changes these pages, and Pagefind leaves them out of site search.

Words: tools/taiwan/content.py. Data: data/court-decisions/decisions.csv,
data/east-asia/codings.csv and domestic-laws.csv, data/southeast-asia/codings.csv,
data/domestic-workers/codings.csv.

Usage: python3 tools/taiwan/build.py [SITE_DIR]
"""
import csv
import html
import json
import os
import pathlib
import posixpath
import re
import shutil
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import content as C  # noqa: E402

PUBLIC = False  # set True only when oto approves the launch

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
SITE = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "site"
OUT = SITE / "tw"
DATA = ROOT / "data"
MAIN = "https://theimr.org"
L = C.LANGS


def esc(s):
    return html.escape(s or "", quote=True)


def t(d, lang):
    return d[lang] if isinstance(d, dict) else d


# ---------------------------------------------------------------- data
def load_cases():
    rows = [r for r in csv.DictReader(open(DATA / "court-decisions/decisions.csv", encoding="utf-8")) if r["country"] == "TW"]
    for r in rows:
        txt = (r.get("plain_en") or "").strip()
        r["ai"] = txt.startswith("AI first pass")
        r["plain"] = re.sub(r"^AI first pass, not yet checked by a person\.\s*", "", txt)
        r["issue1"] = (r.get("issues") or "").split(";")[0].strip() or "other"
        r["url"] = (r.get("sources") or "").split(" ")[0].split(";")[0]
    rank = {"apex": 0, "appeal": 1, "first": 2}
    rows.sort(key=lambda r: (r["status"] != "S", rank.get(r["level"], 3), -(int(r["date"][:4]) if r["date"][:4].isdigit() else 0)))
    return rows


def load_laws():
    rows = [r for r in csv.DictReader(open(DATA / "east-asia/domestic-laws.csv", encoding="utf-8")) if r["s"] == "TW"]
    rows.sort(key=lambda r: (r.get("type", ""), r.get("title", "")))
    return rows


def load_codings():
    """Groups for the compare tool. Two schemes: sector (10 features) and domestic workers (17)."""
    sector = {}
    for f in ("east-asia/codings.csv", "southeast-asia/codings.csv"):
        for r in csv.DictReader(open(DATA / f, encoding="utf-8")):
            g = sector.setdefault(r["group"], {"name": r["group_name"], "state": r["state"], "f": {}})
            g["f"][r["feature"]] = {"v": r["value"], "l": r["value_label"], "n": r["note"], "s": r["source"], "c": r.get("last_checked", "")}
    dw = {}
    for r in csv.DictReader(open(DATA / "domestic-workers/codings.csv", encoding="utf-8")):
        if r["role"] != "destination" or r["feature"] not in C.FEATURE_NAME:
            continue
        g = dw.setdefault(r["country"], {"name": r["country_name"], "f": {}})
        g["f"][r["feature"]] = {"v": r["value"], "l": r["value_label"], "n": r["note"], "s": r["source"], "c": r.get("last_checked", ""),
                                "b": r.get("benchmark", "")}
    return sector, dw


CASES = load_cases()
LAWS = load_laws()
SECTOR, DW = load_codings()
SECTOR_FEATS = ["lab", "wage", "hours", "mob", "union", "fees", "ins", "comp", "res", "fam"]
DW_FEATS = ["cov", "con", "wage", "pay", "hrs", "rest", "leave", "doc", "live", "mob", "fee", "agen", "insp", "disp", "soc", "viol", "org"]


# ---------------------------------------------------------------- page shell
NAV = [("help/", "help"), ("rights/", "rights"), ("compare/", "compare"), ("cases/", "caselaw"), ("about/", "about")]
NAV_MATCH = {"rights/": ("rights/", "work/", "countries/"), "cases/": ("cases/", "laws/"), "about/": ("about/", "ngos/", "officials/")}

BOAT = ('<svg viewBox="0 0 64 64" width="34" height="34" aria-hidden="true"><rect width="64" height="64" rx="14" fill="#F2EADB"/>'
        '<path d="M10 41 Q32 50 54 41 L51 46 Q32 54 13 46 Z" fill="#2E2116"/><path d="M30 40 L24 12 L39 37 Z" fill="#2E2116"/>'
        '<path d="M34 40 L42 18 L47 38 Z" fill="#2E2116"/><path d="M7 49 H57" stroke="#2E2116" stroke-width="1.6"/>'
        '<path d="M4 56 Q12 52 20 56 T36 56 T52 56 T68 56" stroke="#8F4422" stroke-width="2.2" fill="none"/></svg>')


def rel(frm, to):
    """Relative link from page path frm (e.g. 'zh/rights/wages/') to to (e.g. 'zh/help/')."""
    r = posixpath.relpath(to or ".", frm or ".")
    if r == ".":
        return "./"
    return r + ("/" if to.endswith("/") and not r.endswith("/") else "")


def page(lang, path, title, body, desc=""):
    """path: page folder under tw/, e.g. 'zh/rights/wages/'."""
    sub = path[len(lang) + 1:]
    me = lambda p: rel(path, f"{lang}/{p}")  # noqa: E731
    nav = "".join(f'<a href="{me(p)}"{" aria-current=page" if sub.startswith(NAV_MATCH.get(p, (p,))) else ""}>{esc(C.UI[k][lang])}</a>' for p, k in NAV)
    langs = "".join(
        f'<a href="{rel(path, f"{o}/{sub}")}" hreflang="{C.HTML_LANG[o]}" lang="{C.HTML_LANG[o]}"{" aria-current=true" if o == lang else ""}>{C.LANG_NAME[o]}</a>'
        for o in L)
    css = rel(path, "tw.css")
    return f"""<!doctype html>
<html lang="{C.HTML_LANG[lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="{'index,follow' if PUBLIC else 'noindex,nofollow'}">
<title>{esc(title)} · {esc(C.UI['site'][lang])}</title>
<meta name="description" content="{esc(desc)}">
<link rel="icon" href="{MAIN}/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{css}">
</head>
<body class="l-{lang}">
<div class="draft" role="note">{esc(C.UI['draft'][lang])}</div>
<header class="hd"><div class="wrap hd-in">
<a class="brand" href="{me('')}">{BOAT}<span><b>IMR Taiwan</b><small>{esc(C.UI['brand_small'][lang])}</small></span></a>
<nav class="langs" aria-label="{esc(C.UI['lang_label'][lang])}">{langs}</nav>
</div>
<nav class="nav wrap" aria-label="{esc(C.UI['menu'][lang])}">{nav}</nav>
</header>
<div class="urgent"><div class="wrap">{C.UI['urgent'][lang]}</div></div>
<main id="main" class="wrap">
{body}
</main>
<footer class="ft"><div class="wrap">
<p>{C.UI['footer'][lang]}</p>
<p>{esc(C.UI['office'][lang])}</p>
<p>{esc(C.UI['credit'][lang])} · <a href="{MAIN}/">{esc(C.UI['back_main'][lang])}</a></p>
</div></footer>
<script>
document.querySelectorAll('[data-share]').forEach(function(a){{var u=encodeURIComponent(location.href.split('#')[0]);
a.href=a.dataset.share==='wa'?'https://wa.me/?text='+encodeURIComponent(document.title+' ')+u:'https://social-plugins.line.me/lineit/share?url='+u;}});
document.querySelectorAll('[data-print]').forEach(function(b){{b.addEventListener('click',function(){{window.print()}})}});
</script>
</body>
</html>
"""


CENTER_URL = "https://fw.wda.gov.tw/wda-employer/home/consultation"
_CENTER_RE = re.compile("(" + "|".join(map(re.escape, [
    "外籍勞工諮詢服務中心", "縣市勞工局", "pusat konsultasi pekerja asing", "dinas tenaga kerja setempat",
    "Foreign Workers Consultation Service Center", "local labor bureau",
    "Trung tâm Dịch vụ Tư vấn Lao động Nước ngoài", "Cục Lao động địa phương"])) + ")")


def link_centers(html_text):
    """Link every mention of the local labor bureau / consultation centre to the official list (no hotline numbers)."""
    head, sep, rest = html_text.partition("<body")
    out, skip = [], 0
    for part in re.split(r"(<[^>]+>)", rest):
        if part.startswith("<"):
            t = re.match(r"</?\s*([a-zA-Z0-9]+)", part)
            if t and t.group(1).lower() in ("a", "script", "style", "title", "button", "textarea", "option"):
                skip += -1 if part.startswith("</") else (0 if part.endswith("/>") else 1)
            out.append(part)
        elif skip <= 0 and part.strip():
            out.append(_CENTER_RE.sub(lambda m: f'<a href="{CENTER_URL}" rel="noopener">{m.group(1)}</a>', part))
        else:
            out.append(part)
    return head + sep + "".join(out)


def write(path, text):
    text = link_centers(text)
    f = OUT / path / "index.html"
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8")


def share_bar(lang):
    return (f'<div class="share noprint"><button type="button" class="btn" data-print>{esc(C.UI["print"][lang])}</button>'
            f'<a class="btn" data-share="wa" href="#">{esc(C.UI["whatsapp"][lang])}</a>'
            f'<a class="btn" data-share="line" href="#">{esc(C.UI["line"][lang])}</a></div>')


def checked(lang):
    return f'<p class="meta">{esc(C.UI["checked"][lang])}: {C.CHECKED}</p>'


def case_item(r, lang, path, show_ai=True):
    link = rel(path, "x")  # unused; cases link to the main site
    del link
    out = [f'<li class="case"><p class="case-h"><a href="{MAIN}/court-decisions/d/{esc(r["id"])}/">{esc(r["name"])}</a></p>',
           f'<p class="meta">{esc(r["date"])} · {esc(r["court"].replace(", Taiwan", ""))}</p>']
    if r["plain"]:
        txt = r["plain"] if len(r["plain"]) < 320 else r["plain"][:300].rsplit(" ", 1)[0] + "…"
        out.append(f'<p lang="en">{esc(txt)}</p>')
        if r["ai"] and show_ai:
            out.append(f'<p class="meta">{esc(C.UI["ai_note"][lang])}</p>')
    if r["url"].startswith("http"):
        out.append(f'<p class="meta"><a href="{esc(r["url"])}">{esc(C.UI["judgment"][lang])}</a></p>')
    out.append("</li>")
    return "".join(out)


def sources_block(lang):
    items = "".join(f'<li><a href="{esc(u)}">{esc(n)}</a></li>' for n, u in C.SOURCES)
    return f'<details class="src"><summary>{esc(C.SOURCES_TITLE[lang])}</summary><ul>{items}</ul></details>'


# ---------------------------------------------------------------- pages
def build_home(lang):
    path = f"{lang}/"
    apex = sum(1 for r in CASES if r["level"] == "apex")
    doors = "".join(
        f'<a class="door" href="{rel(path, lang + "/" + d["href"])}"><b>{esc(d["t"][lang])}</b><span>{esc(d["d"][lang])}</span></a>'
        for d in C.HOME["doors"])
    facts = [(len(CASES), C.UI["cases"][lang]), (apex, C.OFFICIALS["level"]["apex"][lang]),
             (len(LAWS), C.UI["laws"][lang]), (len(DW) - 1 + len(SECTOR) - 2, C.UI["cmp_fact"][lang])]
    facts_html = "".join(f"<li><b>{n:,}</b>{esc(lab)}</li>" for n, lab in facts)
    qa = [{"k": q["k"] + " " + q["q"][lang].lower(), "q": q["q"][lang], "a": q["a"][lang], "l": rel(path, lang + "/" + q["link"])} for q in C.QA]
    qa_json = json.dumps(qa, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    popular = "".join(f'<li><button type="button" class="qbtn" data-q="{i}">{esc(q["q"])}</button></li>' for i, q in enumerate(qa[:6]))
    body = f"""<section class="hero"><h1>{esc(C.HOME['title'][lang])}</h1><p class="lede">{esc(C.HOME['lede'][lang])}</p></section>
<div class="doors">{doors}</div>
<figure class="sign"><img src="{rel(path, 'img/tw-sign-800.jpg')}" srcset="{rel(path, 'img/tw-sign-800.jpg')} 800w, {rel(path, 'img/tw-sign.jpg')} 1620w" sizes="(min-width:960px) 920px, 100vw" width="1620" height="210" loading="lazy" alt="{esc(C.HOME['sign_alt'][lang])}"><figcaption>{esc(C.HOME['sign_cap'][lang])} <span class="credit">Photo: IMR</span></figcaption></figure>
<section class="ask"><h2>{esc(C.ASK['title'][lang])}</h2>
<input id="ask" type="search" autocomplete="off" placeholder="{esc(C.ASK['placeholder'][lang])}" aria-label="{esc(C.ASK['title'][lang])}">
<div id="ask-out" aria-live="polite"></div>
<p class="meta">{esc(C.ASK['popular'][lang])}</p><ul class="chips qchips">{popular}</ul></section>
<a class="trafcard" href="{rel(path, lang + '/rights/abuse-trafficking/')}">{esc(C.UI['traf_card'][lang])} →</a>
<h2>{esc(C.HOME['facts_title'][lang])}</h2><ul class="facts">{facts_html}</ul>
<script id="qa" type="application/json">{qa_json}</script>
<script>(function(){{var Q=JSON.parse(document.getElementById('qa').textContent),i=document.getElementById('ask'),o=document.getElementById('ask-out');
function e(s){{return String(s).replace(/[&<>"]/g,function(c){{return{{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]}})}}
function show(list){{o.innerHTML=list.length?list.map(function(q){{return '<div class="ans"><b>'+e(q.q)+'</b><p>'+e(q.a)+'</p><a href="'+q.l+'">'+e({json.dumps(C.UI['read_more'][lang], ensure_ascii=False)})+' →</a></div>'}}).join(''):'<p class="meta">'+e({json.dumps(C.ASK['none'][lang], ensure_ascii=False)})+'</p>'}}
function find(t){{t=t.toLowerCase().trim();if(!t){{o.innerHTML='';return}}var w=t.split(/[\\s,?？。，]+/).filter(Boolean);
var sc=Q.map(function(q,n){{var s=0;w.forEach(function(x){{if(q.k.indexOf(x)>=0)s+=2}});for(var c=0;c<t.length-1;c++){{if(/[\\u3400-\\u9fff]/.test(t[c])&&q.k.indexOf(t.substr(c,2))>=0)s++}}return[s,n]}}).filter(function(x){{return x[0]>0}}).sort(function(a,b){{return b[0]-a[0]}}).slice(0,3);
show(sc.map(function(x){{return Q[x[1]]}}))}}
i.addEventListener('input',function(){{find(i.value)}});
document.querySelectorAll('.qbtn').forEach(function(b){{b.addEventListener('click',function(){{show([Q[+b.dataset.q]])}})}});}})();</script>"""
    write(path, page(lang, path, C.HOME["title"][lang], body, C.HOME["lede"][lang]))


def build_help(lang):
    path = f"{lang}/help/"
    lines = "".join(
        f'<li class="line"><a class="num" href="{("tel:" + x["tel"]) if "tel" in x else x["url"]}">{esc(x["num"])}</a><div><b>{esc(x["name"][lang])}</b><p>{esc(x["d"][lang])}</p></div></li>'
        for x in C.HELP["lines"])
    more = "".join(f"<li>{m[lang]}</li>" for m in C.HELP["more"])
    body = f"""<h1>{esc(C.HELP['title'][lang])}</h1><p class="lede">{esc(C.HELP['lede'][lang])}</p>
<ul class="lines">{lines}</ul>
<h2>{esc(C.HELP['more_title'][lang])}</h2><ul class="plain">{more}</ul>
<p class="meta">{esc(C.HELP['ngo_note'][lang])}</p>{checked(lang)}{share_bar(lang)}{sources_block(lang)}"""
    write(path, page(lang, path, C.HELP["title"][lang], body, C.HELP["lede"][lang]))


def signs_html(tp, lang):
    if "signs" not in tp:
        return ""
    li = "".join(f"<li>{esc(x)}</li>" for x in tp["signs"][lang])
    return (f'<div class="signs"><h2>{esc(tp["signs_title"][lang])}</h2><ul>{li}</ul>'
            f'<p class="noprint"><a href="{MAIN}/legal-clinic/trafficking-check/{"?lang=id" if lang == "id" else ""}">{esc(tp["selfcheck"][lang])} →</a></p></div>')


def topic_cases(tp):
    picked = [r for r in CASES if r["issue1"] in tp["issues"] and r["plain"]]
    return picked[:3]


def other_box(tp, lang):
    """How other destinations' law handles this topic, from the coding data."""
    spec = C.OTHER_FEATS.get(tp["slug"])
    if not spec:
        return ""
    def item(name, d, title=""):
        if not d:
            return ""
        t = f' title="{esc(title)}"' if title else ""
        return f'<li{t}><span class="pn">{esc(name)}</span> {chip(d["v"], lang)}</li>'
    groups = ""
    for scheme in ("dw", "sec"):
        feats = spec[scheme]
        if not feats:
            continue
        rows = ""
        for f in feats:
            if scheme == "dw":
                tw = DW.get("TW", {}).get("f", {}).get(f)
                peers = "".join(item(C.PEER_NAME[c][lang], DW[c]["f"].get(f)) for c in C.OTHER_PEERS_DW if c in DW)
                others = [g["f"][f]["v"] for c, g in DW.items() if c != "TW" and f in g["f"]]
            else:
                tw = SECTOR.get("TW-C", {}).get("f", {}).get(f)
                peers = "".join(item(C.PEER_NAME[g.split("-")[0]][lang], SECTOR[g]["f"].get(f), SECTOR[g]["name"])
                                for g in C.OTHER_PEERS_SEC if g in SECTOR)
                others = [g["f"][f]["v"] for k, g in SECTOR.items() if not k.startswith("TW") and f in g["f"]]
            if not tw:
                continue
            cnt = " · ".join(f'{esc(C.COMPARE[k][lang])} {others.count(v)}' for v, k in (("2", "v2"), ("1", "v1"), ("0", "v0")) if others.count(v))
            rows += (f'<div class="ofeat"><h3>{esc(C.FEATURE_NAME[f][lang])}</h3><ul class="olist">'
                     f'<li class="otw"><span class="pn">{esc(C.PEER_NAME["TW"][lang])}</span> {chip(tw["v"], lang)}'
                     f'<span class="lbl" lang="en">{esc(tw["l"])}</span></li>{peers}</ul>'
                     f'<p class="meta">{esc(C.OTHER["others"][lang].format(n=len(others)))}: {cnt}</p></div>')
        if rows:
            groups += f'<h3 class="ogrp">{esc(C.OTHER[scheme][lang])}</h3>{rows}'
    if not groups:
        return ""
    return (f'<section class="other noprint"><h2>{esc(C.OTHER["title"][lang])}</h2><p class="meta">{esc(C.OTHER["lede"][lang])}</p>'
            f'{groups}<p><a href="../../compare/">{esc(C.OTHER["link"][lang])} →</a></p></section>')


def build_rights(lang):
    path = f"{lang}/rights/"
    cards = "".join(
        f'<a class="card" href="{rel(path, f"{lang}/rights/{tp["slug"]}/")}"><b>{esc(tp["title"][lang])}</b><span>{esc(tp["short"][lang][:90])}…</span></a>'
        for tp in C.TOPICS)
    work = "".join(f'<a class="card" href="{rel(path, f"{lang}/work/{w["slug"]}/")}"><b>{esc(w["title"][lang])}</b></a>' for w in C.WORK)
    body = (f'<h1>{esc(C.RIGHTS_INDEX["title"][lang])}</h1><p class="lede">{esc(C.RIGHTS_INDEX["lede"][lang])}</p><div class="cards">{cards}</div>'
            f'<h2>{esc(C.WORK_INDEX["title"][lang])}</h2><p class="meta">{esc(C.WORK_INDEX["lede"][lang])}</p><div class="cards">{work}</div>'
            f'<h2>{esc(C.COUNTRIES["title"][lang])}</h2><p class="meta">{esc(C.COUNTRIES["lede"][lang])}</p>'
            f'<p><a class="btn" href="{rel(path, lang + "/countries/")}">{esc(C.COUNTRIES["title"][lang])} →</a></p>')
    write(path, page(lang, path, C.RIGHTS_INDEX["title"][lang], body, C.RIGHTS_INDEX["lede"][lang]))
    for tp in C.TOPICS:
        p = f"{lang}/rights/{tp['slug']}/"
        law = "".join(f"<li>{esc(x)}</li>" for x in tp["law"][lang])
        steps = "".join(f"<li>{esc(x)}</li>" for x in tp["steps"][lang])
        cases = "".join(case_item(r, lang, p) for r in topic_cases(tp))
        b = f"""<p class="crumb noprint"><a href="{rel(p, path)}">{esc(C.UI['rights'][lang])}</a></p>
<h1>{esc(tp['title'][lang])}</h1>
<div class="short"><h2>{esc(C.UI['in_short'][lang])}</h2><p>{esc(tp['short'][lang])}</p></div>
<h2>{esc(C.UI['law_says'][lang])}</h2><ul class="plain">{law}</ul>
{signs_html(tp, lang)}<h2>{esc(C.UI['do_today'][lang])}</h2><ol class="steps">{steps}</ol>
{other_box(tp, lang)}<div class="helpbox"><h2>{esc(C.UI['get_help'][lang])}</h2><p>{C.UI['urgent'][lang]}</p><p><a href="{rel(p, lang + '/help/')}">{esc(C.HELP['title'][lang])} →</a></p></div>
{f'<h2 class="noprint">{esc(C.UI["courts_said"][lang])}</h2><ul class="cases noprint">{cases}</ul>' if cases else ''}
{checked(lang)}<p class="meta printonly">{esc(C.UI['credit'][lang])}</p>{share_bar(lang)}{sources_block(lang)}"""
        write(p, page(lang, p, tp["title"][lang], b, tp["short"][lang][:150]))


def build_work(lang):
    path = f"{lang}/work/"
    cards = "".join(f'<a class="card" href="{rel(path, f"{lang}/work/{w["slug"]}/")}"><b>{esc(w["title"][lang])}</b></a>' for w in C.WORK)
    body = f'<h1>{esc(C.WORK_INDEX["title"][lang])}</h1><p class="lede">{esc(C.WORK_INDEX["lede"][lang])}</p><div class="cards">{cards}</div>'
    write(path, page(lang, path, C.WORK_INDEX["title"][lang], body, C.WORK_INDEX["lede"][lang]))
    tmap = {tp["slug"]: tp for tp in C.TOPICS}
    for w in C.WORK:
        p = f"{lang}/work/{w['slug']}/"
        paras = "".join(f"<p>{x}</p>" for x in w["body"][lang])
        links = "".join(f'<li><a href="{rel(p, f"{lang}/rights/{s}/")}">{esc(tmap[s]["title"][lang])}</a></li>' for s in w["topics"])
        b = f"""<p class="crumb noprint"><a href="{rel(p, path)}">{esc(C.UI['work'][lang])}</a></p><h1>{esc(w['title'][lang])}</h1>
<div class="prose">{paras}</div><h2>{esc(C.UI['rights'][lang])}</h2><ul class="chips">{links}</ul>
<p><a href="{rel(p, lang + '/compare/')}">{esc(C.COMPARE['title'][lang])} →</a></p>{checked(lang)}{share_bar(lang)}{sources_block(lang)}"""
        write(p, page(lang, p, w["title"][lang], b))


WORK_RX = {
    "caregiver": re.compile(r"看護|幫傭|家事|家庭|caregiver|domestic|household|care worker", re.I),
    "fisher": re.compile(r"漁|船員|遠洋|fisher|fishing|crew|vessel|seafar", re.I),
    "factory": re.compile(r"工廠|營造|工地|factory|construction|manufactur|plant", re.I),
    "student": re.compile(r"學生|僑生|僑外生|留學|產學|student", re.I),
}


def work_tags(r):
    txt = " ".join([r["name"], r["plain"], r.get("holding", ""), r.get("sector", ""), r.get("question", "")])
    tags = [k for k, rx in WORK_RX.items() if rx.search(txt)]
    if r.get("sector") == "seafarers" and "fisher" not in tags:
        tags.append("fisher")
    return tags


def write_cases_json():
    rows = []
    for r in sorted(CASES, key=lambda r: r["date"], reverse=True):
        txt = r["plain"] if len(r["plain"]) < 260 else r["plain"][:240].rsplit(" ", 1)[0] + "…"
        rows.append([r["id"], r["name"], r["court"].replace(", Taiwan", ""), r["date"], r["level"], r["issue1"],
                     ",".join(work_tags(r)), txt, 1 if r["ai"] else 0, r["url"] if r["url"].startswith("http") else ""])
    (OUT / "cases.json").write_text(json.dumps(rows, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


def build_cases(lang):
    path = f"{lang}/cases/"
    F = C.FILTERS
    apex = sum(1 for r in CASES if r["level"] == "apex")
    issues = sorted({r["issue1"] for r in CASES}, key=lambda k: -sum(1 for r in CASES if r["issue1"] == k))
    opt = lambda pairs: "".join(f'<option value="{esc(v)}">{esc(n)}</option>' for v, n in pairs)  # noqa: E731
    topic_opts = opt([("", F["all"][lang])] + [(k, f'{C.ISSUE_NAME.get(k, C.ISSUE_NAME["other"])[lang]} ({sum(1 for r in CASES if r["issue1"] == k)})') for k in issues])
    level_opts = opt([("", F["all"][lang])] + [(k, C.OFFICIALS["level"][k][lang]) for k in ("apex", "appeal", "first")])
    wcount = {k: sum(1 for r in CASES if k in work_tags(r)) for k in F["works"]}
    work_opts = opt([("", F["all"][lang])] + [(k, f"{v[lang]} ({wcount[k]})") for k, v in F["works"].items() if wcount[k]])
    years = sorted({r["date"][:4] for r in CASES if r["date"][:4].isdigit()})
    year_opts = opt([("", F["all"][lang])] + [(y, y) for y in years])
    issue_names = {k: C.ISSUE_NAME.get(k, C.ISSUE_NAME["other"])[lang] for k in issues}
    levels = {k: C.OFFICIALS["level"][k][lang] for k in ("apex", "appeal", "first")}
    js_ui = json.dumps({"shown": F["shown"][lang], "more": F["more"][lang], "ai": C.UI["ai_note"][lang], "judgment": C.UI["judgment"][lang],
                        "issues": issue_names, "levels": levels}, ensure_ascii=False)
    lede = C.CASES["lede"][lang].format(n=f"{len(CASES):,}", apex=apex).split("。")[0].split(". ")[0].rstrip(".") + ("。" if lang == "zh" else ".")
    body = f"""<h1>{esc(C.UI['caselaw'][lang])}</h1>
<div class="tabs"><a class="on" href="./">{esc(C.UI['cases'][lang])}</a><a href="{rel(path, lang + '/laws/')}">{esc(C.UI['laws'][lang])} ({len(LAWS)})</a></div>
<p class="lede">{esc(lede)}</p>
<div class="filters">
<label class="wide">{esc(F['search'][lang])}<input id="f-q" type="search" autocomplete="off"></label>
<label>{esc(F['topic'][lang])}<select id="f-t">{topic_opts}</select></label>
<label>{esc(F['work'][lang])}<select id="f-w">{work_opts}</select></label>
<label>{esc(F['level'][lang])}<select id="f-l">{level_opts}</select></label>
<label>{esc(F['from'][lang])}<select id="f-y">{year_opts}</select></label>
</div>
<p id="f-n" class="meta" aria-live="polite">{esc(F['loading'][lang])}</p>
<ul id="f-list" class="cases"></ul>
<p><button type="button" class="btn" id="f-more" hidden>{esc(F['more'][lang])}</button></p>
<p class="meta">{esc(C.CASES['note'][lang])}</p>
<p><a class="btn" href="{MAIN}/court-decisions/">{esc(C.CASES['all'][lang])}</a></p>
<script>(function(){{var U={js_ui},D=[],shown=40,$=function(i){{return document.getElementById(i)}};
function e(s){{return String(s||'').replace(/[&<>"]/g,function(c){{return{{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]}})}}
function run(){{var q=$('f-q').value.toLowerCase().trim(),t=$('f-t').value,w=$('f-w').value,l=$('f-l').value,y=$('f-y').value;
var R=D.filter(function(r){{return(!t||r[5]===t)&&(!l||r[4]===l)&&(!w||(','+r[6]+',').indexOf(','+w+',')>=0)&&(!y||r[3].slice(0,4)>=y)&&(!q||(r[1]+' '+r[2]+' '+r[7]).toLowerCase().indexOf(q)>=0)}});
$('f-n').textContent=U.shown.replace('{{n}}',R.length.toLocaleString());
$('f-list').innerHTML=R.slice(0,shown).map(function(r){{return '<li class="case"><p class="case-h"><a href="{MAIN}/court-decisions/d/'+e(r[0])+'/">'+e(r[1])+'</a></p><p class="meta">'+e(r[3])+' · '+e(r[2])+' · '+e(U.levels[r[4]]||r[4])+' · '+e(U.issues[r[5]]||r[5])+'</p>'+(r[7]?'<p lang="en">'+e(r[7])+'</p>':'')+(r[9]?'<p class="meta"><a href="'+e(r[9])+'">'+e(U.judgment)+'</a></p>':'')+'</li>'}}).join('');
$('f-more').hidden=R.length<=shown}}
['f-t','f-w','f-l','f-y'].forEach(function(i){{$(i).addEventListener('change',function(){{shown=40;run()}})}});
$('f-q').addEventListener('input',function(){{shown=40;run()}});$('f-more').addEventListener('click',function(){{shown+=40;run()}});
fetch('{rel(path, 'cases.json')}').then(function(r){{return r.json()}}).then(function(d){{D=d;run()}});}})();</script>"""
    write(path, page(lang, path, C.UI["caselaw"][lang], body, lede))


def build_laws(lang):
    path = f"{lang}/laws/"
    groups = {}
    for r in LAWS:
        k = r.get("type") if r.get("type") in ("statute", "regulation") else "other"
        groups.setdefault(k, []).append(r)
    secs = ""
    for k in ("statute", "regulation", "other"):
        if k not in groups:
            continue
        items = ""
        for r in groups[k]:
            topic = r.get("topic", "")
            unver = "unverified" in topic
            topic = re.sub(r"\s*\(added [^)]*\)", "", topic).strip()
            name_zh, name_en = r.get("orig", ""), r.get("title", "")
            first, second = (name_zh, name_en) if lang == "zh" else (name_en, name_zh)
            yr = r.get("year", "") + (f", {r['amended']}" if r.get("amended") else "")
            items += (f'<li class="law"><a href="{esc(r.get("url") or "https://law.moj.gov.tw/")}">{esc(first)}</a> '
                      f'<span class="meta">{esc(second)} · {esc(yr)}</span>'
                      f'{f"<br><span class=meta lang=en>{esc(topic)}</span>" if topic else ""}'
                      f'{f" <span class=tag>{esc(C.LAWS["unverified"][lang])}</span>" if unver else ""}</li>')
        secs += f'<h2>{esc(C.LAWS["type"][k][lang])} ({len(groups[k])})</h2><ul class="laws">{items}</ul>'
    lede = C.LAWS["lede"][lang].format(n=len(LAWS))
    body = (f'<h1>{esc(C.UI["caselaw"][lang])}</h1><div class="tabs"><a href="{rel(path, lang + "/cases/")}">{esc(C.UI["cases"][lang])} ({len(CASES):,})</a>'
            f'<a class="on" href="./">{esc(C.UI["laws"][lang])}</a></div><p class="lede">{esc(lede)}</p>'
            f'<div class="filters"><label class="wide">{esc(C.FILTERS["laws_search"][lang])}<input id="l-q" type="search" autocomplete="off"></label></div>{secs}'
            "<script>(function(){var i=document.getElementById('l-q');i.addEventListener('input',function(){var q=i.value.toLowerCase();"
            "document.querySelectorAll('.law').forEach(function(li){li.hidden=q&&li.textContent.toLowerCase().indexOf(q)<0})})})();</script>")
    write(path, page(lang, path, C.LAWS["title"][lang], body, lede))


def chip(v, lang):
    k = {"2": "v2", "1": "v1", "0": "v0"}.get(v, "vn")
    return f'<span class="v v{v or "n"}">{esc(C.COMPARE[k][lang])}</span>'


def build_officials(lang):
    path = f"{lang}/officials/"
    dwmap = {"lab": "cov", "wage": "wage", "hours": "hrs", "mob": "mob", "union": "org", "fees": "fee", "ins": "soc", "comp": "disp"}
    tw_dw = DW.get("TW", {"f": {}})["f"]
    head = (f'<tr><th>{esc(C.OFFICIALS["feature"][lang])}</th>'
            + "".join(f'<th>{esc(C.OFFICIALS["groups"][g][lang])}</th>' for g in ("DW", "TW-C", "TW-DWF")) + "</tr>")
    rows = ""
    for f in SECTOR_FEATS:
        cells = []
        d = tw_dw.get(dwmap.get(f, ""), None)
        cells.append(f'<td>{chip(d["v"], lang)}<span class="lbl" lang="en">{esc(d["l"])}</span></td>' if d else "<td>—</td>")
        for g in ("TW-C", "TW-DWF"):
            x = SECTOR[g]["f"].get(f)
            cells.append(f'<td>{chip(x["v"], lang)}<span class="lbl" lang="en">{esc(x["l"])}</span></td>' if x else "<td>—</td>")
        rows += f'<tr><th>{esc(C.FEATURE_NAME[f][lang])}</th>{"".join(cells)}</tr>'
    # case statistics
    lv = ("apex", "appeal", "first")
    counts = {}
    for r in CASES:
        counts.setdefault(r["issue1"], {k: 0 for k in lv})
        if r["level"] in lv:
            counts[r["issue1"]][r["level"]] += 1
    order = sorted(counts, key=lambda k: -sum(counts[k].values()))
    mx = max(sum(c.values()) for c in counts.values())
    srows = ""
    for k in order:
        c = counts[k]
        tot = sum(c.values())
        srows += (f'<tr><th>{esc(C.ISSUE_NAME.get(k, C.ISSUE_NAME["other"])[lang])}</th>'
                  + "".join(f"<td class=n>{c[x]}</td>" for x in lv)
                  + f'<td class=n><b>{tot}</b></td><td class="bar"><span style="width:{100 * tot / mx:.0f}%"></span></td></tr>')
    shead = (f'<tr><th>{esc(C.OFFICIALS["topic"][lang])}</th>' + "".join(f'<th class=n>{esc(C.OFFICIALS["level"][x][lang])}</th>' for x in lv)
             + f'<th class=n>{esc(C.OFFICIALS["total"][lang])}</th><th></th></tr>')
    points = "".join(f"<li>{esc(x)}</li>" for x in C.OFFICIALS["points"][lang])
    data = "".join(f"<li>{x}</li>" for x in C.OFFICIALS["data"][lang])
    body = f"""<h1>{esc(C.OFFICIALS['title'][lang])}</h1><p class="lede">{esc(C.OFFICIALS['lede'][lang])}</p>
<h2>{esc(C.OFFICIALS['tbl_title'][lang])}</h2><div class="scroll"><table class="tbl">{head}{rows}</table></div>
<p class="meta">{esc(C.OFFICIALS['tbl_note'][lang])}</p>
<p><a class="btn" href="{rel(path, lang + '/compare/')}">{esc(C.COMPARE['title'][lang])} →</a></p>
<h2>{esc(C.OFFICIALS['points_title'][lang])}</h2><ul class="plain">{points}</ul>
<h2>{esc(C.OFFICIALS['stats_title'][lang])}</h2><div class="scroll"><table class="tbl stats">{shead}{srows}</table></div>
<p class="meta">{esc(C.OFFICIALS['stats_note'][lang])}</p>
<h2>{esc(C.OFFICIALS['data_title'][lang])}</h2><ul class="plain">{data}</ul>{checked(lang)}"""
    write(path, page(lang, path, C.OFFICIALS["title"][lang], body, C.OFFICIALS["lede"][lang]))


def build_compare(lang):
    path = f"{lang}/compare/"
    sec = {g: {"name": v["name"], "f": v["f"]} for g, v in SECTOR.items()}
    dw = {k: {"name": v["name"], "f": v["f"]} for k, v in DW.items()}
    ui = {k: C.COMPARE[k][lang] for k in ("v2", "v1", "v0", "vn", "summary", "details", "taiwan", "feature")}
    fn = {k: v[lang] for k, v in C.FEATURE_NAME.items()}
    payload = json.dumps({"sec": sec, "dw": dw, "ui": ui, "fn": fn, "sf": SECTOR_FEATS, "df": DW_FEATS}, ensure_ascii=False, separators=(",", ":"))
    sec_tw = "".join(f'<option value="{g}">{esc(SECTOR[g]["name"])}</option>' for g in ("TW-C", "TW-DWF"))
    sec_other = "".join(f'<option value="{g}">{esc(v["name"])}</option>' for g, v in sorted(SECTOR.items(), key=lambda x: x[1]["name"]) if not g.startswith("TW"))
    dw_other = "".join(f'<option value="{k}"{" selected" if k == "HK" else ""}>{esc(v["name"])}</option>' for k, v in sorted(DW.items(), key=lambda x: x[1]["name"]) if k != "TW")
    en_note = f'<p class="meta">{esc(C.COMPARE["en_note"][lang])}</p>' if C.COMPARE["en_note"][lang] else ""
    body = f"""<h1>{esc(C.COMPARE['title'][lang])}</h1><p class="lede">{esc(C.COMPARE['lede'][lang])}</p>
<div class="tabs" role="tablist"><button type="button" role="tab" aria-selected="true" data-mode="dw">{esc(C.COMPARE['mode_dw'][lang])}</button><button type="button" role="tab" aria-selected="false" data-mode="sec">{esc(C.COMPARE['mode_sec'][lang])}</button></div>
<p class="meta" data-for="dw">{esc(C.COMPARE['care_note'][lang])}</p>
<div class="pickers">
<label data-for="sec" hidden>{esc(C.COMPARE['pick_tw'][lang])}<select id="c-tw">{sec_tw}</select></label>
<label data-for="sec" hidden>{esc(C.COMPARE['pick_other'][lang])}<select id="c-sec">{sec_other}</select></label>
<label data-for="dw">{esc(C.COMPARE['pick_other'][lang])}<select id="c-dw">{dw_other}</select></label>
</div>
<div id="c-out" aria-live="polite"><p class="meta">{esc(C.COMPARE['nojs'][lang])}</p></div>
{en_note}<p class="meta">{esc(C.COMPARE['method'][lang])}</p>{share_bar(lang)}
<script id="c-data" type="application/json">{payload.replace("</", "<\\/")}</script>
<script>
(function(){{var D=JSON.parse(document.getElementById('c-data').textContent),mode='dw',out=document.getElementById('c-out');
function e(s){{return String(s||'').replace(/[&<>"]/g,function(c){{return{{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]}})}}
function chip(v){{var k=v==='2'?'v2':v==='1'?'v1':v==='0'?'v0':'vn';return '<span class="v v'+(v||'n')+'">'+e(D.ui[k])+'</span>'}}
function cell(x){{if(!x)return '<td>—</td>';return '<td>'+chip(x.v)+'<span class="lbl" lang="en">'+e(x.l)+'</span>'+(x.n?'<details><summary>'+e(D.ui.details)+'</summary><p lang="en">'+e(x.n)+'</p>'+(x.s?'<p class="meta" lang="en">'+e(x.s)+'</p>':'')+(x.b?'<p class="meta" lang="en">'+e(x.b)+'</p>':'')+'</details>':'')+'</td>'}}
function score(g,fs){{var n=0,t=0;fs.forEach(function(f){{var x=g.f[f];if(x&&x.v!==''){{t++;if(x.v==='2')n++}}}});return n+' / '+t}}
function draw(){{var a,b,fs;if(mode==='dw'){{a=D.dw.TW;b=D.dw[document.getElementById('c-dw').value];fs=D.df}}else{{a=D.sec[document.getElementById('c-tw').value];b=D.sec[document.getElementById('c-sec').value];fs=D.sf}}
var h='<div class="scroll"><table class="tbl cmp"><tr><th>'+e(D.ui.feature)+'</th><th>'+e(a.name)+'</th><th>'+e(b.name)+'</th></tr>';
fs.forEach(function(f){{h+='<tr><th>'+e(D.fn[f])+'</th>'+cell(a.f[f])+cell(b.f[f])+'</tr>'}});
h+='<tr class="sum"><th>'+e(D.ui.summary)+'</th><td>'+score(a,fs)+'</td><td>'+score(b,fs)+'</td></tr></table></div>';out.innerHTML=h}}
document.querySelectorAll('[data-mode]').forEach(function(t){{t.addEventListener('click',function(){{mode=t.dataset.mode;
document.querySelectorAll('[data-mode]').forEach(function(x){{x.setAttribute('aria-selected',x===t)}});
document.querySelectorAll('[data-for]').forEach(function(l){{l.hidden=l.dataset.for!==mode}});draw()}})}});
['c-tw','c-sec','c-dw'].forEach(function(i){{document.getElementById(i).addEventListener('change',draw)}});draw()}})();
</script>"""
    write(path, page(lang, path, C.COMPARE["title"][lang], body, C.COMPARE["lede"][lang]))


def build_ngos(lang):
    path = f"{lang}/ngos/"
    secs = ""
    for s in C.NGOS["sections"]:
        inner = f"<p>{s['p'][lang]}</p>" if "p" in s else "<ol class=steps>" + "".join(f"<li>{esc(x)}</li>" for x in s["list"][lang]) + "</ol>"
        secs += f"<h2>{esc(s['h'][lang])}</h2>{inner}"
    links = [("help/", C.UI["help"]), ("rights/", C.UI["rights"]), ("work/", C.UI["work"]), ("cases/", C.UI["cases"]), ("compare/", C.UI["compare"])]
    chips = "".join(f'<li><a href="{rel(path, lang + "/" + p)}">{esc(n[lang])}</a></li>' for p, n in links)
    body = (f'<h1>{esc(C.NGOS["title"][lang])}</h1><p class="lede">{esc(C.NGOS["lede"][lang])}</p>'
            f'<h2>{esc(C.NGOS["links_h"][lang])}</h2><ul class="chips">{chips}</ul>{secs}{share_bar(lang)}')
    write(path, page(lang, path, C.NGOS["title"][lang], body, C.NGOS["lede"][lang]))


def build_countries(lang):
    path = f"{lang}/countries/"
    cards = "".join(
        f'<li class="ctry"><h2>{esc(c["name"][lang])}</h2><p><span class="meta">{esc(C.COUNTRIES["office_label"][lang])}:</span> {esc(c["office"][lang])}</p>'
        f'<p><a href="{esc(c["link"][lang])}">{esc(C.COUNTRIES["corridor_label"][lang])} →</a></p></li>' for c in C.COUNTRIES["list"])
    body = (f'<h1>{esc(C.COUNTRIES["title"][lang])}</h1><p class="lede">{esc(C.COUNTRIES["lede"][lang])}</p>'
            f'<ul class="ctrys">{cards}</ul><p class="meta">{esc(C.COUNTRIES["office_note"][lang])}</p>')
    write(path, page(lang, path, C.COUNTRIES["title"][lang], body, C.COUNTRIES["lede"][lang]))


def build_about(lang):
    path = f"{lang}/about/"
    paras = "".join(f"<p>{x}</p>" for x in C.ABOUT["body"][lang])
    more = "".join(f'<a class="card" href="{rel(path, lang + "/" + p)}"><b>{esc(n[lang])}</b></a>' for p, n in (("ngos/", C.NGOS["title"]), ("officials/", C.OFFICIALS["title"])))
    body = f'<h1>{esc(C.ABOUT["title"][lang])}</h1><div class="prose">{paras}</div><h2>{esc(C.ABOUT["office_h"][lang])}</h2><address class="prose" style="font-style:normal"><p>{C.ABOUT["office"][lang]}</p></address><h2>{esc(C.UI["more_for"][lang])}</h2><div class="cards">{more}</div>'
    write(path, page(lang, path, C.ABOUT["title"][lang], body))


ROOT_INDEX = """<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="{robots}"><title>IMR Taiwan</title><link rel="stylesheet" href="tw.css">
<script>(function(){{var l=(navigator.languages||[navigator.language||'']).join(',').toLowerCase();var s=null;try{{s=localStorage.getItem('imr-tw-lang')}}catch(e){{}}
var go=s||(/zh/.test(l)?'zh':/^id|,id|ms/.test(l)?'id':/^vi|,vi/.test(l)?'vi':'en');location.replace(go+'/');}})();</script></head>
<body><main class="wrap"><h1>IMR Taiwan</h1><ul class="chips"><li><a href="zh/">繁體中文</a></li><li><a href="id/">Bahasa Indonesia</a></li><li><a href="vi/">Tiếng Việt</a></li><li><a href="en/">English</a></li></ul></main></body></html>
"""

CSS = """
@font-face{font-family:"Libre Caslon Display";src:url(https://theimr.org/assets/fonts/libre-caslon-display-latin.woff2) format("woff2");font-display:swap}
@font-face{font-family:"Figtree";src:url(https://theimr.org/assets/fonts/figtree-latin.woff2) format("woff2");font-weight:300 900;font-display:swap}
:root{--paper:#FBF6EC;--panel:#F2EADB;--ink:#2E2116;--muted:#5B5446;--rule:#DCCDB4;--rust:#8F4422;--ok:#2F6B4F;--part:#B07A1E;--no:#9B3A2A}
*{box-sizing:border-box}[hidden]{display:none!important}
html:lang(vi) body,html:lang(vi) .btn,html:lang(vi) input,html:lang(vi) select{font-family:system-ui,-apple-system,"Segoe UI",Roboto,"Noto Sans",sans-serif}
html:lang(vi) h1,html:lang(vi) h2,html:lang(vi) h3{font-family:Georgia,"Noto Serif","Times New Roman",serif}
.other{border-top:1px solid var(--rule);margin-top:28px;padding-top:6px}.other h3{font-size:17px;margin:14px 0 6px}
.ogrp{font-size:15px!important;text-transform:none;color:var(--rust)}.olist{list-style:none;padding:0;margin:0;display:flex;flex-wrap:wrap;gap:6px 14px}
.olist li{display:flex;align-items:center;gap:6px;font-size:15px}.olist .otw{flex-basis:100%;flex-wrap:wrap}.olist .pn{font-weight:600}
.olist .lbl{flex-basis:100%;font-size:13px;color:var(--muted)}.ofeat{margin-bottom:10px}
body{margin:0;background:var(--paper);color:var(--ink);font:17px/1.6 Figtree,"PingFang TC","Noto Sans TC","Microsoft JhengHei",system-ui,sans-serif}
.l-zh{font-size:17.5px;line-height:1.75}
a{color:var(--rust)}a:hover{color:var(--ink)}
.wrap{max-width:960px;margin:0 auto;padding:0 18px}
h1,h2{font-family:"Libre Caslon Display","Noto Serif TC","Songti TC","PMingLiU",Georgia,serif;font-weight:400;line-height:1.2}
h1{font-size:clamp(30px,6vw,46px);margin:28px 0 10px}h2{font-size:clamp(22px,4vw,28px);margin:32px 0 10px}
.draft{background:#5B2A14;color:#FBEFDF;text-align:center;font-size:14px;padding:6px 12px}
.hd{border-bottom:1px solid var(--rule);background:var(--paper)}
.hd-in{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px;padding-top:12px;padding-bottom:8px}
.brand{display:flex;gap:10px;align-items:center;color:var(--ink);text-decoration:none}.brand span{display:flex;flex-direction:column;line-height:1.2}.brand small{color:var(--muted);font-size:13px}
.langs{display:flex;gap:4px;flex-wrap:wrap}.langs a{font-size:14px;padding:4px 10px;border:1px solid var(--rule);border-radius:99px;text-decoration:none;color:var(--ink)}
.langs a[aria-current]{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.nav a{display:inline-flex;align-items:center;gap:6px;padding:7px 14px;margin:3px 2px;color:var(--ink);text-decoration:none;font-size:15px;font-weight:600;border:1.5px solid var(--ink);border-radius:999px;background:#fff}
.nav a::after{content:"›";font-size:18px;line-height:1;color:var(--rust)}.nav a:hover{background:var(--panel)}
.nav a[aria-current]{background:var(--ink);color:#fff;border-color:var(--ink)}.nav a[aria-current]::after{color:#fff}
.menu{display:none}.menu summary{cursor:pointer;padding:8px 0;font-weight:600}.menu .nav a{display:flex;justify-content:space-between}
@media(max-width:760px){.menu{display:block}.nav.wide{display:none}}
.urgent{margin:0;background:var(--panel);border-bottom:1px solid var(--rule);font-size:15px;padding:8px 0}.urgent a{font-weight:700}
.lede{font-size:1.1em;color:var(--muted);max-width:720px}
.hero{position:relative;isolation:isolate;padding:22px 0 46px;min-height:320px}
.hero::before{content:"";position:absolute;inset:0 -18px 0 -18px;z-index:-1;opacity:.42;background:url(img/tw-backdrop-800.jpg) 62% 38%/auto 125% no-repeat;
-webkit-mask-image:radial-gradient(ellipse 75% 70% at 62% 42%,#000 45%,transparent 100%);mask-image:radial-gradient(ellipse 75% 70% at 62% 42%,#000 45%,transparent 100%)}
@media (min-width:760px){.hero{min-height:420px}.hero::before{opacity:.9;background-image:url(img/tw-backdrop.jpg);background-position:calc(100% + 70px) 56%;background-size:auto 128%;-webkit-mask-image:radial-gradient(ellipse 62% 85% at 74% 52%,#000 55%,transparent 100%);mask-image:radial-gradient(ellipse 62% 85% at 74% 52%,#000 55%,transparent 100%)}.hero h1,.hero .lede{max-width:54%}}
@media print{.hero::before{display:none}}
.meta{color:var(--muted);font-size:14px}
.doors,.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:12px;margin:16px 0}
.door,.card{display:flex;flex-direction:column;gap:6px;padding:16px;border:1px solid var(--ink);border-radius:14px;text-decoration:none;color:var(--ink);background:#fff}
.door b,.card b{font-size:19px}.door span,.card span{color:var(--muted);font-size:15px}.door:hover,.card:hover{background:var(--panel)}
.chips{display:flex;flex-wrap:wrap;gap:8px;padding:0;list-style:none}.chips a{display:inline-block;padding:6px 14px;border:1px solid var(--ink);border-radius:99px;text-decoration:none;color:var(--ink);font-size:15px}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;padding:0;list-style:none}.facts li{background:var(--panel);border-radius:12px;padding:12px}.facts b{display:block;font-size:28px;font-family:"Libre Caslon Display",Georgia,serif;font-weight:400}
.lines{list-style:none;padding:0}.line{display:flex;gap:14px;align-items:flex-start;border-bottom:1px solid var(--rule);padding:12px 0}.line p{margin:4px 0 0;color:var(--muted)}
.num{flex:0 0 auto;min-width:96px;text-align:center;font-weight:800;font-size:22px;padding:8px 10px;border:2px solid var(--rust);border-radius:12px;text-decoration:none}
.sign{margin:26px 0}.sign img{width:100%;height:auto;border-radius:10px;display:block}.sign figcaption{font-size:14px;color:var(--muted,#6b5d50);margin-top:8px;line-height:1.5}.sign .credit{font-size:12px;opacity:.8}
.plain li{margin:6px 0}.steps li{margin:8px 0}
.short{background:#fff;border-left:4px solid var(--rust);padding:4px 16px 8px;border-radius:0 12px 12px 0}.short h2{font-size:18px;margin:10px 0 0;font-family:Figtree,sans-serif;font-weight:700}
.helpbox{background:var(--panel);border-radius:12px;padding:4px 16px 8px;margin:20px 0}.helpbox h2{font-size:20px}
.cases{list-style:none;padding:0}.case{border-top:1px solid var(--rule);padding:10px 0}.case p{margin:4px 0}.case-h{font-weight:600}
.laws{padding-left:18px}.law{margin:8px 0}.tag{font-size:12px;background:var(--panel);border-radius:99px;padding:1px 8px;color:var(--muted)}
.btn{display:inline-block;font:inherit;font-size:15px;padding:7px 16px;border:1px solid var(--ink);border-radius:99px;background:transparent;color:var(--ink);text-decoration:none;cursor:pointer;margin:4px 6px 4px 0}
.btn:hover{background:var(--ink);color:var(--paper)}
.share{margin:22px 0}
.src{margin:18px 0;font-size:14px;color:var(--muted)}
.crumb{margin:16px 0 0;font-size:14px}
.scroll{overflow-x:auto;-webkit-overflow-scrolling:touch}
.tbl{border-collapse:collapse;width:100%;font-size:15px;background:#fff}.tbl th,.tbl td{border-bottom:1px solid var(--rule);padding:8px 10px;text-align:left;vertical-align:top}
.tbl tr:first-child th{background:var(--panel);font-size:14px}.tbl .n{text-align:right}.tbl .lbl{display:block;font-size:13px;color:var(--muted);margin-top:3px}
.tbl details{font-size:13px;margin-top:4px}.tbl summary{cursor:pointer;color:var(--rust)}.tbl tr.sum td,.tbl tr.sum th{font-weight:700;background:var(--panel)}
.bar{width:30%}.bar span{display:block;height:10px;background:var(--rust);border-radius:5px}
.v{display:inline-block;font-size:12px;font-weight:700;padding:1px 8px;border-radius:99px;color:#fff}.v2{background:var(--ok)}.v1{background:var(--part)}.v0{background:var(--no)}.vn{background:#8A8274}
.tabs{display:flex;flex-wrap:wrap;gap:6px;margin:12px 0}.tabs button{font:inherit;font-size:15px;padding:7px 14px;border:1px solid var(--ink);border-radius:99px;background:#fff;color:var(--ink);cursor:pointer}
.tabs button[aria-selected=true]{background:var(--ink);color:var(--paper)}
.pickers{display:flex;flex-wrap:wrap;gap:12px;margin:10px 0 16px}.pickers label{display:flex;flex-direction:column;font-size:14px;color:var(--muted)}
.pickers select{font:inherit;font-size:16px;padding:6px 8px;border:1px solid var(--ink);border-radius:8px;background:#fff;color:var(--ink);max-width:90vw}
.ctrys{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}.ctry{background:#fff;border:1px solid var(--rule);border-radius:12px;padding:4px 16px}
.prose p{max-width:720px}
.ft{margin-top:48px;border-top:1px solid var(--rule);background:var(--panel);font-size:14px;color:var(--muted);padding:12px 0}
.printonly{display:none}
.nav{display:flex;flex-wrap:wrap;gap:2px;padding-bottom:4px}
.ask{background:#fff;border:1px solid var(--rule);border-radius:14px;padding:4px 16px 12px;margin:20px 0}.ask h2{margin-top:12px}
.ask input,.filters input{width:100%;font:inherit;font-size:17px;padding:10px 12px;border:1px solid var(--ink);border-radius:10px;background:#fff;color:var(--ink)}
.ans{border-top:1px solid var(--rule);padding:10px 0}.ans p{margin:6px 0}
.qbtn{font:inherit;font-size:14px;padding:6px 12px;border:1px solid var(--ink);border-radius:99px;background:transparent;color:var(--ink);cursor:pointer;text-align:left}
.trafcard{display:block;margin:16px 0;padding:14px 16px;border-radius:14px;background:#5B2A14;color:#FBEFDF;text-decoration:none;font-weight:600}.trafcard:hover{color:#fff;background:var(--rust)}
.signs{background:#fff;border:1px solid var(--no);border-radius:12px;padding:4px 16px 8px;margin:20px 0}
.filters{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0}.filters label{display:flex;flex-direction:column;font-size:14px;color:var(--muted);flex:1 1 150px}.filters label.wide{flex-basis:100%}
.filters select{font:inherit;font-size:15px;padding:7px 8px;border:1px solid var(--ink);border-radius:8px;background:#fff;color:var(--ink)}
.tabs a{display:inline-block;padding:7px 14px;border:1px solid var(--ink);border-radius:99px;text-decoration:none;color:var(--ink);font-size:15px}.tabs a.on{background:var(--ink);color:var(--paper)}
@media print{.draft,.hd,.urgent,.ft,.noprint,.share,.src{display:none!important}body{background:#fff;font-size:12pt}.printonly{display:block}
.helpbox,.short{break-inside:avoid}a{color:var(--ink);text-decoration:none}h1{margin-top:0}}
"""


def main():
    ctx = os.environ.get("CONTEXT", "")
    if ctx == "production" and not PUBLIC and os.environ.get("TAIWAN_FORCE") != "1":
        if OUT.exists():
            shutil.rmtree(OUT)
        print("taiwan: production deploy and PUBLIC is False, so the Taiwan pages are not published")
        return
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    (OUT / "tw.css").write_text(CSS.strip() + "\n", encoding="utf-8")
    shutil.copytree(pathlib.Path(__file__).parent / "assets", OUT / "img")
    (OUT / "index.html").write_text(ROOT_INDEX.format(robots="index,follow" if PUBLIC else "noindex,nofollow"), encoding="utf-8")
    write_cases_json()
    if not PUBLIC:
        (OUT / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
    n = 0
    for lang in L:
        for fn in (build_home, build_help, build_rights, build_work, build_cases, build_laws, build_compare,
                   build_ngos, build_officials, build_countries, build_about):
            fn(lang)
        n += 1
    pages = len(list(OUT.rglob("index.html")))
    print(f"taiwan: built {pages} pages in {n} languages into {OUT.relative_to(SITE.parent)} (public={PUBLIC})")


if __name__ == "__main__":
    main()
