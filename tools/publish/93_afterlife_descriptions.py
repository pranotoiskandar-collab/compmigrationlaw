"""Description rule for decision pages with a story (see 45_afterlife.py).

92_search_snippets.py writes each decision page's description; this step runs after it
and puts the story's hook in front, so search results say the page tells the story of
the decision and what came after. The page's og/twitter descriptions follow.
"""
import html
import json
import re
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from common import DATA, SITE  # noqa: E402

src = DATA / "court-decisions" / "afterlife.json"
n = 0
if src.is_file():
    for a in json.loads(src.read_text(encoding="utf-8"))["entries"]:
        page = SITE / "court-decisions" / "d" / a["id"] / "index.html"
        if not page.is_file():
            continue
        h = page.read_text(encoding="utf-8")
        lead = html.escape(a["hook_en"] + " The story, what came after and why it matters, with references. ", quote=True)

        def fix(m):
            body = m.group(2)
            if body.startswith(lead):
                return m.group(0)
            return m.group(1) + lead + body[:150].rstrip() + ("…" if len(body) > 150 else "") + m.group(3)

        h2 = re.sub(r'(<meta (?:name="description"|property="og:description"|name="twitter:description") content=")([^"]*)(")', fix, h)
        if h2 != h:
            page.write_text(h2, encoding="utf-8")
            n += 1
print(f"  afterlife descriptions: {n} decision pages")
