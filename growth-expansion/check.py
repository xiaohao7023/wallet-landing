"""Check exact cohort, canonical, localized data, links and privacy boundaries."""
import pathlib,subprocess,json,xml.etree.ElementTree as E,collections,hashlib
from urllib.parse import urlparse
from bs4 import BeautifulSoup
root=pathlib.Path(__file__).resolve().parent.parent
base='https://wallet.haoapps.tech'
def urls(xml):
    return [n.text for n in E.fromstring(xml).findall('.//{*}loc')]
old=set(urls(subprocess.check_output(['git','show','HEAD:sitemap.xml'],cwd=root)))
all_urls=urls((root/'sitemap.xml').read_bytes());current=set(all_urls);new=current-old
assert len(old)==686 and len(all_urls)==len(current)==1215 and len(new)==529 and old<=current
data=json.loads((root/'growth-guides.json').read_text())
before=json.loads(subprocess.check_output(['git','show','HEAD:growth-guides.json'],cwd=root))
assert all(data[k]==v for k,v in before.items()) and len(data)==38
locales=[k for k in next(iter(before.values())) if k not in ('source','related')]
newslugs=[k for k in data if k not in before]
assert len(locales)==len(newslugs)==23
titles=set();texts=set();hashes={}
def file_for(url):
    p=urlparse(url).path
    return root/(p.strip('/')+'/index.html') if p.endswith('/') and p!='/' else root/('index.html' if p=='/' else p.lstrip('/'))
for url in current:
    file=file_for(url);assert file.is_file(),url
    soup=BeautifulSoup(file.read_bytes(),'html.parser')
    canonical=soup.find('link',rel='canonical');assert canonical and canonical['href']==url,(url,canonical)
    for m in soup.find_all('meta',attrs={'name':'robots'}):assert 'noindex' not in m.get('content','').lower(),url
    if url not in new:continue
    p=urlparse(url).path.split('/')
    locale='en' if p[1]=='guides' else p[1];slug=p[-2]
    assert locale in locales and slug in newslugs
    item=data[slug][locale]
    assert soup.html['lang']==locale and soup.html['dir']==('rtl' if locale in ('ar','he') else 'ltr')
    assert soup.h1.get_text(strip=True)==item[0]
    assert soup.find('meta',attrs={'name':'description'})['content']==item[1]
    assert (locale,soup.title.get_text(strip=True)) not in titles
    titles.add((locale,soup.title.get_text(strip=True)))
    text=' '.join(soup.main.stripped_strings)
    assert text not in texts and all(x in text for x in item[3]) and item[4] in text and item[5] in text
    texts.add(text)
    assert len(soup.select('main ol li'))==3
    assert not soup.select('form,input,textarea,script,iframe'),url
    expected={l:base+('/' if l=='en' else '/'+l+'/')+'guides/'+slug+'/' for l in locales}
    expected['x-default']=expected['en']
    assert {a['hreflang']:a['href'] for a in soup.select('link[rel=alternate][hreflang]')}==expected,url
    for a in soup.select('a[href],link[href],img[src]'):
        ref=a.get('href') or a.get('src')
        if ref.startswith('/'):
            f=file_for(base+ref.split('?')[0])
            assert f.exists(),(url,ref)
    assert soup.select_one('a[href="https://apps.apple.com/app/id6793384013"]')
    hub=file_for(base+('/guides/' if locale=='en' else '/'+locale+'/guides/')).read_text()
    assert f'href="{urlparse(url).path}"' in hub
    hashes[url]=hashlib.sha256(file.read_bytes()).hexdigest()
assert len(hashes)==529
changed=set(subprocess.check_output(['git','diff','--name-only'],cwd=root).decode().splitlines())
allowed={'growth-guides.json','growth_guides.py','sitemap.xml','blog/index.html'}|{('guides/index.html' if l=='en' else l+'/guides/index.html') for l in locales}
assert changed<=allowed,(changed-allowed)
# Old link set must be contained in new blog so no existing discovery path disappears.
oldblog=BeautifulSoup(subprocess.check_output(['git','show','HEAD:blog/index.html'],cwd=root),'html.parser')
newblog=BeautifulSoup((root/'blog/index.html').read_bytes(),'html.parser')
assert {a['href'] for a in oldblog.select('a[href]')}<={a['href'] for a in newblog.select('a[href]')}
print('PASS 686 originals + 529 new = 1215 unique; all files/canonical/robots; 23 locale×23 topics; unique titles and bodies, exact hreflang, fields/steps/examples/app bounds, link targets and hubs; preserved old guide data and links; read-only pages.')
print('new-page hash manifest',hashlib.sha256(json.dumps(hashes,sort_keys=True).encode()).hexdigest())
