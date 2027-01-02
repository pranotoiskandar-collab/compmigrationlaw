"""Build the public codebook page, site/codebook/index.html, from
docs/codebook/codebook-v1.5.md (the source of truth; older versions stay
unchanged beside it).

    python3 build/codebook/build_page.py

The page reuses the head, header and footer of site/data-quality/index.html so
that it looks like the rest of the site. Only a small part of Markdown is
understood: headings, paragraphs, bullet and numbered lists, tables, **bold**,
*italic* and `code`. Keep the codebook inside that part.
"""
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "docs/codebook/codebook-v1.5.md"
SHELL = ROOT / "site/data-quality/index.html"
OUT = ROOT / "site/codebook/index.html"

TITLE = "IMR Codebook, version 1.5"
DESC = ("What every column in IMR's Court Decisions and Migrant Domestic Workers databases means, "
        "which codes are allowed, how to choose between them, and how machine-made text features are kept apart from the codes, and exact rules for the stages of the migrant journey, the type of case and who won, and the rules second coders follow, including no AI for reading or coding, in plain words. Version 1.5, 2 January 2027.")


def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`([^`]+)`", r'<code>\1</code>', t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![*\w])\*([^*]+)\*(?![*\w])", r"<em>\1</em>", t)
    t = re.sub(r"\b(theimr\.org/[\w\-/]*)", lambda m: f'<a href="https://{m.group(1)}">{m.group(1)}</a>', t)
    t = re.sub(r"\b(secretariat@theimr\.org)", r'<a href="mailto:\1">\1</a>', t)
    return t


def slug(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def convert(md):
    out, toc = [], []
    lines = md.split("\n")
    i = 0
    para = []

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()

    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            flush(); i += 1; continue
        m = re.match(r"(#{1,3}) (.*)", ln)
        if m:
            flush()
            lvl, text = len(m.group(1)), m.group(2)
            if lvl == 1:
                # The page title and the byline block under it are set separately.
                i += 1
                while i < len(lines) and lines[i].strip():
                    i += 1
                continue
            sid = slug(text)
            if lvl == 2:
                toc.append((sid, text))
            out.append(f'<h{lvl} id="{sid}">{inline(text)}</h{lvl}>')
            i += 1; continue
        if ln.startswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head, body = rows[0], [r for r in rows[1:] if not set("".join(r)) <= set("-: ")]
            t = ['<div class="cb-scroll"><table>', "<thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"]
            t += ["<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body]
            t.append("</tbody></table></div>")
            out.append("\n".join(t)); continue
        m = re.match(r"(- |\d+\. )", ln)
        if m:
            flush()
            tag = "ul" if ln.startswith("- ") else "ol"
            items = []
            while i < len(lines) and re.match(r"(\s*- |\s*\d+\. )", lines[i]):
                items.append(re.sub(r"^\s*(- |\d+\. )", "", lines[i]))
                i += 1
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")
            continue
        para.append(ln.strip())
        i += 1
    flush()
    return "\n".join(out), toc


md = SRC.read_text(encoding="utf-8")
body, toc = convert(md)
shell = SHELL.read_text(encoding="utf-8")
head, rest = shell.split('<main id="data-quality">', 1)
foot = rest.split("</main>", 1)[1]
head = head.replace("How we check our data · Institute for Migrant Rights", TITLE + " · Institute for Migrant Rights")
head = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + html.escape(DESC), head)
head = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + html.escape(DESC), head)
head = head.replace("https://theimr.org/data-quality/", "https://theimr.org/codebook/")
head = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', "", head, flags=re.S)
foot = foot.replace('<script src="/data-quality/i18n.js" defer></script>\n', "")
style = """<style>
#codebook h2{font-weight:500;font-size:34px;line-height:1.2;margin:56px 0 12px;padding-top:28px;border-top:1px solid #B2C7BC}
#codebook h3{font-weight:600;font-size:22px;margin:36px 0 8px}
#codebook code{font-size:.88em;background:#DCE8E1;padding:1px 5px;border-radius:3px}
#codebook .cb-scroll{overflow-x:auto;margin:16px 0}
#codebook table{border-collapse:collapse;font-size:16px;line-height:1.5;width:100%}
#codebook th,#codebook td{border:1px solid #B2C7BC;padding:8px 10px;text-align:left;vertical-align:top}
#codebook th{background:#DCE8E1;font-weight:600}
#codebook li{margin:4px 0}
</style>
"""
head = head.replace("</head>", style + "</head>")
toc_html = ('<nav aria-label="On this page" style="margin:0 0 8px"><p style="margin:0;font-size:12px;letter-spacing:.14em;'
            'text-transform:uppercase;color:#3D5A4D">On this page</p><ul style="margin:8px 0 24px;padding-left:22px">'
            + "".join(f'<li><a href="#{s}">{inline(t)}</a></li>' for s, t in toc) + "</ul></nav>")
main = f"""<main id="codebook" data-noi18n>
<section style="padding: 88px 0 24px">
<div style="max-width: 760px; margin: 0 auto; padding: 0 24px; text-align: center">
<p style="margin: 0; font-size: 13px; letter-spacing: 0.18em; text-transform: uppercase; color: #1E6B4A">Data quality and method</p>
<h1 style="margin: 16px 0 0; font-weight: 400; font-size: 54px; line-height: 1.1">{TITLE}</h1>
<p style="margin: 20px 0 0; color: #2E493D">Court Decisions and Migrant Domestic Workers databases. 2 January 2027. Also on GitHub as <a href="https://github.com/pranotoiskandar-collab/compmigrationlaw/blob/main/docs/codebook/codebook-v1.5.md">docs/codebook/codebook-v1.5.md</a>.</p>
</div></section>
<section style="padding: 0 0 72px"><div style="max-width: 860px; margin: 0 auto; padding: 0 24px">
{toc_html}
{body}
</div></section>
</main>"""
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(head + main + foot, encoding="utf-8")
print(f"wrote {OUT.relative_to(ROOT)} ({len(toc)} sections)")
