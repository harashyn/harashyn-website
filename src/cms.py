"""Texts edited in Sanity. sync: python3 src/cms.py sync writes src/cms.json; seed: python3 src/cms.py seed writes studio/seed.json.
The build reads src/cms.json only, so it works offline. A text that is missing or empty in Sanity keeps the value from content.py."""
import html,json,pathlib,re,sys,urllib.error,urllib.parse,urllib.request
SRC=pathlib.Path(__file__).parent;FILE=SRC/'cms.json';ASSETS=SRC.parent/'docs'/'assets'
PROJECT='2or1gk71';DATASET='production';API=f'https://{PROJECT}.api.sanity.io/v2025-02-19/data/query/{DATASET}'
CDN=f'https://cdn.sanity.io/images/{PROJECT}/{DATASET}/'
PAIRS='[]{label,value}'
QUERY=f'''{{"cases":*[_type=="caseStudy"]|order(_id){{"id":_id,name,category,context,summary,"image":image.asset->url,imageAlt,metrics{PAIRS},metricsNote,headline,overview{PAIRS},challengeTitle,challenge,figures[]{{file,"image":image.asset->url,alt,caption}},decisionsTitle,decisions{PAIRS},seoTitle,seoDescription}},"recommendations":*[_id=="recommendations"][0].items[]{{person,quote,name,role,company,"photo":photo.asset->url,"logo":logo.asset->url}}}}'''
clean=lambda s:' '.join(s.split()) if isinstance(s,str) else ''
esc=lambda s:html.escape(clean(s))
raw=lambda s:html.unescape(s)

def apply(cases,quotes,seo,fig):
    """Puts the texts from cms.json over the ones in content.py. Returns the recommendations."""
    data=json.loads(FILE.read_text()) if FILE.exists() else {}
    new={d['id']:d for d in data.get('cases') or []}
    for c in cases:
        d=new.get(c['u'][:-5])
        if not d:continue
        def put(k,f):
            if esc(d.get(f)):c[k]=esc(d[f])
        def pairs(k,f):
            v=[(esc(x.get('label')),esc(x.get('value'))) for x in d.get(f) or []];v=[x for x in v if all(x)]
            if v:c[k]=v
        for k,f in [('n','name'),('cat','category'),('ctx','context'),('d','summary'),('alt','imageAlt'),('src','metricsNote'),('lead','headline'),('ch','challengeTitle'),('ah','decisionsTitle')]:put(k,f)
        for k,f in [('m','metrics'),('ov','overview'),('dec','decisions')]:pairs(k,f)
        if d.get('image'):c['img']=d['image']
        if any(clean(x) for x in d.get('challenge') or []):c['txt']=[esc(x) for x in d['challenge'] if clean(x)]
        figs=[x for x in d.get('figures') or [] if x.get('image') or re.fullmatch(r'[\w-]+\.webp',x.get('file') or '')]
        if figs and c['u']!='case-ai-decision.html':
            t=''.join(fig(x.get('image') or x['file'],esc(x.get('alt')),esc(x.get('caption'))) for x in figs)
            c['pics']=lambda ic,t=t,one=len(figs)==1:f'<div class="pics{" one" if one else ""}">{t}</div>'
        t,s=seo[c['u']];seo[c['u']]=(clean(d.get('seoTitle')) or t,clean(d.get('seoDescription')) or s)
    known={f'person-{i+1}':(q[3],f'<img class="face" src="assets/person-{i+1}.webp" alt="" loading="lazy">') for i,q in enumerate(quotes)}
    items=[x for x in data.get('recommendations') or [] if clean(x.get('quote')) and clean(x.get('name'))]
    if not items:return [(*q[:3],*known[f'person-{i+1}']) for i,q in enumerate(quotes)]
    out=[]
    for x in items:
        logo,face=known.get(x.get('person'),('',''))
        if x.get('logo'):logo=f'<img src="assets/{x["logo"]}" alt="{esc(x.get("company"))}">'
        elif not logo:logo=esc(x.get('company'))
        if x.get('photo'):face=f'<img class="face" src="assets/{x["photo"]}" alt="" loading="lazy">'
        elif not face:face='<span class="face" aria-hidden="true">'+esc(''.join(w[0] for w in clean(x['name']).split()[:2]))+'</span>'
        out.append((esc(clean(x['quote']).strip('“”"')),esc(x['name']),esc(x.get('role')),logo,face))
    return out

def image(url,width):
    """Copies a picture from Sanity into docs/assets, so visitors load it from our own domain."""
    if not url:return None
    if not url.startswith(CDN):raise ValueError('unexpected picture address: '+url)
    name='cms-'+re.sub(r'[^a-z0-9]','',url[len(CDN):].split('-')[0])[:16]+f'-{width}.webp'
    if not (ASSETS/name).exists():
        with urllib.request.urlopen(f'{url}?w={width}&fit=max&fm=webp&q=82',timeout=60) as r:b=r.read()
        if b[:4]!=b'RIFF' or b[8:12]!=b'WEBP':raise ValueError('not a WebP picture: '+url)
        (ASSETS/name).write_bytes(b)
    return name

def sync():
    try:
        with urllib.request.urlopen(API+'?'+urllib.parse.urlencode({'query':QUERY,'perspective':'published'}),timeout=60) as r:data=json.load(r)['result']
    except (urllib.error.URLError,TimeoutError) as e:print('::warning::Sanity did not answer, the site keeps its texts:',e);return
    data['recommendations']=data.get('recommendations') or []
    for c in data['cases']:
        c['image']=image(c['image'],1600)
        for f in c.get('figures') or []:f['image']=image(f['image'],1800)
    for x in data['recommendations']:x['photo']=image(x['photo'],320);x['logo']=image(x['logo'],480)
    text=json.dumps(data,ensure_ascii=False,indent=1,sort_keys=True)+'\n'
    for f in ASSETS.glob('cms-*.webp'):
        if f.name not in text:f.unlink()
    if not data['cases'] and not data['recommendations'] and not FILE.exists():print('Sanity is empty, nothing to do');return
    FILE.write_text(text);print(len(data['cases']),'cases,',len(data['recommendations']),'recommendations')

def seed():
    from content import CASES,QUOTES
    from seo import SEO
    P=lambda l:[{'_key':f'k{i+1}','_type':'pair','label':raw(a),'value':raw(b)} for i,(a,b) in enumerate(l)]
    docs=[]
    for c in CASES:
        d={'_id':c['u'][:-5],'_type':'caseStudy','name':raw(c['n']),'category':raw(c['cat']),'context':raw(c['ctx']),'summary':raw(c['d']),'coverFile':c['img'],'imageAlt':raw(c['alt']),'metrics':P(c['m']),'metricsNote':raw(c['src']),'headline':raw(c['lead']),'overview':P(c['ov']),'challengeTitle':raw(c['ch']),'challenge':[raw(x) for x in c['txt']],'decisionsTitle':raw(c['ah']),'decisions':P(c['dec']),'seoTitle':SEO[c['u']][0],'seoDescription':SEO[c['u']][1]}
        if c['u']!='case-ai-decision.html':
            f=re.findall(r'<img src="assets/([^"]+)" alt="([^"]*)" loading="lazy"><figcaption class="small">(.*?)</figcaption>',c['pics'](None))
            d['figures']=[{'_key':f'k{i+1}','_type':'figure','file':a,'alt':raw(b),'caption':raw(t)} for i,(a,b,t) in enumerate(f)]
        docs.append(d)
    names=['Zumasys','BlackRock','AndersenLab','Blue Trail Software','ITMOD']
    assert all(n in q[3] for n,q in zip(names,QUOTES)) and len(names)==len(QUOTES)
    docs.append({'_id':'recommendations','_type':'recommendations','items':[{'_key':f'k{i+1}','_type':'recommendation','person':f'person-{i+1}','quote':raw(a),'name':raw(b),'role':raw(c),'company':n} for i,((a,b,c,_),n) in enumerate(zip(QUOTES,names))]})
    (SRC.parent/'studio'/'seed.json').write_text(json.dumps(docs,ensure_ascii=False,indent=1)+'\n');print(len(docs),'documents')
if __name__=='__main__':{'sync':sync,'seed':seed}[sys.argv[1]]()
