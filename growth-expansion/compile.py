"""Compile independently authored practical organization checklists, never overwrite existing guides."""
import json,pathlib,sys
root=pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root))
from growth_guides import LOCALES
base=root/'growth-expansion'
def rows(name,n):
    lines=[x.split('|') for x in (base/name).read_text().splitlines() if x.strip()]
    assert all(len(x)==n and all(y.strip() for y in x) for x in lines),(name,[len(x) for x in lines])
    return lines
topics=rows('topics.tsv',7)
assert len(topics)==23 and len({x[0] for x in topics})==23
templates={x[0]:x[1:] for x in rows('templates.tsv',8)}
assert set(templates)==set(LOCALES)
locale_rows={l:rows(l+'.tsv',4) for l in LOCALES if l!='en'}
assert all(len(v)==len(topics) for v in locale_rows.values())
target=root/'growth-guides.json'
data=json.loads(target.read_text())
expansion={}
links=json.loads((base/"related.json").read_text())
assert set(links)=={x[0] for x in topics}
for i,(slug,kind,related,title,fields,check,sample) in enumerate(topics):
    assert kind in ('doc','account','sub')
    assert (root/related.strip('/')/'index.html').exists(),related
    item={'related':related,'source':None,'lastmod':'2027-01-01','expansion':True,'related_guides':links[slug]}
    for lang in LOCALES:
        section,intro,record,review,doc,acct,sub=templates[lang]
        t,f,c,e=(title,fields,check,sample) if lang=='en' else locale_rows[lang][i]
        body=[record+': '+f+'.',c,review]
        item[lang]=[t,section+': '+f+'.',intro,body,e,{'doc':doc,'account':acct,'sub':sub}[kind]]
    expansion[slug]=item
# Remove only previously generated exact expansion cohort, verify originals untouched.
for slug in expansion:
    if slug in data:
        assert data[slug].get('expansion') is True, slug
        del data[slug]
assert len(data)==15
data.update(expansion)
target.write_text(json.dumps(data,ensure_ascii=False,indent=1)+'\n')
print(len(expansion),'distinct topics ×',len(LOCALES),'locales =',len(expansion)*len(LOCALES),'new records')
