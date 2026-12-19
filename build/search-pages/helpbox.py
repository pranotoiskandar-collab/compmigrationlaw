"""The "Free legal assistance" box on country and corridor pages: emergency numbers first, then places,
with phone and WhatsApp numbers as buttons a person can tap on a phone.

Used by build.py (when it writes the pages) and by patch_help.py (which updates the help box on
pages that are not rebuilt casually, such as the country pages). Data comes from
site/legal-help/places.js and site/legal-help/emergency.js."""
import html
import json
import os
import re
import subprocess
from collections import defaultdict

E = lambda x: html.escape(str(x if x is not None else ''), quote=True)


def load_js(site, name, var):
    out = subprocess.check_output(['node', '-e', "global.window={};require(process.argv[1]);process.stdout.write(JSON.stringify(window[process.argv[2]]))",
                                   os.path.join(site, 'legal-help', name), var])
    return json.loads(out)


def load(site):
    """Return (places by country code, emergency numbers by country code)."""
    lh = load_js(site, 'places.js', 'LEGAL_HELP')
    places = defaultdict(list)
    for p in lh['places']:
        places[p['c']].append(p)
    return places, load_js(site, 'emergency.js', 'IMR_EMERGENCY')


def digits(n):
    """A phone number as a tel: link wants it: digits and a leading +, without notes in brackets."""
    return re.sub(r'[^\d+]', '', re.sub(r'\(.*?\)', '', n))


BTN = ('display:inline-flex;align-items:center;min-height:44px;padding:0 14px;margin:6px 8px 0 0;'
       'border-radius:8px;text-decoration:none;font-weight:600;font-size:16px;')
CALL = BTN + 'background:#172D24;color:#fff'
SOS = BTN + 'background:#B3261E;color:#fff'


def call_buttons(p, L):
    b = ''
    for n in p.get('tel') or []:
        b += '<a href="tel:%s" style="%s">%s %s</a>' % (E(digits(n)), CALL, 'Call' if L == 'en' else 'Telepon', E(n))
    for n in p.get('wa') or []:
        note = re.search(r'\((.*)\)', n)
        b += '<a href="https://wa.me/%s" rel="noopener" style="%s">WhatsApp %s%s</a>' % (
            E(digits(n).lstrip('+')), CALL, E(re.sub(r'\s*\(.*\)', '', n)), (' · ' + E(note.group(1))) if note else '')
    return b


def emergency_box(c, name, emer, L):
    e = emer.get(c)
    if not e:
        return ''
    s = ('<div class="sp-sos" data-c="%s" style="margin:12px 0;padding:14px 16px;border:2px solid #B3261E;border-radius:12px;background:#FFF6F4">'
         '<p style="margin:0 0 4px;font-weight:700;color:#8C1D18">%s</p><div>' % (E(c), E(('In danger now in %s? Call:' if L == 'en' else 'Dalam bahaya sekarang di %s? Hubungi:') % name)))
    for x in e['n']:
        kind = x[3] if len(x) > 3 else ''
        href = ('sms:' if kind == 'sms' else 'tel:') + x[0]
        lab = 'SMS' if kind == 'sms' else ('Call' if L == 'en' else 'Telepon')
        s += '<a href="%s" style="%s">%s %s · %s</a>' % (href, CALL if kind == 'info' else SOS, lab, E(x[0]), E(x[1] if L == 'en' else x[2]))
    s += '</div><p class="g-note" style="margin:6px 0 0">%s: %s · %s %s</p></div>' % (
        'Source' if L == 'en' else 'Sumber', E(e['src']), 'checked' if L == 'en' else 'diperiksa', E(e['checked']))
    return s


def help_list(c, name, places, emer, L):
    s = emergency_box(c, name, emer, L)
    ps = places.get(c)
    if not ps:
        return s
    s += '<ul class="sp-list">'
    for p in ps[:8]:
        d = p.get('d_id') if L == 'id' and p.get('d_id') else p.get('d', '')
        city = p.get('city_id') if L == 'id' and p.get('city_id') else p.get('city', '')
        btn = call_buttons(p, L)
        s += '<li><b>%s</b>%s<br>%s%s%s</li>' % (
            E(p['n']), (' · ' + E(city)) if p.get('city') else '', E(d),
            (' · <a href="%s" rel="noopener">%s</a>' % (E(p['web']), 'website' if L == 'en' else 'situs web')) if p.get('web') else '',
            ('<br>' + btn) if btn else '')
    s += '</ul><p class="g-note">%s</p>' % (
        'Checked against the named source; phone numbers only where two sources agree or the organization itself gives them. Map and more places: <a href="/legal-help/">Find free legal assistance</a>.' if L == 'en'
        else 'Diperiksa terhadap sumber yang disebutkan; nomor telepon hanya dicantumkan bila dua sumber sesuai atau organisasinya sendiri yang mencantumkannya. Peta dan tempat lain: <a href="/legal-help/">Cari bantuan hukum gratis</a>.')
    return s
