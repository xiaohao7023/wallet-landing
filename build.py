# -*- coding: utf-8 -*-
"""Generate Password & ID Wallet site (wallet.haoapps.tech), 1:1 structure replica of receipt-genie.com."""
import os, json, textwrap
BASE = "https://wallet.haoapps.tech"
STORE = "https://apps.apple.com/us/app/password-id-wallet/id6793384013"
MAIL = "mailto:huangxiaohao7023@icloud.com"
PRIV = "https://password.haoapps.tech/privacy.html"
TERMS = "https://password.haoapps.tech/terms.html"
ROOT = os.path.dirname(os.path.abspath(__file__))

# human-visitor-beacon
BEACON_HTML = '''<script>(function(){try{var u='https://hit.haoapps.tech/c?h='+encodeURIComponent(location.hostname)+'&p='+encodeURIComponent(location.pathname)+'&r='+encodeURIComponent(document.referrer||'');if(navigator.sendBeacon){navigator.sendBeacon(u);}else{new Image().src=u;}}catch(e){}})();</script>'''

def head(title, desc, path, img="/assets/app-icon.png", hreflang=""):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{path}">
{hreflang}
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{path}">
<meta property="og:image" content="{BASE}{img}">
<link rel="icon" href="/assets/app-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Urbanist:wght@600;700;800&family=Caveat:wght@600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v=5">
{BEACON_HTML}
</head>'''

NAV = f'''<body id="main">
<header class="nav"><div class="wrap nav-in">
<a class="brand" href="/"><img src="/assets/app-icon.png" alt="Password &amp; ID Wallet app icon"><span>Password &amp; ID Wallet</span></a>
<nav class="nav-links"><a href="/features/">Features</a><a href="/blog/">Blog</a><a href="/docs/">Docs</a></nav>
<div class="nav-links-m"><a href="/features/" style="font-size:14px;font-weight:500;color:var(--ink)">Features</a><details class="langsw"><summary>EN</summary><select onchange="location.href=this.value"><option value="/">English</option><option value="/zh-hans/">简体中文</option><option value="/zh-hant/">繁體中文</option><option value="/ja/">日本語</option><option value="/de/">Deutsch</option><option value="/fr/">Français</option><option value="/es/">Español</option></select></details></div>
<a class="btn small" href="{STORE}">Download</a>
</div></header>'''

FOOT_EN = {"foot_desc":"A private vault app for iPhone and iPad. Keep your identity documents, passwords and subscriptions on your device. No account, no cloud, no ads.","foot_copy":"&copy; 2026 Xiaohao Huang","foot_tag":"Everything stays on your device.","nav_features":"Features","nav_blog":"Blog","nav_docs":"Docs","nav_download":"Download"}
def footer(S=None):
    F = dict(FOOT_EN, **(S or {}))
    return f'''<footer><div class="wrap">
<div class="f-grid">
<div><div class="f-brand">Password &amp; ID Wallet</div>
<p>{F["foot_desc"]}</p></div>
<div><h2>{("Product" if S is None else S.get("f_product","Product"))}</h2><ul>
<li><a href="{STORE}">Download on the App Store</a></li>
<li><a href="/docs/faq/">FAQ</a></li>
<li><a href="/docs/">{F["nav_docs"]}</a></li></ul></div>
<div><h2>{F["nav_features"]}</h2><ul>
<li><a href="/features/">{("All features" if S is None else S.get("f_all","All features"))}</a></li>
<li><a href="/features/offline-storage/">On-device storage</a></li>
<li><a href="/features/face-id-lock/">Face ID lock</a></li>
<li><a href="/features/expiry-reminders/">Expiry reminders</a></li>
<li><a href="/features/encrypted-backup/">Encrypted backup</a></li>
<li><a href="/features/passwords-and-ids/">Passwords and IDs together</a></li></ul></div>
<div><h2>{("Solutions" if S is None else S.get("f_solutions","Solutions"))}</h2><ul>
<li><a href="/id-vault-app/">ID vault app</a></li>
<li><a href="/document-vault-app/">Document vault</a></li>
<li><a href="/subscription-tracker/">Subscription tracker</a></li>
<li><a href="/family-document-organizer/">Family document organizer</a></li></ul></div>
<div><h2>{("Resources" if S is None else S.get("f_resources","Resources"))}</h2><ul>
<li><a href="/blog/">{F["nav_blog"]}</a></li>
<li><a href="{PRIV}">Privacy Policy</a></li>
<li><a href="{TERMS}">Terms of Service</a></li>
<li><a href="{MAIL}">Contact Support</a></li></ul></div>
</div>
<div class="f-bottom"><span>{F["foot_copy"]}</span><span>{F["foot_tag"]}</span></div>
</div></footer>
</body></html>'''

def store_btn(label="Download on the App Store"):
    return f'<a class="btn" href="{STORE}">{label}</a>'

# ---------- phone mockups (pure CSS, from real app screenshots v3.2+) ----------
def phone_docs():
    return '''<div class="phone">
<div class="bar"><span>9:41</span><span>&#9679;&#9679;&#9679; WiFi &#128267;</span></div>
<div class="apphead"><div class="t"><img src="/assets/app-icon.png" alt="">Documents</div><div class="tools">&#128269; &#9881;</div></div>
<div class="chips"><span class="chip on">All</span><span class="chip">Driver License</span><span class="chip">Passport &amp; Visa</span><span class="chip">State ID</span></div>
<div class="list">
<div class="item"><div class="nm">&#128211; Passport &nbsp;<span class="badge">Expires in 7 days</span><span class="thumb"></span></div>
<div class="fld">&#128100; Owner: Me</div><div class="fld warn">&#128197; Document Validity: Jan 9, 2027</div>
<div class="row"><span class="num">INT-DEMO-PASSPORT</span><span class="cp">Copy Number</span></div></div>
<div class="item"><div class="nm">&#128179; State ID (Sample)<span class="thumb"></span></div>
<div class="fld">&#128100; Owner: Me</div><div class="fld">&#128197; Document Validity: Oct 31, 2031</div>
<div class="row"><span class="num">US-DEMO-ID-01</span><span class="cp">Copy Number</span></div></div>
<div class="item"><div class="nm">&#128697; Driver License (Sample)<span class="thumb"></span></div>
<div class="fld">&#128100; Owner: Spouse</div><div class="fld">&#128197; Document Validity: Dec 30, 2030</div>
<div class="row"><span class="num">US-DEMO-LIC</span><span class="cp">Copy Number</span></div></div>
</div>
<div class="fab">+</div>
<div class="tabs"><div class="tab">&#128273;</div><div class="tab on">&#128196;</div><div class="tab">&#128179;</div></div>
</div>'''

def phone_accounts():
    return '''<div class="phone">
<div class="bar"><span>9:41</span><span>&#9679;&#9679;&#9679; WiFi &#128267;</span></div>
<div class="apphead"><div class="t"><img src="/assets/app-icon.png" alt="">Accounts</div><div class="tools">&#128269; &#9881;</div></div>
<div class="chips"><span class="chip on">All</span><span class="chip">Social</span><span class="chip">Work &amp; Study</span><span class="chip">Finance</span><span class="chip">Shopping</span></div>
<div class="list">
<div class="item"><div class="nm">Google<span class="thumb"></span></div>
<div class="fld">&#127760; Website: gmail.com</div>
<div class="row"><span class="num">demo@gmail.com</span><span class="cp">Copy Password</span></div></div>
<div class="item"><div class="nm">GitHub<span class="thumb"></span></div>
<div class="fld">&#127760; Website: github.com</div>
<div class="row"><span class="num">demo_dev</span><span class="cp">Copy Password</span></div></div>
<div class="item"><div class="nm">Netflix &nbsp;<span class="badge">Renews in 12 days</span><span class="thumb"></span></div>
<div class="fld">&#128197; Next charge: Jan 14, 2027</div>
<div class="row"><span class="num">Family plan</span><span class="cp">Copy Password</span></div></div>
</div>
<div class="fab">+</div>
<div class="tabs"><div class="tab on">&#128273;</div><div class="tab">&#128196;</div><div class="tab">&#128179;</div></div>
</div>'''

def phone_lock():
    return '''<div class="phone">
<div class="bar"><span>9:41</span><span>&#9679;&#9679;&#9679; WiFi &#128267;</span></div>
<div style="display:flex;flex-direction:column;align-items:center;justify-content:center;height:78%;gap:18px">
<div style="width:88px;height:88px;border-radius:26px;background:linear-gradient(150deg,#126afa,#0f1158);display:flex;align-items:center;justify-content:center;font-size:42px;box-shadow:0 14px 30px rgba(18,106,250,.35)">&#128274;</div>
<div style="font-weight:800;font-size:20px;color:#0f1158;font-family:Urbanist">Password &amp; ID Wallet</div>
<div style="font-size:13px;color:#5b6270;text-align:center;padding:0 40px">Unlock with Face ID.<br>Your vault opens only for you.</div>
<div style="margin-top:10px;font-size:13px;font-weight:600;color:#126afa;background:#fff;border-radius:999px;padding:10px 26px;box-shadow:0 4px 12px rgba(15,17,88,.1)">&#128100; Unlock</div>
</div>
<div class="tabs"><div class="tab">&#128273;</div><div class="tab">&#128196;</div><div class="tab">&#128179;</div></div>
</div>'''

def card(href, ico, title, body):
    return f'<a class="card" href="{href}" style="color:inherit;text-decoration:none"><span class="ico">{ico}</span><h3>{title}</h3><p>{body}</p></a>'

def page(path, title, desc, body, extra_head=""):
    html = head(title, desc, path) + "\n" + extra_head + "\n" + NAV + "\n" + body + "\n" + footer()
    if path == "/":
        out = os.path.join(ROOT, "index.html")
    else:
        d = os.path.join(ROOT, path.strip("/"))
        os.makedirs(d, exist_ok=True)
        out = os.path.join(d, "index.html")
    open(out, "w", encoding="utf-8").write(html)
    print("wrote", out, len(html))

# ================= HOME (7 locales) =================
import i18n
QR_CAP = {'en': 'Scan to open on your phone', 'zh-hans': '扫码，手机上直接打开', 'zh-hant': '掃碼，手機上直接開啟', 'ja': 'スキャンしてスマホで開く', 'de': 'Scannen, aufs Handy öffnen', 'fr': 'Scanner pour ouvrir sur le téléphone', 'es': 'Escanea y ábrelo en tu iPhone'}
LOCS = ["en","zh-hans","zh-hant","ja","de","fr","es"]
def shot(loc, n): return f"/assets/shots/{loc}/{n}.jpg"
def nav_i18n(S, cur):
    opts = "".join(f'<option value="/{"" if c==cur else c+"/"}"{" selected" if c==cur else ""}>{i18n.L[c]["name"]}</option>' for c in LOCS)
    return f'''<body id="main">
<header class="nav"><div class="wrap nav-in">
<a class="brand" href="/"><img src="/assets/app-icon.png" alt="Password &amp; ID Wallet app icon"><span>Password &amp; ID Wallet</span></a>
<nav class="nav-links"><a href="/features/">{S["nav_features"]}</a><a href="/blog/">{S["nav_blog"]}</a><a href="/docs/">{S["nav_docs"]}</a>
<details class="langsw"><summary>{S["nav_lang"]}</summary><select onchange="location.href=this.value">{opts}</select></details></nav>
<div class="nav-links-m"><details class="langsw"><summary>{S["name"]}</summary><select onchange="location.href=this.value">{opts}</select></details></div>
<a class="btn small" href="{S["store"]}">{S["nav_download"]}</a>
</div></header>'''

def home_html(loc):
    S = i18n.L[loc]
    pre = "" if loc == "en" else f"/{loc}"
    alts = "\n".join(f'<link rel="alternate" hreflang="{c}" href="{BASE}{("" if c=="en" else "/"+c)}/">' for c in LOCS)
    alts += f'\n<link rel="alternate" hreflang="x-default" href="{BASE}/">'
    faq = "".join(f'<details><summary>{q}</summary><div class="a">{a.format(priv=PRIV)}</div></details>' for q, a in S["faq"])
    _hrefs = ["/features/passwords-and-ids/","/id-vault-app/","/subscription-tracker/"]
    _shots = ["2","3","5"]
    s2 = "".join(f'<div class="fcell"><img class="shot" src="{shot(loc,_n)}" alt="{ti}"><a class="card" href="{h}" style="color:inherit;text-decoration:none"><h3>{ti}</h3><p>{bd}</p></a></div>'
                 for h, _n, (ti, bd) in zip(_hrefs, _shots, S["s2_cards"]))
    s3 = "".join(f'<div class="card"><span class="ico">{ic}</span><h3>{ti}</h3><p>{b}</p></div>'
                 for ic, (ti, b) in zip(["&#128211;","&#128179;","&#128274;","&#128197;","&#128106;","&#128221;"], S["s3_cards"]))
    exp = "".join(card(h, ic, ti, b) for (h, ic), (ti, b) in zip(zip(["/features/expiry-reminders/","/subscription-tracker/","/family-document-organizer/"], ["&#9200;","&#128176;","&#128102;"]), S["exp_cards"]))
    more = "".join(card(h, ic, ti, b) for (h, ti, b), ic in zip(S["more"], ["&#128179;","&#128218;","&#128197;","&#128106;"]))
    bl = "".join(f"<li>{x}</li>" for x in S["hero_b"])
    lb = "".join(f"<li>{x}</li>" for x in S["lock_b"])
    bb = "".join(f"<li>{x}</li>" for x in S["bk_b"])
    return f'''
<section class="hero grain"><div class="wrap hero-grid">
<div>
<h1>{S["hero_h1"]}</h1>
<p class="sub">{S["hero_sub"]}</p>
<ul>{bl}</ul>
<div class="cta-row"><a class="btn" href="{S["store"]}">{S["nav_download"]}</a><span class="cta-note">{S["hero_note"]}</span></div>
</div>
<div><img class="shot hero-shot" src="{shot(loc,1)}" alt="{S["hero_h1"]}"><div style="text-align:center;margin-top:8px"><span class="annot">{S["hero_annot"]}</span></div></div>
</div></section>

<section><div class="wrap">
<h2>{S["s2_h2"]}</h2>
<p class="lede">{S["s2_lede"]}</p>
<div class="grid c3">{s2}</div>
</div></section>

<section class="alt grain"><div class="wrap">
<h2>{S["s3_h2"]}</h2>
<div class="grid c3">{s3}</div></div></section>

<section><div class="wrap hero-grid">
<div><img class="shot" src="{shot(loc,4)}" alt=""></div>
<div>
<h2>{S["lock_h2"]}</h2>
<p class="lede">{S["lock_lede"]}</p>
<ul class="plain">{lb}</ul>
<p style="margin-top:18px"><a href="/features/face-id-lock/">{S["lock_l1"]} &rarr;</a> &nbsp;&middot;&nbsp; <a href="/features/offline-storage/">{S["lock_l2"]} &rarr;</a></p>
</div></div></section>

<section class="alt"><div class="wrap">
<h2>{S["exp_h2"]}</h2>
<p class="lede">{S["exp_lede"]}</p>
<div class="grid c3">{exp}</div></div></section>

<section><div class="wrap narrow">
<h2>{S["bk_h2"]}</h2>
<p class="lede">{S["bk_lede"]}</p>
<ul class="plain">{bb}</ul>
<p style="margin-top:18px"><a href="/docs/backup-your-vault/">{S["bk_link"]} &rarr;</a></p>
</div></section>

<section class="alt"><div class="wrap narrow faq">
<h2>{S["faq_h2"]}</h2>{faq}</div></section>

<section><div class="wrap">
<h2>{S["more_h2"]}</h2>
<div class="grid c2">{more}</div></div></section>

<section><div class="wrap">
<div class="final grain">
<h2>{S["final_h2"]}</h2>
<p>{S["final_p"]}</p>
<div class="cta-dl">
  <a class="btn" href="{S["store"]}">{S["nav_download"]}</a>
  <div class="qr"><img src="/assets/qr/{loc}.png" alt="QR"><span>{QR_CAP.get(loc,"")}</span></div>
</div>
</div></div></section>'''

def home_page(loc):
    S = i18n.L[loc]
    pre = "" if loc == "en" else f"/{loc}"
    path = pre + "/"
    alts = "\n".join(f'<link rel="alternate" hreflang="{c}" href="{BASE}{("" if c=="en" else "/"+c)}/">' for c in LOCS) + f'\n<link rel="alternate" hreflang="x-default" href="{BASE}/">'
    html = head(S["title"], S["desc"], path, img=shot(loc,3), hreflang=alts) + "\n" + nav_i18n(S, loc) + "\n" + home_html(loc) + "\n" + footer(S)
    out = os.path.join(ROOT, "index.html") if loc == "en" else os.path.join(ROOT, loc, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(html)
    print("wrote", out, len(html))

for _loc in LOCS:
    home_page(_loc)

# ============ keyword page builder ============
def kw_page(path, kicker, h1, lede, mock, sections, faqs, more, title, desc, cta_h, cta_p):
    s = f'''
<section class="hero grain"><div class="wrap hero-grid">
<div><div class="kicker">{kicker}</div><h1>{h1}</h1><p class="sub">{lede}</p>
<div class="cta-row">{store_btn()}<span class="cta-note">Free to download. iPhone and iPad.</span></div></div>
<div>{mock}</div></div></section>'''
    for (cls, wrap_cls, body) in sections:
        s += f'\n<section class="{cls}"><div class="wrap {wrap_cls}">{body}</div></section>'
    if faqs:
        f = "".join(f'<details><summary>{q}</summary><div class="a">{a}</div></details>' for q, a in faqs)
        s += f'\n<section class="alt"><div class="wrap narrow faq"><h2>Questions</h2>{f}</div></section>'
    cards = "".join(card(*c) for c in more)
    s += f'\n<section><div class="wrap"><h2>More ways people use Password &amp; ID Wallet</h2><div class="grid c2">{cards}</div></div></section>'
    s += f'''
<section><div class="wrap"><div class="final grain"><h2>{cta_h}</h2><p>{cta_p}</p>{store_btn()}</div></div></section>'''
    page(path, title, desc, s)

# ---- /id-vault-app ----
kw_page("/id-vault-app/", "ID vault app",
 "The ID vault app that keeps your identity documents on your phone",
 "A photo of your ID in the camera roll is not a vault. Password &amp; ID Wallet stores each document as a structured record: both sides photographed, number, holder, validity date and notes &mdash; behind Face ID, on your device.",
 phone_docs(),
 [("","", '''<h2>What an ID vault actually holds</h2><div class="grid c3">
 <div class="card"><h3>The images</h3><p>Front and back of the card, or the data page of a passport, attached to the record instead of lost in your gallery.</p></div>
 <div class="card"><h3>The fields</h3><p>Document type, number, owner, validity date and free notes. Copy the number straight into a form.</p></div>
 <div class="card"><h3>The lock</h3><p>Face ID on open and on return from background. Hand your phone to someone without opening the vault.</p></div></div>'''),
 ("alt","", '''<h2>When you reach for an ID vault</h2>
 <ol class="steps">
 <li><strong>Filling a booking form</strong> &mdash; passport number and expiry, copied from the vault in one tap.</li>
 <li><strong>Sending a copy to a landlord or hotel</strong> &mdash; pull the saved image, not a blurry gallery shot.</li>
 <li><strong>Replacing a lost wallet</strong> &mdash; every card number and issuer in one list.</li>
 <li><strong>Renewing on time</strong> &mdash; a reminder 30 days before the document expires.</li>
 </ol>'''),
 ("","", '''<h2>On-device, not on-server</h2><p class="lede">Cloud vaults trade one risk (your phone) for another (their servers, their staff, their breach). The ID vault keeps copies in your device's private storage. There is no account to breach. You decide where copies go, via your own encrypted export. <a href="/features/offline-storage/">Why on-device storage matters</a>.</p>''')],
 [("Is a photo of my ID safe in this app?","The photos and fields stay on your device, inside the app's private container, behind Face ID. Nothing is uploaded. <a href='%s'>Read the privacy policy</a>." % PRIV),
  ("Can I still use the app at the airport with no network?","Yes. Everything works offline, including search and copy."),
  ("What if my passport is about to expire?","Save the validity date and the vault reminds you 30 days before. <a href='/features/expiry-reminders/'>Expiry reminders</a>.")],
 [("/document-vault-app/","&#128218;","Document vault","Beyond IDs: certificates, policies and contracts."),
  ("/family-document-organizer/","&#128106;","Family documents","Track IDs for your spouse, parents and children."),
  ("/features/face-id-lock/","&#128274;","Face ID lock","How the vault opens only for you."),
  ("/features/encrypted-backup/","&#128190;","Encrypted backup","Move your vault to a new phone yourself.")],
 "ID vault app: store ID, passport and card scans on your iPhone",
 "Keep identity documents in a private ID vault on your device. Photos, numbers and expiry dates behind Face ID, with reminders before anything expires. No cloud, no account.",
 "Put your IDs in the vault tonight",
 "Photograph your passport and your ID card once. From then on, the number, the copy and the expiry date are one Face ID away.",
)

# ---- /document-vault-app ----
kw_page("/document-vault-app/", "Document vault",
 "A private document vault for the papers you cannot afford to lose",
 "Birth certificates, deeds, insurance policies, contracts, diplomas, medical records. A document vault keeps each one photographed, titled, dated and searchable &mdash; on your device, behind a lock.",
 phone_accounts(),
 [("","", '''<h2>What goes in a document vault</h2><div class="grid c3">
 <div class="card"><h3>Records that last a lifetime</h3><p>Birth and marriage certificates, deeds, wills, diplomas. You need them rarely and suddenly.</p></div>
 <div class="card"><h3>Papers with a date</h3><p>Insurance policies, passports, vehicle documents. Save the validity date, get the reminder.</p></div>
 <div class="card"><h3>Everything else</h3><p>Contracts, receipts that matter, medical records, tax documents. Categories and search keep them findable.</p></div></div>'''),
 ("alt","", '''<h2>Find it in seconds, not Sunday afternoons</h2>
 <p class="lede">Search matches the title, the number and your notes. Categories group the vault the way you think: documents, accounts, cards. The same search covers your logins, so one box answers &ldquo;where is my insurer's policy number&rdquo; and &ldquo;what's the wifi password&rdquo;.</p>
 <p><a href="/features/passwords-and-ids/">Passwords and IDs together</a> &nbsp;&middot;&nbsp; <a href="/blog/where-to-store-digital-copies-of-your-id/">Where should digital copies of your ID live? &rarr;</a></p>'''),
 ("","", '''<h2>A vault, not a folder</h2><p class="lede">A cloud folder is open whenever your account is open. A vault is closed until you unlock it, on one device you hold. Export an encrypted <strong>.pvault</strong> copy when you want redundancy on your own terms. <a href="/docs/backup-your-vault/">Backup guide</a>.</p>''')],
 [("Does the app upload my documents?","No. There is no server holding your files. Storage is on-device, and exports are encrypted files you create yourself."),
  ("How many documents can I store?","The free version holds a starter set; the paid version is unlimited. Pricing is shown in the App Store listing.")],
 [("/id-vault-app/","&#128179;","ID vault","Passports, licenses and cards, structured."),
  ("/family-document-organizer/","&#128106;","Family organizer","One vault for the household's papers."),
  ("/features/encrypted-backup/","&#128190;","Encrypted backup","Your copies, your drive."),
  ("/features/expiry-reminders/","&#9200;","Expiry reminders","Never discover an expired policy late.")],
 "Document vault app for iPhone: private storage for important papers",
 "A document vault app for the papers you cannot lose. Photos, categories, search and expiry reminders, stored on your device behind Face ID. No cloud, no account.",
 "Start the vault with three documents",
 "Pick the three papers you would panic to lose. Photograph them, save the dates, and stop keeping them in a drawer you never open.",
)

# ---- /subscription-tracker ----
kw_page("/subscription-tracker/", "Subscription tracker",
 "A subscription tracker that never asks for your bank login",
 "Bank-connected trackers find your subscriptions by opening your accounts. This one asks for nothing: you add each plan with its renewal date, and the vault reminds you before the next charge.",
 phone_accounts(),
 [("","", '''<h2>How it works</h2>
 <ol class="steps">
 <li><strong>Add a subscription</strong> &mdash; the name, the service, the renewal date. Netflix, iCloud+, Adobe, your gym, that app trial.</li>
 <li><strong>Keep it with its login</strong> &mdash; the account record holds the credentials you need when you go to cancel.</li>
 <li><strong>Get the reminder</strong> &mdash; a local notification before the renewal, while cancelling in time is still possible.</li>
 </ol>'''),
 ("alt","", '''<h2>The trade, stated plainly</h2><p class="lede">A tracker that reads your bank sees everything, including the things you forgot you signed up for. A manual tracker sees nothing &mdash; and only knows what you tell it. If you want the first kind, use a bank-connected app. If you want the second, this vault is built for it: <a href="/features/offline-storage/">nothing leaves the device</a>.</p>'''),
 ("","", '''<h2>One list of what charges next</h2><p class="lede">Every dated record &mdash; subscriptions, insurance renewals, passports, driver licenses &mdash; shares one reminder engine. Open the vault and see what renews next month, for the whole family. <a href="/features/expiry-reminders/">Expiry reminders</a>.</p>''')],
 [("Does it cancel subscriptions for me?","No. It tells you what renews and keeps the login you need to cancel it yourself."),
  ("Does it connect to my bank or email?","Never. No account, no permissions, no server. You add each subscription by hand."),
  ("Will it remind me about document expiry too?","Yes. The same reminders cover documents, cards and subscriptions. <a href='/features/expiry-reminders/'>How reminders work</a>.")],
 [("/id-vault-app/","&#128179;","ID vault","The identity half of the same vault."),
  ("/document-vault-app/","&#128218;","Document vault","Papers with dates that matter."),
  ("/features/expiry-reminders/","&#9200;","Expiry reminders","The engine behind every alert."),
  ("/family-document-organizer/","&#128106;","Family organizer","Track plans per family member.")],
 "Subscription tracker app for iPhone: renewals without bank access",
 "Track subscriptions and renewal dates in a private app. Reminders before each charge, stored on your device. No bank login, no account, no cloud.",
 "Write down what renews next month",
 "Five minutes with your card statement, and the surprise charges stop being surprises.",
)

# ---- /family-document-organizer ----
kw_page("/family-document-organizer/", "Family document organizer",
 "One vault for the whole family's documents",
 "Your passport, your spouse's license, your children's IDs, your parents' insurance cards. Password &amp; ID Wallet assigns each document to a family member, so the papers are organized by person &mdash; the way you actually need them.",
 phone_docs(),
 [("","", '''<h2>Members, not folders</h2><div class="grid c3">
 <div class="card"><h3>Assign owners</h3><p>Every document records who it belongs to: self, spouse, parents or children.</p></div>
 <div class="card"><h3>Filter per person</h3><p>Booking a flight? Pull up everyone's passport numbers and expiries in one pass.</p></div>
 <div class="card"><h3>Reminders that matter</h3><p>Children's passports expire on a short clock. The vault reminds you 30 days ahead.</p></div></div>'''),
 ("alt","", '''<h2>The emergency drawer, in your pocket</h2><p class="lede">Most families keep a box of copies &mdash; birth certificates, insurance policies, deeds, vaccination records. A vault does the same job and adds dates, search and a lock. Read the practical version: <a href="/blog/where-to-store-digital-copies-of-your-id/">where digital copies of your ID should live</a>.</p>'''),
 ("","", '''<h2>Kept on one device, backed up by you</h2><p class="lede">The family vault lives on your phone. Export an encrypted copy and keep it where the family keeps the important things. <a href="/features/encrypted-backup/">Encrypted backup</a>.</p>''')],
 [("Can other family members open the vault on their phones?","The vault is per-device with Face ID. Share an encrypted backup file to set up another device; each person's data stays local."),
  ("Is it safe to keep children's documents in an app?","It is stored the same way as your own: on-device, encrypted at rest by iOS, behind your lock. Nothing is uploaded.")],
 [("/id-vault-app/","&#128179;","ID vault","Structured copies of every ID."),
  ("/document-vault-app/","&#128218;","Document vault","Certificates, policies and deeds."),
  ("/subscription-tracker/","&#128197;","Subscription tracker","Family plans and renewal dates."),
  ("/features/expiry-reminders/","&#9200;","Expiry reminders","For every member's papers.")],
 "Family document organizer app: IDs and papers for everyone at home",
 "Organize passports, IDs, insurance and certificates by family member in one private vault. Owner fields, per-document reminders and encrypted backup on your iPhone.",
 "Get the family's papers in order this weekend",
 "Photograph each member's documents once. The next trip, claim or renewal stops being a scavenger hunt.",
)

# ============ feature pages ============
def feat(path, h1, lede, blocks, title, desc, back=("/features/","All features")):
    s = f'''
<section class="hero grain"><div class="wrap narrow pagehead">
<div class="crumb"><a href="/">Home</a> &rsaquo; <a href="{back[0]}">{back[1]}</a></div>
<h1>{h1}</h1><p class="sub">{lede}</p>
<div class="cta-row">{store_btn()}<span class="cta-note">Free to download. iPhone and iPad.</span></div>
</div></section>'''
    for b in blocks:
        cls, body = (b[1], b[2]) if len(b) == 3 else b
        s += f'\n<section class="{cls}"><div class="wrap">{body}</div></section>'
    s += f'''
<section><div class="wrap"><div class="final grain"><h2>Try it with one document</h2><p>Add the ID you use most. The feature above is live from the first record.</p>{store_btn()}</div></div></section>'''
    page(path, title, desc, s)

feat("/features/offline-storage/",
 "Everything stays on your device",
 "No account, no server, no sync. The vault's data lives in the app's private container on your iPhone or iPad &mdash; the same place iOS protects your own app data.",
 [("","", '<h2>What &ldquo;local only&rdquo; buys you</h2><div class="grid c3"><div class="card"><h3>No breach at the vendor</h3><p>There is no company database of your IDs to leak. The risk you keep is the risk you already manage: your phone.</p></div><div class="card"><h3>No account to lose</h3><p>No email, no password reset, no recovery question, no subscription to a cloud plan that changes terms.</p></div><div class="card"><h3>Works everywhere</h3><p>Planes, basements, borders. Search, copy, edit and add &mdash; all offline.</p></div></div>'),
 ("alt","", '<h2>What it costs you, honestly</h2><p class="lede">One device holds the vault, so a lost phone without a backup means losing the records. That is why the app ships with encrypted export: keep a <strong>.pvault</strong> copy on a drive you own. <a href="/docs/backup-your-vault/">Backup guide</a>. And if you want cloud sync as the default model, a cloud vault is a fine choice &mdash; this page is for people who would rather not.</p>'),
 ("", '<h2>Where the data physically is</h2><p class="lede">iOS gives every app a private storage container, sandboxed from other apps and encrypted at rest by the device key. The vault stores its database and your document photos there. Nothing is uploaded, and the app does not track you across other apps. <a href="%s">Privacy policy</a>.' % PRIV)],
 "On-device storage: a vault with no server | Password & ID Wallet",
 "Why local-only storage matters for IDs and passwords. No vendor database, no account, works offline, encrypted at rest by iOS. Encrypted export for redundancy.")

feat("/features/face-id-lock/",
 "Locked on open, locked on return",
 "Face ID guards the vault at the two moments it matters: when the app starts cold, and when you bring it back from the background after a call.",
 [("","", '<h2>The two doors</h2><div class="grid c2"><div class="card"><h3>Cold start</h3><p>Open the app and it asks before it shows anything. No preview, no cached screen.</p></div><div class="card"><h3>Back from background</h3><p>Switch away, take a call, come back &mdash; locked again. The classic leak of &ldquo;I left it open&rdquo; is closed.</p></div></div>'),
 ("alt","", '<h2>What the lock is not</h2><p class="lede">It is not a decoy vault, not a panic PIN, not protection against someone who already has your unlocked phone and your face. It is the same bar Apple sets for its own Wallet: fast, frictionless, and closed when you are not holding it. <a href="/features/offline-storage/">On-device storage</a> does the rest.</p>'),
 ("", '<h2>Passcode fallback</h2><p class="lede">Face ID with your device passcode underneath, the way iOS does it. No extra master password to forget, and no recovery email that could be read by anyone with your inbox.</p>')],
 "Face ID lock: how the vault opens only for you | Password & ID Wallet",
 "Face ID unlock on cold start and on return from background, with the device passcode as fallback. Fast biometric protection for IDs, passwords and subscriptions.")

feat("/features/expiry-reminders/",
 "A reminder before the renewal, not after",
 "Every dated record in the vault &mdash; passport, license, insurance, subscription &mdash; can raise a local notification 30 days before its date.",
 [("","", '<h2>What gets a date</h2><ul class="steps"><li><strong>Documents</strong> &mdash; validity date on each ID, passport, policy and certificate.</li><li><strong>Subscriptions</strong> &mdash; renewal date on each recurring plan.</li><li><strong>Cards</strong> &mdash; expiry on the card record, so renewals at the bank stop being surprises.</li></ul>'),
 ("alt","", '<h2>Local notifications, no email spam</h2><p class="lede">Reminders fire on the device, from the device. Nothing is scheduled on a server, because there is no server. Turn the volume down on your desk and the reminder still waits for you on your phone. <a href="/features/offline-storage/">On-device storage</a>.</p>'),
 ("", '<h2>One list of what comes next</h2><p class="lede">The badge on a record tells you what is close &mdash; &ldquo;Expires in 7 days&rdquo;. For a family vault, that list covers every member\'s passports in one screen. <a href="/family-document-organizer/">Family document organizer</a>.</p>')],
 "Expiry reminders for passports, IDs and subscriptions | Password & ID Wallet",
 "Local notifications 30 days before any document or subscription renews. Expiry badges, one upcoming list, per-family-member tracking. No server, no email.")

feat("/features/encrypted-backup/",
 "Back up on your terms: the .pvault file",
 "Export the whole vault as one encrypted file. Keep it wherever you keep the things that matter. Import it on a new device and choose how it lands.",
 [("","", '<h2>Four operations</h2><div class="grid c2"><div class="card"><h3>Export</h3><p>One encrypted <strong>.pvault</strong> file with your records and photos. Save it to Files, a drive, a disk.</p></div><div class="card"><h3>Import</h3><p>Load a .pvault file into the app on any iPhone or iPad you own.</p></div><div class="card"><h3>Merge</h3><p>Add a backup into an existing vault without duplicating what is already there.</p></div><div class="card"><h3>Replace</h3><p>Restore the vault to exactly what the file holds.</p></div></div>'),
 ("alt","", '<h2>A routine, not a chore</h2><p class="lede">Export once after you finish setting up, and once after any big change &mdash; a new baby\'s ID, a new passport. Two minutes. <a href="/docs/backup-your-vault/">The full backup guide</a> covers what to do first on a new phone.</p>')],
 "Encrypted backup: export and restore your vault (.pvault) | Password & ID Wallet",
 "Encrypted .pvault export, import, merge and replace. Back up IDs, passwords and subscriptions to a file you own, restore on a new iPhone in minutes.")

feat("/features/passwords-and-ids/",
 "Passwords and IDs in one app",
 "Password managers skip documents. Scanner apps skip logins. The vault treats both as the same job: your credentials, organized and on-device.",
 [("","", '<h2>What an account record holds</h2><p class="lede">Name, website, username, password, and notes. Matched brand icons make the list readable at a glance. Search covers titles, numbers and notes. Copy the username or the password in one tap, then paste wherever you need it.</p>'),
 ("alt","", '<h2>Why one app instead of two</h2><p class="lede">Cancelling a subscription needs both halves at once: the renewal date, and the login to the account that bills you. Booking travel needs the passport number and the airline login. Splitting these across two apps turns every errand into app-hopping. <a href="/subscription-tracker/">Subscription tracker</a> &nbsp;&middot;&nbsp; <a href="/id-vault-app/">ID vault</a>.</p>'),
 ("", '<h2>What it does not do</h2><p class="lede">It does not autofill web forms, does not generate passwords, does not sync across devices. It is a vault you read from and copy into place &mdash; deliberately offline, deliberately yours. If you need browser autofill, a cloud password manager is the right tool; this one is for the things a password manager was never built to hold.</p>')],
 "Passwords and IDs in one app: offline vault for logins and documents | Password & ID Wallet",
 "Store logins with brand icons, one-tap copy and search, next to your ID documents and subscriptions. One offline vault instead of two separate apps.")

# ---- features index ----
f_cards = "".join(card(*c) for c in [
 ("/features/offline-storage/","&#128274;","On-device storage","No account, no server, works offline. Your call on where copies go."),
 ("/features/face-id-lock/","&#128100;","Face ID lock","Locked on cold start and on return from background."),
 ("/features/expiry-reminders/","&#9200;","Expiry reminders","30 days before documents, cards and subscriptions renew."),
 ("/features/encrypted-backup/","&#128190;","Encrypted backup",".pvault export, import, merge and replace."),
 ("/features/passwords-and-ids/","&#128273;","Passwords and IDs together","Logins and documents in one structured vault."),
])
page("/features/", "Features: what Password & ID Wallet does | Password & ID Wallet",
 "On-device storage, Face ID lock, expiry reminders, encrypted .pvault backup, and passwords and IDs in one app. The feature set of Password & ID Wallet.",
 f'''
<section class="hero grain"><div class="wrap narrow pagehead">
<div class="crumb"><a href="/">Home</a> &rsaquo; Features</div>
<h1>Everything the vault does</h1><p class="sub">Five features, one idea: your important records, structured and locked, on a device you already trust.</p>
</div></section>
<section><div class="wrap"><div class="grid c2">{f_cards}</div></div></section>
<section class="alt"><div class="wrap"><h2>How people combine them</h2><div class="grid c2">
{card("/id-vault-app/","&#128179;","ID vault","Face ID lock + documents + reminders.")}
{card("/document-vault-app/","&#128218;","Document vault","Categories + search + backup.")}
{card("/subscription-tracker/","&#128197;","Subscription tracker","Accounts + renewal dates + reminders.")}
{card("/family-document-organizer/","&#128106;","Family organizer","Owner fields + per-member expiry.")}
</div></div></section>''')

# ============ docs ============
page("/docs/", "Documentation | Password & ID Wallet",
 "Guides for Password & ID Wallet: FAQ, backup and restore, deleting your data, privacy and terms.",
 f'''
<section class="hero grain"><div class="wrap narrow pagehead"><div class="crumb"><a href="/">Home</a> &rsaquo; Docs</div>
<h1>Documentation</h1><p class="sub">Short guides for the things you will want to know on day one.</p></div></section>
<section><div class="wrap"><div class="grid c2">
{card("/docs/faq/","&#10067;","FAQ","Cloud, backups, offline, privacy &mdash; the questions before downloading.")}
{card("/docs/backup-your-vault/","&#128190;","Backup &amp; restore","Export .pvault, import, merge or replace, and the routine that keeps you safe.")}
{card("/docs/delete-account/","&#129529;","Deleting your data","There is no account to delete. Here is what deleting the app does.")}
{card(PRIV,"&#128737;","Privacy policy","What the app collects: nothing. The full text.")}
{card(TERMS,"&#128220;","Terms of service","The agreement.")}
{card(MAIL,"&#9993;","Contact support","huangxiaohao7023@icloud.com &mdash; answered by the developer.")}
</div></div></section>''')

page("/docs/faq/", "FAQ | Password & ID Wallet",
 "Frequently asked questions: cloud sync, lost phones, offline use, privacy, backups and family sharing for Password & ID Wallet.",
 f'''
<section class="hero grain"><div class="wrap narrow pagehead"><div class="crumb"><a href="/">Home</a> &rsaquo; <a href="/docs/">Docs</a> &rsaquo; FAQ</div>
<h1>Questions, answered straight</h1></div></section>
<section><div class="wrap narrow faq">
<details open><summary>Does anything sync to the cloud?</summary><div class="a">No. There is no account and no server. Everything is stored in the app's private container on your device. Backups are files you export yourself. <a href="{PRIV}">Privacy policy</a>.</div></details>
<details><summary>What happens if I lose my phone?</summary><div class="a">Your data lives only on the device. This is why the backup guide exists: keep an exported <strong>.pvault</strong> copy on a drive you own, and restoring on a new phone takes minutes. <a href="/docs/backup-your-vault/">Backup &amp; restore</a>.</div></details>
<details><summary>Can the developer see my data?</summary><div class="a">No. The app has no server that receives your content. Nothing is uploaded, logged or analyzed. <a href="/docs/delete-account/">Deleting your data</a>.</div></details>
<details><summary>Does it work on Android?</summary><div class="a">No. Password &amp; ID Wallet is iPhone and iPad only.</div></details>
<details><summary>Is it a password manager?</summary><div class="a">Partly. It stores logins with one-tap copy and search, but it does not autofill web forms or sync across devices. Its other half is what most managers skip: ID documents, card photos, validity dates and family members. <a href="/features/passwords-and-ids/">Passwords and IDs together</a>.</div></details>
<details><summary>What does it cost?</summary><div class="a">The app is free to download with a starter set. The full vault unlocks in the app &mdash; see the App Store listing for current pricing and terms.</div></details>
<details><summary>How do reminders work?</summary><div class="a">Any record with a date can notify you 30 days before it, locally on your device. <a href="/features/expiry-reminders/">Expiry reminders</a>.</div></details>
</div></section>
<section><div class="wrap"><div class="final grain"><h2>Ready to look?</h2><p>The answers above are the whole design: local, locked, yours.</p>{store_btn()}</div></div></section>''')

page("/docs/backup-your-vault/", "Backup & restore your vault (.pvault) | Password & ID Wallet",
 "How to export an encrypted .pvault backup, import it on a new iPhone, and choose between merge and replace. The backup routine for Password & ID Wallet.",
 f'''
<section class="hero grain"><div class="wrap narrow pagehead"><div class="crumb"><a href="/">Home</a> &rsaquo; <a href="/docs/">Docs</a> &rsaquo; Backup</div>
<h1>Backup &amp; restore: the .pvault file</h1><p class="sub">A local vault is only as safe as your backup habit. This one takes two minutes.</p></div></section>
<section><div class="wrap narrow prose">
<h2>Export</h2><p>Open Settings in the app, choose <strong>Export Data</strong>, and save the encrypted <strong>.pvault</strong> file to the Files app, a folder, or a drive you own. The file contains your records and document photos, encrypted.</p>
<h2>Import on a new device</h2><ol class="steps">
<li>Install Password &amp; ID Wallet on the new iPhone or iPad.</li>
<li>Open Settings &rarr; <strong>Import Data</strong> and pick your .pvault file.</li>
<li>Choose <strong>Merge</strong> to add it to what is already there, or <strong>Replace all</strong> to restore exactly the backup.</li>
<li>Turn on Face ID lock and re-enable reminders for your dated records.</li></ol>
<h2>The routine</h2><p>Export once when the vault is set up, and once after any big change &mdash; a new passport, a new family member, a moved house. Two minutes, and the worst day becomes a fifteen-minute restore.</p>
<div class="card"><h3>What a .pvault is not</h3><p>It is not a cloud backup and not a live sync. It is a snapshot you own. Keep it somewhere that survives the phone: a disk, a private folder, a trusted drive.</p></div>
<p style="margin-top:18px"><a href="/features/encrypted-backup/">Why encrypted export</a> &nbsp;&middot;&nbsp; <a href="{MAIL}">Stuck? Write to support</a></p>
</div></section>''')

page("/docs/delete-account/", "Deleting your data | Password & ID Wallet",
 "There is no account to delete. What deleting the app does to your data, and how to keep a copy first.",
 f'''
<section class="hero grain"><div class="wrap narrow pagehead"><div class="crumb"><a href="/">Home</a> &rsaquo; <a href="/docs/">Docs</a> &rsaquo; Delete</div>
<h1>Deleting your data</h1></div></section>
<section><div class="wrap narrow prose">
<p>Password &amp; ID Wallet has no accounts. There is nothing on a server to delete, because nothing is on a server.</p>
<h2>To remove everything</h2><ol class="steps">
<li><strong>Optional &mdash; keep a copy:</strong> Settings &rarr; Export Data, and save the .pvault file. <a href="/docs/backup-your-vault/">Backup guide</a>.</li>
<li><strong>Remove the app:</strong> long-press the icon &rarr; Remove App &rarr; Delete App. iOS deletes the app's private container with it &mdash; records, photos and settings.</li>
<li><strong>Backups you exported</strong> are files you hold. Delete them wherever you kept them.</li></ol>
<p>If you want written confirmation that no data of yours exists on our side: there is none to confirm. The app never received your content. Questions: <a href="{MAIL}">huangxiaohao7023@icloud.com</a>.</p>
</div></section>''')

# ============ blog ============
page("/blog/", "Blog | Password & ID Wallet",
 "Practical guides on keeping IDs, documents and subscriptions in order, from the makers of Password & ID Wallet.",
 f'''
<section class="hero grain"><div class="wrap narrow pagehead"><div class="crumb"><a href="/">Home</a> &rsaquo; Blog</div>
<h1>The blog</h1><p class="sub">Short, practical answers about the things in your drawer and your accounts.</p></div></section>
<section><div class="wrap"><div class="grid c2">
{card("/blog/where-to-store-digital-copies-of-your-id/","&#128179;","Where should digital copies of your ID live?","Notes app, camera roll, cloud drive or password manager &mdash; what each option actually risks, and the boring right answer.")}
{card("/blog/passport-expiry-reminder/","&#9992;","The passport expiry trap","The six-month rule, kids' short passports, and a reminder system that survives a busy year.")}
{card("/blog/ssn-card-where-to-keep/","&#128179;","Where should your Social Security card be kept?","Wallet, home safe, bank box, cloud, or an on-device vault &mdash; what each option risks, and what to do after a theft.")}
{card("/blog/how-long-to-keep-tax-returns/","&#128196;","How long should you keep tax returns and supporting documents?","The IRS three-year, six-year and no-limit clocks, which papers inherit the return's clock, and what to keep longer &mdash; in one table.")}
{card("/blog/family-emergency-binder-checklist/","&#128203;","Family emergency binder checklist that actually gets used","What belongs in the binder, what must stay outside it, and how to keep it honest when the power is off and the road is closed.")}
{card("/blog/photograph-id-for-apartment-application/","&#128247;","Is It Safe to Photograph Your ID for an Apartment Application?","Who legitimately needs an ID photo in a rental process, how to send a watermarked minimum copy, and the fake-listing red flags that mean stop.")}
{card("/blog/where-to-keep-your-passport-when-not-traveling/","&#128706;","Where should you keep your passport when you're not traveling?","Wallet, glovebox, nightstand or a locked home spot &mdash; every option compared, the silent expiry trap, and the theft checklist.")}
{card("/blog/how-long-to-keep-medical-records/","&#129658;","How long to keep medical records? (US, UK & Australia rules)","What HIPAA really says, the NHS and NSW clocks, and the short list of health papers worth keeping for life.")}
{card("/blog/what-to-grab-first-in-a-house-fire-or-flood/","&#128293;","What to grab first in a house fire or flood: document priority list","What replaces in days, weeks, or never &mdash; the priority table, why the safe may not save your papers, and the 72-hour recovery order.")}
{card("/blog/scanning-vs-photographing-paper-records/","&#128247;","Scanning vs photographing paper records: what counts as a copy?","A sharp photo passes most everyday checks &mdash; and fails a short, knowable list. Where the IRS, courts and agencies draw the line, in one table.")}
{card("/blog/where-to-store-a-birth-certificate-safely-at-home/","&#128196;","How to store a birth certificate safely at home","Certified vs informational copies, every storage option compared, and what replacement looks like when the paper is gone.")}
{card("/blog/how-long-to-keep-car-titles-deeds-and-insurance-paperwork/","&#128663;","How long to keep car titles, deeds, and insurance paperwork?","Which papers inherit the tax clock, which live as long as the car or the house, and which are safe to shred once the claim is paid.")}
{card("/blog/identity-theft-after-a-stolen-wallet/","&#128274;","Identity theft after a stolen wallet: the paperwork trail","The FTC report, the freeze, the disputes &mdash; who to contact first, what proof each step needs, and the order that holds up.")}
{card("/blog/can-a-digital-copy-replace-the-paper-rules-by-country/","&#128214;","Can a digital copy replace the paper? Rules by country","What passes in place of an original in the US, UK, EU, Australia and Canada &mdash; certified copies, eIDAS wallets, and the moments a scan never counts.")}
{card("/blog/should-you-keep-your-will-at-home-or-with-a-lawyer/","&#128220;","Should you keep your will at home or with a lawyer?","Lawyer's desk, home safe, bank box or the probate court's own vault &mdash; a missing original can be read as a cancelled will, so the spot matters more than the lock.")}
{card("/blog/when-can-you-shred-bank-statements-and-pay-stubs/","&#9986;","When can you shred bank statements and pay stubs?","Which month closes the IRS clock, which paper outlives the tax year, and how to destroy the rest so dumpster divers cannot rebuild your identity.")}
{card("/blog/digital-legacy-what-your-family-needs-if-you-die-suddenly/","&#128101;","What Does Your Family Need If You Die Suddenly?","Death certificates, SSA timing, the credit-bureau notice, and the one list that saves your family months of guesswork.")}
{card("/blog/how-to-organize-scanned-documents-in-10-seconds/","&#128193;","How to organize scanned documents so you find them in 10 seconds","Naming, folders, OCR and one rule per document type &mdash; a system where any scan turns up in ten seconds, on one device.")}
{card("/blog/where-to-store-car-title-and-deed-safe-vs-bank-box/","&#128663;","Where to store car title and deed: safe vs bank box","Home safe or bank box? Which paper the DMV cannot replace in a minute, what happens to a box after a death, and the six storage options compared.")}
{card("/blog/how-long-to-keep-employment-records-after-quitting/","&#128188;","How long to keep employment records after quitting?","Pay stubs, W-2s, contracts and 401(k) statements: which clocks apply after you leave, what your old employer must keep, and the short list worth keeping for life.")}
{card("/blog/divorce-securing-your-documents-before-the-lawyers-move/","&#9878;","Divorce: how to secure your documents before the lawyers move","Which records to copy before a split starts, originals versus scans, where each one belongs, and why shared drawers and family clouds fail when a marriage ends.")}
{card("/blog/emailing-your-passport-to-yourself/","&#128706;","Emailing your passport to yourself: why it's a bad habit","What a mailbox copy really is: server-side clones, reset-hub risk and forwards you cannot recall &mdash; plus the safer places a passport scan can live.")}
{card("/blog/safe-deposit-box-insurance-policies/","&#127974;","Is a safe deposit box the right place for your insurance policies?","The box protects paper you rarely need and can hide paper you need on your worst day &mdash; what the dec page is, who can open a box after a death, and the setup that works during a claim.")}
{card("/blog/moving-house-sensitive-documents-pack-or-scan/","&#128230;","Moving house with sensitive documents: pack or scan?","Which papers ride in your carry bag, which can travel as scans, and why the mover's truck is the worst place for a birth certificate.")}
{card("/blog/where-to-keep-medical-records-and-vaccination-cards/","&#129658;","Where to keep medical records and vaccination cards (2026)","Which papers are proof and which are working tools, a safe-vs-box-vs-phone comparison table, and a nine-step home storage checklist you can copy.")}
{card("/blog/newborn-documents-to-create-and-store/","&#128118;","New baby: the documents to create and store from day one (2026)","The four papers a newborn actually needs, who issues each, the filing windows that quietly expire, and a 12-item printable paperwork checklist.")}
{card("/blog/keeping-adoption-and-citizenship-papers-safe/","&#128101;","Keeping Adoption and Citizenship Papers Safe (2026)","Which spot survives fire, theft and a move for each paper &mdash; decree, amended birth certificate, CRBA, citizenship certificate &mdash; who can replace each one, and a copyable replacement checklist.")}
{card("/blog/where-to-store-child-documents-for-college-applications/","&#127891;","Where to store your child's documents for college applications (2026)","Which papers the application pack actually needs, who issues each, a safe-vs-box-vs-phone risk table, and a one-page copyable document-pack checklist.")}
{card("/blog/what-to-do-with-deceased-parents-paperwork/","&#128220;","What to do with deceased parents' paperwork (2026)","Certified copies to order, what passes outside probate, the SSA and credit-bureau notices, what to keep and what to shred &mdash; plus a copyable 30-day checklist.")}
{card("/blog/how-long-to-keep-mortgage-statements/","&#127968;","How long to keep mortgage statements and closing documents (2026)","Which papers outlive the loan, why payoff is not the finish line, an 8-row retention table, and a copyable keep-or-shred quick check.")}
{card("/blog/how-long-to-keep-brokerage-statements/","&#128200;","How long to keep brokerage and investment statements (2026)","The IRS clock, the cost-basis trap, and a 9-row keep-or-shred table for confirmations, 1099s, IRA and crypto papers.")}
{card("/blog/how-long-to-keep-insurance-policies-after-a-claim/","&#128737;","How long to keep insurance policies after a claim or lapse (2026)","The tax clock, the state dispute window and the date-of-loss trap &mdash; a keep-or-shred table for auto, home, health, life and disability papers.")}
{card("/blog/wet-documents-after-a-burst-pipe/","&#128167;","What do you do with wet documents after a burst pipe? (2027)","The 48-hour freeze-or-dry call, what fuses into a brick, which papers replace in days and which never &mdash; plus a copyable salvage checklist.")}
</div></div></section>''')

page("/blog/where-to-store-digital-copies-of-your-id/", "Where should digital copies of your ID live? | Password & ID Wallet",
 "Notes app, camera roll, cloud drive, password manager or an offline vault: what each option risks when you keep scans of your ID, passport and cards.",
 f'''
<section class="hero grain"><div class="wrap narrow pagehead"><div class="crumb"><a href="/">Home</a> &rsaquo; <a href="/blog/">Blog</a></div>
<h1>Where should digital copies of your ID live?</h1><p class="sub">You already have them somewhere. This is the audit.</p></div></section>
<section><div class="wrap narrow prose">
<p>Almost everyone has a photo of their ID card. It went there for one reason &mdash; someone asked for a copy &mdash; and stayed because moving it felt like work. Here is what each hiding place actually costs.</p>
<h3>The camera roll</h3><p>Your most sensitive images sit in the least protected place on the phone. Anyone holding your unlocked phone can scroll to them. Shared photo albums can quietly include them. Screenshots of chats include them. <strong>Fix:</strong> take them out of the gallery and into something with its own lock.</p>
<h3>Notes app, locked notes</h3><p>Apple's locked notes are genuinely encrypted and convenient. Two limits: a locked note is still one search away from your inbox password habits, and notes were not built for structure &mdash; no expiry dates, no reminders, no owner field for a family's documents.</p>
<h3>Cloud drive (Google Drive, Dropbox, iCloud)</h3><p>Convenient and sync-ready, and every breach headline about identity theft starts here. A cloud account is only as strong as its weakest login, and the copies exist on every device signed into it. If you must use a drive, encrypt the file itself first &mdash; a folder of ID photos is a burglar's kit.</p>
<h3>A password manager's secure notes</h3><p>A decent middle ground for text: passport number, card numbers. But photos of both sides of a card, organized by family member with expiry reminders, is not what form-filling tools were built for.</p>
<h3>The boring right answer</h3><p>A document vault on your phone: images and fields together, locked with Face ID, nothing uploaded, dates that remind you, and an encrypted file you export as the backup. That is the shape of <a href="/document-vault-app/">Password &amp; ID Wallet</a> &mdash; which is, transparently, the app this blog belongs to. The advice holds either way: <strong>get the ID photos out of the camera roll.</strong></p>
<div class="card"><h3>Five-minute move</h3><ol class="steps"><li>Add each ID to the vault: photo of both sides, number, validity date, owner.</li><li>Check the vault shows it correctly.</li><li>Delete the loose photos from the gallery &mdash; including Recently Deleted.</li><li>Export a .pvault backup and keep it somewhere that survives the phone. <a href="/docs/backup-your-vault/">Guide</a>.</li></ol></div>
<p style="margin-top:14px"><em>Related:</em> <a href="/id-vault-app/">ID vault app</a> &nbsp;&middot;&nbsp; <a href="/features/offline-storage/">on-device storage</a> &nbsp;&middot;&nbsp; <a href="/blog/passport-expiry-reminder/">the passport expiry trap</a></p>
</div></section>
<section><div class="wrap"><div class="final grain"><h2>Move them tonight</h2><p>Three documents, ten minutes, one less thing loose on your phone.</p>{store_btn()}</div></div></section>''')

page("/blog/passport-expiry-reminder/", "The passport expiry trap | Password & ID Wallet",
 "The six-month rule, children's five-year passports, and a reminder system that actually catches expiries before a trip is booked.",
 f'''
<section class="hero grain"><div class="wrap narrow pagehead"><div class="crumb"><a href="/">Home</a> &rsaquo; <a href="/blog/">Blog</a></div>
<h1>The passport expiry trap</h1><p class="sub">Nobody plans to be the family stuck at check-in. It just happens on a date nobody watched.</p></div></section>
<section><div class="wrap narrow prose">
<h3>The rule nobody reads until the gate</h3><p>Many countries require your passport to be valid for <strong>six months beyond your entry date</strong>, not just during the trip. A passport that looks &ldquo;fine&rdquo; for a March holiday can be a denied boarding for the same trip in September. The real deadline is earlier than the printed one.</p>
<h3>Children expire faster</h3><p>Most countries issue children's passports for five years, adults' for ten. A family that renewed together in 2021 has an adult passport good until 2031 and a child's that died in 2026. The family calendar usually only remembers one of them.</p>
<h3>Why reminders fail</h3><p>A calendar alert set once gets snoozed into silence. A reminder attached to the document itself works, because it lives where you look: the record you open when you book the flight. The pattern that holds:</p>
<ol class="steps">
<li><strong>Save the date at issue</strong> &mdash; when the passport arrives, photograph the data page and store the expiry date with it.</li>
<li><strong>Let the document remind you</strong> &mdash; 30 days before the date, and again when you book anything international.</li>
<li><strong>Track the whole family in one list</strong> &mdash; each member's passport, its own expiry, its own alert.</li>
</ol>
<p>This is exactly what the <a href="/features/expiry-reminders/">expiry reminders</a> in <a href="/family-document-organizer/">Password &amp; ID Wallet</a> do &mdash; local notifications, no email, nothing uploaded. If you keep passports in a drawer of paper copies instead: write the dates on the cover in pen. The reminder still has to live somewhere you will look.</p>
<p style="margin-top:14px"><em>Related:</em> <a href="/blog/where-to-store-digital-copies-of-your-id/">where ID copies should live</a> &nbsp;&middot;&nbsp; <a href="/id-vault-app/">ID vault app</a></p>
</div></section>
<section><div class="wrap"><div class="final grain"><h2>Check the dates this week</h2><p>Every passport in the house, photographed, dated, reminded. Twenty minutes, once a decade of stress cancelled.</p>{store_btn()}</div></div></section>''')

# ============ sitemap / robots ============
paths = ["/","/zh-hans/","/zh-hant/","/ja/","/de/","/fr/","/es/","/id-vault-app/","/document-vault-app/","/subscription-tracker/","/family-document-organizer/",
 "/features/","/features/offline-storage/","/features/face-id-lock/","/features/expiry-reminders/","/features/encrypted-backup/","/features/passwords-and-ids/",
 "/docs/","/docs/faq/","/docs/backup-your-vault/","/docs/delete-account/",
 "/blog/","/blog/where-to-store-digital-copies-of-your-id/","/blog/passport-expiry-reminder/",
 "/blog/ssn-card-where-to-keep/","/blog/how-long-to-keep-tax-returns/","/blog/family-emergency-binder-checklist/","/blog/photograph-id-for-apartment-application/","/blog/where-to-keep-your-passport-when-not-traveling/","/blog/how-long-to-keep-medical-records/","/blog/what-to-grab-first-in-a-house-fire-or-flood/","/blog/scanning-vs-photographing-paper-records/","/blog/where-to-store-a-birth-certificate-safely-at-home/","/blog/how-long-to-keep-car-titles-deeds-and-insurance-paperwork/","/blog/identity-theft-after-a-stolen-wallet/","/blog/can-a-digital-copy-replace-the-paper-rules-by-country/","/blog/should-you-keep-your-will-at-home-or-with-a-lawyer/","/blog/when-can-you-shred-bank-statements-and-pay-stubs/","/blog/digital-legacy-what-your-family-needs-if-you-die-suddenly/","/blog/how-to-organize-scanned-documents-in-10-seconds/","/blog/where-to-store-car-title-and-deed-safe-vs-bank-box/","/blog/how-long-to-keep-employment-records-after-quitting/","/blog/divorce-securing-your-documents-before-the-lawyers-move/","/blog/emailing-your-passport-to-yourself/","/blog/safe-deposit-box-insurance-policies/","/blog/moving-house-sensitive-documents-pack-or-scan/","/blog/where-to-keep-medical-records-and-vaccination-cards/","/blog/newborn-documents-to-create-and-store/","/blog/keeping-adoption-and-citizenship-papers-safe/","/blog/where-to-store-child-documents-for-college-applications/","/blog/what-to-do-with-deceased-parents-paperwork/","/blog/how-long-to-keep-mortgage-statements/","/blog/how-long-to-keep-brokerage-statements/","/blog/how-long-to-keep-insurance-policies-after-a-claim/","/blog/wet-documents-after-a-burst-pipe/"]
open(os.path.join(ROOT,"sitemap.xml"),"w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(f"  <url><loc>{BASE}{p}</loc><lastmod>2026-12-02</lastmod></url>" for p in paths) + "\n</urlset>\n")
open(os.path.join(ROOT,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
print("sitemap+robots done,", len(paths), "urls")
