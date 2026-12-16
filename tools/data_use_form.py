"""The optional "Tell us how you use the data" form shown next to the downloads.

Zenodo and the site do not tell IMR who downloads the data, so this short form
asks people who want to tell us. Every question is optional and downloads never
need it. It is used by:

- tools/cite_blocks.py, inside the "How to cite" block of every database page;
- tools/publish/20_open_api.py, on the /open-data/ page.

Answers go to the Netlify form "data-use" (Netlify dashboard > Forms). Spam
protection: the hidden "website" field (Netlify honeypot) and Netlify's own spam
filter. The page sends the form in the background, so the reader stays on the
page; without JavaScript it goes to /open-data/thanks/.

The text is English; the Indonesian wording is in tools/publish/id-extra.json.
"""
import html

FORM_NAME = "data-use"
THANKS = "/open-data/thanks/"

ROLES = [
    ("researcher", "Researcher or teacher"),
    ("student", "Student"),
    ("ngo", "Non-governmental organisation or union"),
    ("government", "Government"),
    ("international", "International organisation"),
    ("lawyer", "Lawyer or legal aid"),
    ("journalist", "Journalist"),
    ("other", "Other"),
]

CSS = (
    "<style>.imr-use{margin:18px 0 0;padding:14px 18px;border:1px solid rgba(120,110,100,.45);border-radius:10px;"
    "background:rgba(255,255,255,.45);font-family:'Figtree',system-ui,sans-serif;font-size:16px;line-height:1.5;text-align:left}"
    ".imr-use summary{cursor:pointer;font-weight:600}.imr-use summary span{font-weight:400;opacity:.85}"
    ".imr-use p{margin:10px 0 0}.imr-use label{display:block;margin:12px 0 0;font-weight:500}"
    ".imr-use input[type=text],.imr-use input[type=email],.imr-use select,.imr-use textarea{display:block;width:100%;max-width:520px;"
    "box-sizing:border-box;margin-top:4px;padding:8px 10px;font:inherit;font-weight:400;border:1px solid #C8BCB1;border-radius:6px;background:#fff}"
    ".imr-use .imr-use-chk{display:flex;gap:8px;align-items:flex-start;font-weight:400}.imr-use .imr-use-chk input{margin-top:5px}"
    ".imr-use button{margin-top:14px;font:600 15px 'Figtree',system-ui,sans-serif;padding:8px 18px;border-radius:999px;"
    "border:1px solid currentColor;background:transparent;color:inherit;cursor:pointer}"
    ".imr-use .imr-use-note{font-size:14.5px;opacity:.9}.imr-use .imr-use-done{font-weight:600}</style>"
)

SCRIPT = (
    "<script>document.addEventListener('submit',function(e){var f=e.target;"
    "if(!f.matches||!f.matches('form[name=\"" + FORM_NAME + "\"]')||!window.fetch)return;e.preventDefault();"
    "var l=f.querySelector('[name=language]');if(l)l.value=document.documentElement.lang||'en';"
    "var b=f.querySelector('button');if(b)b.disabled=true;"
    "fetch('/',{method:'POST',headers:{'Content-Type':'application/x-www-form-urlencoded'},"
    "body:new URLSearchParams(new FormData(f)).toString()}).then(function(r){if(!r.ok)throw 0;"
    "var p=document.createElement('p');p.className='imr-use-done';p.setAttribute('role','status');"
    "p.textContent=document.documentElement.lang==='id'?'Terima kasih. Jawaban anda sudah kami terima.':'Thank you. We have received your answers.';"
    "f.replaceWith(p);}).catch(function(){f.submit();});});</script>"
)


def form_html(page, uid):
    """The collapsed form. page = the page's address (e.g. /gcc/); uid makes the ids unique."""
    e = html.escape
    opts = "".join(f'<option value="{v}">{e(t)}</option>' for v, t in ROLES)
    i = f"imr-use-{uid}"
    return (
        f'<details class="imr-use" id="tell-us" data-pn-skip>'
        f'<summary>Tell us how you use the data <span>(optional, about one minute)</span></summary>'
        f'<p>Downloads are free and need no sign-up. If you are happy to tell us who you are and what you use the data for, '
        f'it helps us improve the databases and show funders that the work is useful. Every question is optional.</p>'
        f'<form name="{FORM_NAME}" method="POST" action="{THANKS}" data-netlify="true" netlify-honeypot="website">'
        f'<input type="hidden" name="form-name" value="{FORM_NAME}">'
        f'<input type="hidden" name="page" value="{e(page)}">'
        f'<input type="hidden" name="language" value="en">'
        f'<p hidden><label>Leave this empty <input name="website" tabindex="-1" autocomplete="off"></label></p>'
        f'<label for="{i}-role">Who are you?</label>'
        f'<select id="{i}-role" name="role"><option value="">Choose one</option>{opts}</select>'
        f'<label for="{i}-org">Your organisation or university</label>'
        f'<input type="text" id="{i}-org" name="organisation" autocomplete="organization">'
        f'<label for="{i}-country">Country where you work</label>'
        f'<input type="text" id="{i}-country" name="country" autocomplete="country-name">'
        f'<label for="{i}-use">What do you use the data for?</label>'
        f'<textarea id="{i}-use" name="use" rows="3" placeholder="For example: a thesis, a court case, a policy brief, teaching, a news story"></textarea>'
        f'<label for="{i}-email">Your email, only if you are happy for us to write to you</label>'
        f'<input type="email" id="{i}-email" name="email" autocomplete="email">'
        f'<label class="imr-use-chk"><input type="checkbox" name="keep_in_touch" value="yes"> '
        f'<span>Keep me in touch: send me news about new data and IMR’s work (about once a month). You can stop at any time.</span></label>'
        f'<p class="imr-use-note">We keep only what you type here. We use it to understand who uses the data, '
        f'we do not publish names or share them with anyone, and we write to you only if you give your email. '
        f'Please do not write details about a legal case here.</p>'
        f'<button type="submit">Send</button>'
        f'</form></details>'
    )


def block(page, uid):
    """Form with its style and script, ready to paste into a page."""
    return CSS + form_html(page, uid) + SCRIPT
