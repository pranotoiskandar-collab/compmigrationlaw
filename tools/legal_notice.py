"""Publish-time step: the short "information, not advice" notice on IMR's self-help tools.

oto approved this on 18 December 2026 (memo "Keeping IMR's board clear of legal-advice liability",
section "Information, not advice"). The notice goes just under the page title of each tool in TOOLS,
and at the end of the field handbook (a printed guide). On pages that list organisations (REFERRALS)
a referral note follows it: the organisations are independent of IMR, unpaid for, and chosen by the reader. It says the page is general legal information,
that it may not fit the reader's situation, and where to find help with their own case, with links to
/legal-help/ and /terms/. Indonesian is in site/assets/lang.js. The class imr-lang lets lang.js translate the notice on the Clinic too
(there lang.js only touches nav, footer and .imr-lang).

Runs after tools/help_menu.py in the Netlify build command. Safe to run more than once (pages that
already carry the notice are skipped). The HTML in the repository is not changed.
Run locally: python3 tools/legal_notice.py"""
import pathlib

SITE = pathlib.Path(__file__).resolve().parent.parent / 'site'
MARK = 'imr-legal-notice'

# Pages where the notice goes under the title (the first </h1>).
TOOLS = [
    'legal-clinic/index.html',
    'legal-clinic/trafficking-check/index.html',
    'legal-clinic/after-return.html',
    'rights-checklist/index.html',
    'legal-help/index.html',
    'help/index.html',
    'laws/index.html',
]
# Pages that list organisations to contact: the referral note follows the notice.
REFERRALS = [
    'legal-help/index.html',
    'help/index.html',
]
# Printed guides: the notice goes at the end of the main text.
GUIDES = [
    'field-guide/index.html',
]

NOTICE = (
    '<p class="' + MARK + ' imr-lang" style="max-width:760px;margin:16px 0 0;padding:10px 14px;border-left:3px solid #B98A2E;'
    'background:rgba(185,138,46,.08);font-family:\'Figtree\',system-ui,sans-serif;font-size:15px;line-height:1.5;'
    'text-align:left;color:#2E2116">'
    '<span>This is general legal information, not legal advice. It may not fit your situation, and laws change. '
    'For help with your own case, contact a lawyer or a free legal aid group.</span> '
    '<a href="/legal-help/">Find free legal assistance</a> · <a href="/terms/">Terms of use</a></p>'
)
REFERRAL = (
    '<p class="imr-referral-note imr-lang" style="max-width:760px;margin:8px 0 0;font-family:\'Figtree\',system-ui,sans-serif;'
    'font-size:15px;line-height:1.5;text-align:left;color:#2E2116">'
    'These organisations may be able to help with your case. They are independent of IMR. We do not choose your lawyer, we are not paid for this list, and we cannot promise what they will do. Contact them yourself, or ask us to pass on your details only if you agree.</p>'
)


def add(path, where):
    f = SITE / path
    if not f.exists():
        print('legal_notice: missing', path)
        return False
    html = f.read_text(encoding='utf-8')
    if MARK in html:
        return False
    if where == 'title':
        i = html.find('</h1>')
        if i < 0:
            print('legal_notice: no title in', path)
            return False
        i += len('</h1>')
    else:
        i = html.rfind('</main>')
        if i < 0:
            i = html.find('<footer')
        if i < 0:
            print('legal_notice: no end of text in', path)
            return False
    extra = REFERRAL if path in REFERRALS else ''
    f.write_text(html[:i] + NOTICE + extra + html[i:], encoding='utf-8')
    return True


def main():
    n = sum(add(p, 'title') for p in TOOLS) + sum(add(p, 'end') for p in GUIDES)
    print('legal_notice: notice added to', n, 'pages')


if __name__ == '__main__':
    main()
