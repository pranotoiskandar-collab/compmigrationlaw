"""Migration policies (/migration-policies/): link the page from the main menu and the sitemap.

The page and data/migration-policies/policies.csv are built by build/migration-policies/build.py.
Policies are context, not law: they are kept out of every count of laws and court decisions.
In the "Migration Jurisprudence from the South" menu of every page, a line "Migration policies
(not law)" is added under "Law across tiers", after the Farmworker law view (Indonesian in
id-extra.json). Also adds the page to sitemap.xml and llms.txt.
Safe to run more than once. The HTML in the repository is not changed.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import BASE, SITE  # noqa: E402

ANCHOR = '<a href="/migration-law/?lens=farm" style="padding-left:28px">Farmworker law view</a>'
LINK = '\n<a href="/migration-policies/">Migration policies (not law)</a>'
n = 0
for p in SITE.rglob("*.html"):
    s = p.read_text(encoding="utf-8")
    if ANCHOR in s and 'href="/migration-policies/"' not in s.split("</nav>", 1)[0]:
        s = s.replace(ANCHOR, ANCHOR + LINK, 1)
        p.write_text(s, encoding="utf-8")
        n += 1
print(f"  migration policies: menu link added to {n} pages")

sm = SITE / "sitemap.xml"
if sm.exists():
    xml = sm.read_text(encoding="utf-8")
    if f"<loc>{BASE}/migration-policies/</loc>" not in xml:
        sm.write_text(xml.replace("</urlset>", f"<url><loc>{BASE}/migration-policies/</loc></url>\n</urlset>"), encoding="utf-8")
llms = SITE / "llms.txt"
if llms.exists() and "theimr.org/migration-policies/" not in llms.read_text(encoding="utf-8"):
    with llms.open("a", encoding="utf-8") as f:
        f.write("\n## Migration policies (not law)\n- [Migration policies](https://theimr.org/migration-policies/): national migration "
                "and labour migration policies, strategies, action plans, regional frameworks and memoranda between governments, "
                "from official sources; context for the law, not law, and not counted with laws or court decisions\n")
