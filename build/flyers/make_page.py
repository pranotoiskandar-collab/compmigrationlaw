"""Page /your-guide/ "Your IMR guide" (renamed from "Make your own flyer", oto 30 Dec) (oto, 29 Dec 2026): the reader picks a country and a
problem and gets a one-page A4 flyer built from IMR's data (rules, two court decisions, free help), with a QR
code back to the live version. The work happens in the browser: site/your-guide/maker.js reads
/legal-clinic/ask/c/<CC>.json. qrcode.js there is qrcode-generator 1.4.4 by Kazuhiko Arase (MIT licence).

Run from the repository root:  python3 build/flyers/make_page.py   (rerun when countries or topics change)"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SITE = ROOT / "site"
sys.path.insert(0, str(ROOT / "build" / "growth-pages"))
from common import page  # noqa: E402

# Topic tags used in the Ask IMR country files -> (EN, ID). Order = order in the menu.
TOPICS = [
    ("wage", "Unpaid or low wages", "Upah tidak dibayar atau terlalu rendah"),
    ("passport", "Passport kept by the employer", "Paspor ditahan majikan"),
    ("fees", "Recruitment fees and debts", "Biaya penempatan dan utang"),
    ("hours", "Long hours and no day off", "Jam kerja panjang dan tanpa hari libur"),
    ("employer", "Changing or leaving an employer", "Berganti atau meninggalkan majikan"),
    ("violence", "Abuse and violence at work", "Kekerasan dan pelecehan di tempat kerja"),
    ("health", "Injury, illness and health care", "Cedera, sakit, dan layanan kesehatan"),
    ("status", "Visa, detention and deportation", "Visa, penahanan, dan deportasi"),
    ("trafficking", "Trafficking and forced work", "Perdagangan orang dan kerja paksa"),
    ("domestic", "Domestic work", "Pekerjaan rumah tangga"),
    ("fishing", "Work on fishing boats", "Bekerja di kapal perikanan"),
    ("farm", "Farm work", "Pekerjaan pertanian"),
    ("housing", "Where you live", "Tempat tinggal"),
    ("union", "Joining a union", "Bergabung dengan serikat pekerja"),
    ("complain", "Where to complain", "Tempat mengadu"),
    ("return", "Going home", "Pulang ke negara asal"),
    ("family", "Family", "Keluarga"),
]


def config():
    names = {c["iso2"]: (c["en"], c["id"]) for c in json.loads((ROOT / "tools" / "publish" / "countries.json").read_text(encoding="utf-8"))}
    names["HK"] = names.get("HK", ("Hong Kong", "Hong Kong"))
    countries = []
    for f in sorted((SITE / "legal-clinic" / "ask" / "c").glob("*.json")):
        cc = f.stem
        d = json.loads(f.read_text(encoding="utf-8"))
        if cc not in names or (not d["rules"] and len(d["decisions"]) < 3):
            continue
        countries.append([cc, *names[cc]])
    countries.sort(key=lambda x: x[1])
    problems = sorted(p.name.upper() for p in (SITE / "legal-clinic" / "problems").iterdir() if p.is_dir())
    return {"countries": countries, "topics": [list(t) for t in TOPICS], "problems": problems}


CSS = """<style>
@font-face{font-family:'Libre Caslon Display';font-style:normal;font-weight:400;font-display:swap;src:url(/assets/fonts/libre-caslon-display-latin.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}@font-face{font-family:'Figtree';font-style:normal;font-weight:300 900;font-display:swap;src:url(/assets/fonts/figtree-latin.woff2) format('woff2')}
.mk-id{display:none!important}html[lang="id"] .mk-id{display:revert!important}html[lang="id"] .mk-en{display:none!important}
.mk-ctl{display:flex;flex-wrap:wrap;gap:12px 16px;align-items:end;margin-top:18px}
.mk-ctl label{display:flex;flex-direction:column;gap:4px;font-size:15px;font-weight:600;flex:1 1 240px}
.mk-ctl select{font:inherit;font-weight:400;padding:9px 10px;border:1px solid #8F4422;border-radius:6px;background:#fff;color:#2E2116}
.mk-ctl button{font:inherit;font-weight:600;padding:9px 16px;border-radius:6px;border:1px solid #8F4422;background:#8F4422;color:#fff;cursor:pointer}
.mk-ctl button:disabled{opacity:.45;cursor:default}
#mk-flyer{margin:26px auto 0;max-width:820px}
.mk-sheet{background:#FBF6EC;border:1px solid #D9CDB8;border-radius:6px;padding:30px 34px;font-family:'Figtree',system-ui,sans-serif;color:#2E2116;box-shadow:0 2px 10px rgba(46,33,22,.08)}
.mk-mast{display:flex;align-items:center;gap:12px;border-bottom:1px solid #D9CDB8;padding-bottom:12px}
.mk-mast b{font-weight:400!important}.mk-mast img{width:44px;height:44px;object-fit:contain}.mk-mast b{display:block;font-family:'Libre Caslon Display',Georgia,serif;font-weight:400;font-size:21px}
.mk-mast small{color:#6B5D4B;font-size:13px}.mk-mast span{margin-left:auto;color:#8F4422;font-size:12.5px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}
.mk-h{font-family:'Libre Caslon Display',Georgia,serif;font-weight:400!important;font-synthesis:none;font-size:clamp(26px,4vw,36px);line-height:1.15;margin:16px 0 4px}
.mk-sheet h3{font-family:'Libre Caslon Display',Georgia,serif;font-weight:400!important;font-synthesis:none;font-size:20px;margin:14px 0 6px;color:#4A3423}
.mk-cols{display:grid;grid-template-columns:1fr 1fr;gap:20px}@media (max-width:640px){.mk-cols{grid-template-columns:1fr}}
.mk-rules,.mk-help{list-style:none;margin:0;padding:0}
.mk-rules li,.mk-help li{border-top:1px solid #D9CDB8;padding:7px 0;font-size:14px;line-height:1.42}
.mk-rules b,.mk-help b{color:#8F4422}.mk-rules span,.mk-help span{display:block}
.mk-rules i{display:block;font-style:normal;font-size:11.5px;letter-spacing:.04em;text-transform:uppercase;color:#8F4422;margin-bottom:1px}
.mk-ai{display:inline-block;margin-left:6px;font-size:11.5px;color:#6B5D4B;font-style:italic}
.mk-rules small{display:block;color:#4A3F33;font-size:12.5px;margin-top:2px}
.mk-rules em,.mk-help em{display:block;font-style:normal;color:#6B5D4B;font-size:12px;margin-top:2px}
.mk-help a{display:block;color:#8F4422;font-size:12.5px;font-weight:600;word-break:break-all}
.mk-dec{border:1px solid #D9CDB8;border-radius:6px;background:#FFFCF5;padding:10px 12px;margin-bottom:10px;font-size:14px;line-height:1.42}
.mk-dec b{display:block;margin-top:4px}.mk-dec small{color:#6B5D4B;font-size:12.5px}.mk-dec p{margin:6px 0}
.mk-dec a{color:#8F4422;font-size:12.5px;font-weight:600;word-break:break-all}
.mk-oc{display:inline-block;font-size:11.5px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;padding:2px 7px;border-radius:3px;background:#EFE6D6;color:#4A3423}
.mk-won{background:#D5E6D0;color:#1F4D1A}.mk-lost{background:#F3E1D6;color:#8F4422}
.mk-hp ul{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:0 18px}
.mk-next div{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}@media (max-width:640px){.mk-next div{grid-template-columns:1fr}}
.mk-next a{display:block;border:1px solid #8F4422;border-radius:6px;padding:8px 10px;text-decoration:none;color:#2E2116;font-size:13.5px;line-height:1.35}
.mk-next a b{display:block;color:#8F4422}.mk-next a i{font-style:normal;font-size:12px;color:#8F4422}
.mk-foot{display:flex;gap:14px;align-items:center;margin-top:16px;padding-top:12px;border-top:1px solid #D9CDB8;font-size:13px;line-height:1.4}
.mk-qr{flex:0 0 84px;width:84px;height:84px}.mk-qr svg{width:100%;height:100%}
.mk-foot b{display:block}.mk-foot a{color:#8F4422;font-weight:600;word-break:break-all}.mk-foot small{display:block;color:#6B5D4B;margin-top:3px}
.mk-helpus{margin-top:14px;background:#FBF3E4;border-left:4px solid #B7791F;border-radius:0 6px 6px 0;padding:10px 14px;font-size:14px;line-height:1.45}
.mk-helpus p{margin:0 0 6px}.mk-helpus a{color:#8F4422;font-weight:600}.mk-helpus i{font-style:normal;font-size:12.5px;color:#6B5D4B;display:none}
.mk-share{font:inherit;font-size:13.5px;font-weight:600;margin-left:10px;padding:4px 10px;border-radius:6px;border:1px solid #8F4422;background:#fff;color:#8F4422;cursor:pointer}
.mk-none{color:#6B5D4B;font-size:14px}.mk-empty{background:#FBF3E4;border-left:4px solid #B7791F;padding:8px 12px;font-size:14px}
#mk-pcopy{display:none}
@media print{
  @page{size:A4;margin:10mm}
  body>*:not(#mk-pcopy){display:none!important}
  html,body{background:#fff!important;margin:0!important;padding:0!important}
  #mk-pcopy{display:block}
  .mk-sheet{border:0;box-shadow:none;padding:0;background:#fff;zoom:.82}
  .mk-cols{grid-template-columns:1fr 1fr}.mk-next div{grid-template-columns:repeat(3,1fr)}
  .mk-share{display:none}.mk-helpus i{display:inline}
  .mk-sheet *{-webkit-print-color-adjust:exact;print-color-adjust:exact}
}
</style>"""

MAIN = """<section class="gp gp-hero" data-noi18n data-pn-skip><p class="gp-eb"><span class="mk-en">Free and personal</span><span class="mk-id">Gratis dan khusus untuk anda</span></p>
<h1><span class="mk-en">Your IMR guide</span><span class="mk-id">Panduan IMR anda</span></h1>
<p><span class="mk-en">Pick a country and a problem. You get a one-page guide with what the rules say there, two real court decisions in plain words, and where to get free help. Print it, save it as a PDF or share the link. The QR code on it opens your guide again, with the newest data.</span><span class="mk-id">Pilih negara dan masalahnya. Anda mendapat panduan satu halaman berisi apa kata aturan di negara itu, dua putusan pengadilan nyata dengan bahasa sederhana, dan tempat meminta bantuan gratis. Cetak, simpan sebagai PDF, atau bagikan tautannya. Kode QR pada panduan membuka panduan anda lagi, dengan data terbaru.</span></p>
<div class="mk-ctl">
<label><span><span class="mk-en">Country</span><span class="mk-id">Negara</span></span><select id="mk-c"></select></label>
<label><span><span class="mk-en">Problem</span><span class="mk-id">Masalah</span></span><select id="mk-t"></select></label>
<button type="button" id="mk-print" disabled><span class="mk-en">Print or save as PDF</span><span class="mk-id">Cetak atau simpan sebagai PDF</span></button>
</div></section>
<div class="gp" data-noi18n data-pn-skip><div id="mk-flyer" hidden aria-live="polite"></div>
<p class="gp-note"><span class="mk-en">Built from the same data as Ask IMR. Legal information, not legal advice. Ready-made flyers for each sector are on <a href="/materials/flyers/">Flyers</a>.</span><span class="mk-id">Disusun dari data yang sama dengan Tanya IMR. Informasi hukum, bukan nasihat hukum. Selebaran siap pakai untuk setiap sektor ada di halaman <a href="/materials/flyers/">Selebaran</a>.</span></p></div>
<script>window.IMR_MAKER=__CFG__;</script>
<script src="/your-guide/qrcode.js" defer></script>
<script src="/your-guide/maker.js" defer></script>"""


if __name__ == "__main__":
    cfg = config()
    page("your-guide", "Your IMR guide",
         "Pick a country and a problem and get your free one-page IMR guide: the rules there, two court decisions in plain words, and where to get free help. English and Indonesian.",
         CSS + MAIN.replace("__CFG__", json.dumps(cfg, ensure_ascii=False)))
    print(len(cfg["countries"]), "countries,", len(cfg["topics"]), "topics")
