"""Localized equivalents of existing, independent feature/help pages.
English originals retain body markup except a language switch and reciprocal hreflang.
"""
import pathlib,json,html,re,xml.etree.ElementTree as ET
from growth_guides import BASE,LOCALES,indexpath,locpath,homepage,esc
PATHS={
 "01":("id-vault-app/","replacement-card-record-checklist",["document.owner","document.validity"]),
 "02":("document-vault-app/","prepare-insurance-policy-reference",["document.owner","document.validity"]),
 "03":("subscription-tracker/","subscription-renewal-audit",[]),
 "04":("family-document-organizer/","membership-card-renewal-checklist",["document.owner"]),
 "05":("features/offline-storage/","home-wifi-router-logins",[]),
 "06":("features/face-id-lock/","review-account-recovery-email",["settings.faceid.title"]),
 "07":("features/expiry-reminders/","document-expiry-date-calculator",["document.validity"]),
 "08":("features/encrypted-backup/","replacement-card-record-checklist",["settings.export","settings.import"]),
 "09":("features/passwords-and-ids/","multiple-logins-same-website",[]),
 "10":("docs/faq/","close-unused-online-accounts",["settings.membership.upgrade"]),
 "11":("docs/backup-your-vault/","review-account-recovery-email",["settings.export","settings.import","settings.import.merge","settings.import.replace"]),
 "12":("docs/delete-account/","close-unused-online-accounts",[])
}
HEAD={
'en':("Features and help","Important limits"),'de':("Funktionen und Hilfe","Wichtige Grenzen"),'ja':("機能とヘルプ","注意点"),'fr':("Fonctions et aide","Limites importantes"),'es':("Funciones y ayuda","Límites importantes"),'zh-hans':("功能和使用帮助","注意事项"),'zh-hant':("功能與使用說明","注意事項"),'pt-br':("Recursos e ajuda","Limites importantes"),'it':("Funzionalità e guida","Limiti importanti"),'ko':("기능 및 도움말","주의사항"),'nl':("Functies en hulp","Belangrijke beperkingen"),'cs':("Funkce a nápověda","Důležitá omezení"),'tr':("Özellikler ve yardım","Önemli sınırlar"),'sv':("Funktioner och hjälp","Viktiga begränsningar"),'da':("Funktioner og hjælp","Vigtige begrænsninger"),'nb':("Funksjoner og hjelp","Viktige begrensninger"),'fi':("Ominaisuudet ja ohjeet","Tärkeät rajoitukset"),'pl':("Funkcje i pomoc","Ważne ograniczenia"),'hu':("Funkciók és súgó","Fontos korlátozások"),'hr':("Značajke i pomoć","Važna ograničenja"),'id':("Fitur dan bantuan","Batasan penting"),'ar':("الميزات والمساعدة","حدود مهمة"),'he':("תכונות ועזרה","מגבלות חשובות")}
ENTITLES=["ID vault","Document vault","Subscription tracker","Family document organizer","On-device storage","Face ID lock","Expiry reminders","Backup file","Passwords and IDs","FAQ","Backup and restore","Deleting local data"]
def path_for(code,lang):return ("/" if lang=="en" else "/"+lang+"/")+PATHS[code][0]
def feature_generate(root):
 root=pathlib.Path(root)
 content=json.loads((root/"feature-localizations.json").read_text())
 ui=json.loads((root/"feature-ui-labels.json").read_text())
 guides=json.loads((root/"growth-guides.json").read_text())
 assert set(content)==set(LOCALES)-{"en"} and set(ui)==set(LOCALES)
 paths=[]
 for code,(original,related,ui_keys) in PATHS.items():
  alt="\n".join(f'<link data-growth-feature="1" rel="alternate" hreflang="{l}" href="{BASE}{path_for(code,l)}">' for l in LOCALES)
  alt+=f'\n<link data-growth-feature="1" rel="alternate" hreflang="x-default" href="{BASE}{path_for(code,"en")}">'
  switch=" · ".join(f'<a href="{path_for(code,l)}" hreflang="{l}" lang="{l}">{esc(v[0])}</a>' for l,v in LOCALES.items())
  orig=root/original/"index.html"
  text=orig.read_text()
  # Do not rewrite an existing English page if its language links are already current.
  language_section=f'<section id="feature-language-switch"><div class="wrap"><h2>Languages</h2><p>{switch}</p></div></section>'
  if alt not in text or language_section not in text:
   text=re.sub(r'\n?<link data-growth-feature="1"[^>]*>', '',text)
   text=re.sub(r'<section id="feature-language-switch">.*?</section>','',text,flags=re.S)
   assert "</head>" in text and "<footer>" in text
   text=text.replace("</head>","\n"+alt+"\n</head>",1).replace("<footer>",language_section+"<footer>",1)
   orig.write_text(text)
  for lang,strings in content.items():
   title,lead,operation,limit=strings[code]
   native,home,guideslabel,steps,example,applabel,sourcelabel,relatedlabel,download=LOCALES[lang]
   features,limits=HEAD[lang];path=path_for(code,lang)
   buttons=" · ".join(esc(ui[lang][k]) for k in ui_keys)
   ui_html=f'<p><strong>{esc(steps)}:</strong> {buttons}</p>' if buttons else ''
   linked_feature={"06":"05","08":"11","10":"11","11":"08","12":"11"}.get(code)
   relurl=path_for(linked_feature,lang) if linked_feature else locpath(related,lang)
   alt_related=content[lang][linked_feature][0] if linked_feature else guides[related][lang][0]
   dir='rtl' if lang in ('ar','he') else 'ltr'
   htmltext=f'''<!doctype html><html lang="{lang}" dir="{dir}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)} | Password &amp; ID Wallet</title><meta name="description" content="{esc(lead)}"><link rel="canonical" href="{BASE}{path}">{alt}<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(lead)}"><meta property="og:url" content="{BASE}{path}"><link rel="stylesheet" href="/assets/style.css?v=5"><link rel="icon" href="/assets/app-icon.png"><style>main{{max-width:720px;margin:auto;padding:24px 20px 48px;overflow-wrap:anywhere}}h1{{font-size:clamp(1.8rem,5vw,2.8rem);line-height:1.2}}h2{{font-size:1.4rem;margin-top:26px}}.langlinks{{line-height:2}}</style></head><body><main><nav><a href="{homepage(lang)}">{home}</a> · <a href="{indexpath(lang)}#localized-features">{features}</a></nav><h1>{esc(title)}</h1><p>{esc(lead)}</p><h2>{steps}</h2><p>{esc(operation)}</p>{ui_html}<h2>{limits}</h2><p>{esc(limit)}</p><h2>{guideslabel}</h2><p><a href="{relurl}">{esc(alt_related)}</a></p><p><a href="https://apps.apple.com/app/id6793384013">{download}</a></p><p class="langlinks">{switch}</p></main></body></html>'''
   dest=root/path.strip("/")/"index.html";dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(htmltext,encoding='utf-8');paths.append(path)
 for lang in LOCALES:
  f=root/indexpath(lang).strip("/")/"index.html"
  txt=f.read_text()
  links="".join(f'<li><a href="{path_for(code,lang)}">{esc(ENTITLES[int(code)-1] if lang=="en" else content[lang][code][0])}</a></li>' for code in PATHS)
  section=f'<section id="localized-features"><h2>{HEAD[lang][0]}</h2><ul>{links}</ul></section>'
  if '<section id="localized-features">' in txt:txt=re.sub(r'<section id="localized-features">.*?</section>',section,txt,flags=re.S)
  else:txt=txt.replace("</main>",section+"</main>",1)
  f.write_text(txt)
 sitemap=root/"sitemap.xml";xml=sitemap.read_text();ns={"s":"http://www.sitemaps.org/schemas/sitemap/0.9"}
 old={n.text for n in ET.fromstring(xml).findall("s:url/s:loc",ns)}
 extra=[f'  <url><loc>{BASE}{p}</loc><lastmod>2026-12-29</lastmod></url>' for p in paths if BASE+p not in old]
 if extra:sitemap.write_text(xml.replace("</urlset>","\n"+"\n".join(extra)+"\n</urlset>"))
 return paths
if __name__=='__main__':print(len(feature_generate(pathlib.Path(__file__).parent)))
