"""Localized, individually edited user guides. Append to existing site only."""
import html, json, pathlib, xml.etree.ElementTree as ET
from growth_tools import tool
BASE="https://wallet.haoapps.tech"
LOCALES={
"en":("English","Home","Practical guides","Steps","Example","How the app helps","Source","Related feature","Download on the App Store"),
"de":("Deutsch","Startseite","Anleitungen","Schritte","Beispiel","So hilft die App","Quelle","Passende Funktion","Im App Store laden"),
"ja":("日本語","ホーム","使い方ガイド","手順","入力例","アプリでできること","出典","関連機能","App Storeで入手"),
"fr":("Français","Accueil","Guides pratiques","Étapes","Exemple","Ce que permet l’app","Source","Fonction associée","Télécharger sur l’App Store"),
"es":("Español","Inicio","Guías prácticas","Pasos","Ejemplo","Cómo ayuda la aplicación","Fuente","Función relacionada","Descargar en App Store"),
"zh-hans":("简体中文","首页","实用指南","操作步骤","示例","密码证件夹能做什么","参考来源","相关功能","在 App Store 下载"),
"zh-hant":("繁體中文","首頁","實用指南","操作步驟","範例","密碼證件夾能做什麼","參考來源","相關功能","在 App Store 下載"),
"pt-br":("Português (Brasil)","Início (em inglês)","Guias práticos","Passos","Exemplo","Como o aplicativo ajuda","Fonte","Recurso relacionado (em inglês)","Baixar na App Store"),
"it":("Italiano","Home (in inglese)","Guide pratiche","Passaggi","Esempio","Come aiuta l’app","Fonte","Funzione correlata (in inglese)","Scarica dall’App Store"),
"ko":("한국어","홈(영어)","사용 안내","단계","예시","앱의 기능","출처","관련 기능(영어)","App Store에서 다운로드"),
"nl":("Nederlands","Home (Engels)","Praktische handleidingen","Stappen","Voorbeeld","Wat de app doet","Bron","Gerelateerde functie (Engels)","Download in de App Store"),
"cs":("Čeština","Domů (anglicky)","Praktické návody","Postup","Příklad","Jak aplikace pomáhá","Zdroj","Související funkce (anglicky)","Stáhnout v App Storu"),
"tr":("Türkçe","Ana sayfa (İngilizce)","Pratik rehberler","Adımlar","Örnek","Uygulama nasıl yardımcı olur","Kaynak","İlgili özellik (İngilizce)","App Store’dan indirin"),
"sv":("Svenska","Startsida (engelska)","Praktiska guider","Steg","Exempel","Så hjälper appen","Källa","Relaterad funktion (engelska)","Hämta i App Store"),
"da":("Dansk","Forside (engelsk)","Praktiske vejledninger","Trin","Eksempel","Sådan hjælper appen","Kilde","Relateret funktion (engelsk)","Hent i App Store"),
"nb":("Norsk bokmål","Forside (engelsk)","Praktiske veiledninger","Trinn","Eksempel","Slik hjelper appen","Kilde","Relatert funksjon (engelsk)","Last ned i App Store"),
"fi":("Suomi","Etusivu (englanniksi)","Käytännön oppaat","Vaiheet","Esimerkki","Näin sovellus auttaa","Lähde","Liittyvä toiminto (englanniksi)","Lataa App Storesta"),
"pl":("Polski","Strona główna (po angielsku)","Praktyczne poradniki","Kroki","Przykład","Jak aplikacja pomaga","Źródło","Powiązana funkcja (po angielsku)","Pobierz z App Store"),
"hu":("Magyar","Kezdőlap (angolul)","Gyakorlati útmutatók","Lépések","Példa","Hogyan segít az alkalmazás","Forrás","Kapcsolódó funkció (angolul)","Letöltés az App Store-ból"),
"hr":("Hrvatski","Početna (engleski)","Praktični vodiči","Koraci","Primjer","Kako aplikacija pomaže","Izvor","Povezana funkcija (engleski)","Preuzmite u App Storeu"),
"id":("Bahasa Indonesia","Beranda (bahasa Inggris)","Panduan praktis","Langkah","Contoh","Cara aplikasi membantu","Sumber","Fitur terkait (bahasa Inggris)","Unduh di App Store"),
"ar":("العربية","الصفحة الرئيسية (بالإنجليزية)","أدلة عملية","الخطوات","مثال","كيف يساعد التطبيق","المصدر","ميزة ذات صلة (بالإنجليزية)","تنزيل من App Store"),
"he":("עברית","בית (באנגלית)","מדריכים מעשיים","שלבים","דוגמה","איך האפליקציה עוזרת","מקור","תכונה קשורה (באנגלית)","הורדה מ-App Store")
}
def indexpath(loc): return ("/" if loc=="en" else "/"+loc+"/")+"guides/"
def locpath(slug, loc): return indexpath(loc)+slug+"/"
def homepage(loc): return "/"+loc+"/" if loc in ("de","ja","fr","es","zh-hans","zh-hant") else "/"
def esc(t): return html.escape(t,quote=True)
def generate(root):
    root=pathlib.Path(root)
    data=json.loads((root/"growth-guides.json").read_text())
    paths=[]
    cards=[]
    modified={}
    for slug, item in data.items():
        for lang, labels in LOCALES.items():
            native,home,guides,steps,example,app,source,related,download=labels
            title,desc,intro,bullets,ex,about=item[lang]
            path=locpath(slug,lang)
            reference=item["source"]
            if reference=="https://support.apple.com/en-us/118428":
                reference="https://support.apple.com/"+{"pt-br":"pt-br","it":"it-it","ko":"ko-kr","nl":"nl-nl"}.get(lang,"en-us")+"/118428"
            alternates="\n".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{locpath(slug,l)}">' for l in LOCALES)
            alternates+=f'\n<link rel="alternate" hreflang="x-default" href="{BASE}{locpath(slug,"en")}">'
            langlinks=" · ".join(f'<a href="{locpath(slug,l)}" hreflang="{l}" lang="{l}">{esc(v[0])}</a>' for l,v in LOCALES.items())
            choices=[(k,v) for k,v in data.items() if k!=slug]
            if item.get("expansion"):
                selections=item["related_guides"]
                assert len(selections)==3 and len(set(selections))==3 and slug not in selections
                choices=[(k,data[k]) for k in selections]
            siblings="".join(f'<li><a href="{locpath(k,lang)}">{esc(v[lang][0])}</a></li>' for k,v in choices[:3])
            body=f'''<!doctype html><html lang="{lang}" dir="{"rtl" if lang in ("ar","he") else "ltr"}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} | Password &amp; ID Wallet</title>
<meta name="description" content="{esc(desc)}"><link rel="canonical" href="{BASE}{path}">{alternates}
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{BASE}{path}">
<link rel="stylesheet" href="/assets/style.css?v=5"><link rel="icon" href="/assets/app-icon.png">
<style>.guide {{max-width:720px;margin:auto;padding:30px 20px 48px;overflow-wrap:anywhere}}.guide h1{{font-size:clamp(1.9rem,5vw,3rem);line-height:1.15}}.guide h2{{font-size:1.4rem;margin-top:30px}}.guide li{{margin-bottom:10px}}.guide nav{{margin:18px 0}}.guide .langlinks{{line-height:2}}.guide a{{text-decoration:underline}}</style></head>
<body><main class="guide"><nav><a href="{homepage(lang)}">{home}</a> · <a href="{indexpath(lang)}">{guides}</a></nav><h1>{esc(title)}</h1><p>{esc(desc)}</p><p>{esc(intro)}</p>{tool(slug,lang)}
<h2>{steps}</h2><ol>{"".join(f"<li>{esc(x)}</li>" for x in bullets)}</ol>
<h2>{example}</h2><p>{esc(ex)}</p><h2>{app}</h2><p>{esc(about)}</p><p><a href="{item["related"]}">{related}</a> · <a href="https://apps.apple.com/app/id6793384013">{download}</a></p>
{f'<p><a href="{esc(reference)}">{source}</a></p>' if reference else ''}<h2>{guides}</h2><ul>{siblings}</ul>
<p class="langlinks">{langlinks}</p></main></body></html>'''
            dest=root/path.strip("/")/"index.html";dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(body,encoding="utf-8")
            paths.append(path)
            modified[path]=item.get("lastmod","2026-12-29")
        if item.get("expansion"):
            cards.append(f'<li><a href="{locpath(slug,"en")}">{esc(item["en"][0])}</a></li>')
        else:
            cards.append("<li>"+esc(item["en"][0])+" — "+" · ".join(f'<a href="{locpath(slug,l)}" hreflang="{l}" lang="{l}">{esc(v[0])}</a>' for l,v in LOCALES.items())+"</li>")
    for lang,labels in LOCALES.items():
        native,home,guides,steps,example,app,source,related,download=labels
        path=indexpath(lang)
        alternates="\n".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}{indexpath(l)}">' for l in LOCALES)+f'\n<link rel="alternate" hreflang="x-default" href="{BASE}{indexpath("en")}">'
        langlinks=" · ".join(f'<a href="{indexpath(l)}" hreflang="{l}" lang="{l}">{esc(v[0])}</a>' for l,v in LOCALES.items())
        entries="".join(f'<li><h2><a href="{locpath(k,lang)}">{esc(v[lang][0])}</a></h2><p>{esc(v[lang][1])}</p></li>' for k,v in data.items())
        desc=guides+" · Password & ID Wallet"
        htmltext=f'<!doctype html><html lang="{lang}" dir="{"rtl" if lang in ("ar","he") else "ltr"}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(desc)} | {esc(native)}</title><meta name="description" content="{esc(desc)}"><link rel="canonical" href="{BASE}{path}">{alternates}<link rel="stylesheet" href="/assets/style.css?v=5"><link rel="icon" href="/assets/app-icon.png"><style>main{{max-width:760px;margin:auto;padding:24px 20px;overflow-wrap:anywhere}}li{{margin-bottom:22px}}h2{{font-size:1.2rem}}.langlinks{{line-height:2}}</style></head><body><main><p><a href="{homepage(lang)}">{home}</a></p><h1>{esc(guides)}</h1><p class="langlinks">{langlinks}</p><ul>{entries}</ul><p><a href="https://apps.apple.com/app/id6793384013">{download}</a></p></main></body></html>'
        dest=root/path.strip("/")/"index.html";dest.parent.mkdir(parents=True,exist_ok=True);dest.write_text(htmltext,encoding="utf-8");paths.append(path)
    blog=root/"blog/index.html"
    text=blog.read_text()
    section='<section id="localized-guides"><div class="wrap"><h2>Practical guides</h2><p>'+" · ".join(f'<a href="{indexpath(l)}" hreflang="{l}">{esc(v[0])}</a>' for l,v in LOCALES.items())+"</p><ul>"+"".join(cards)+"</ul></div></section>"
    if '<section id="localized-guides">' in text:
        import re
        text=re.sub(r'<section id="localized-guides">.*?</section>',section,text,flags=re.S)
    else:
        assert "</body>" in text
        # Insert before existing footer to preserve its role.
        assert "<footer>" in text
        text=text.replace("<footer>", section+"<footer>",1)
    blog.write_text(text)
    sm=root/"sitemap.xml";xml=sm.read_text()
    ns={"s":"http://www.sitemaps.org/schemas/sitemap/0.9"}
    old={n.text for n in ET.fromstring(xml).findall("s:url/s:loc",ns)}
    extra=[f'  <url><loc>{BASE}{p}</loc><lastmod>{modified.get(p,"2026-12-29")}</lastmod></url>' for p in paths if BASE+p not in old]
    if extra: sm.write_text(xml.replace("</urlset>","\n"+"\n".join(extra)+"\n</urlset>"))
    return paths
if __name__=="__main__": print(len(generate(pathlib.Path(__file__).parent)))
