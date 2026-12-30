"""Builds the static site: python3 src/build.py writes HTML, CSS and JS into docs/."""
import datetime,hashlib,json,re,html,pathlib
from content import *
from seo import SEO
import cms
from connect import connect
QUOTES=cms.apply(CASES,QUOTES,SEO,fig)
MENU=[(g,[(next((c['n'] for c in CASES if c['u']==u),t),u) for t,u in l]) for g,l in MENU]
SRC=pathlib.Path(__file__).parent;OUT=SRC.parent/'docs';ICONS=json.loads((SRC/'icons.json').read_text());LOGO=(SRC/'logo.svg').read_text()
# Web3Forms access key: public by design, it can only send mail to our own inbox. Empty: the form falls back to the visitor's email app.
FORM_KEY='09270cad-249e-4e16-a129-819d98f9afee'
# Google Analytics 4 measurement ID (G-...). Empty: no analytics code, no banner, and the Legal page says so.
GA_ID='G-XNMVPNQNVC'
# PostHog project key (phc_...) and region ('us' or 'eu'); Sentry DSN (https://...ingest...). Both are public by design. Empty: not loaded and not in the Legal text.
PH_KEY='phc_oSSDxFKLCd6nDRxeMX8JXZ7fc5BV2UsvRdrByvUU3jjD';PH_HOST='us'
SENTRY_DSN=''
GA_ATTR=(f' data-ga="{GA_ID}"' if GA_ID else '')+(f' data-ph="{PH_KEY}" data-ph-host="{PH_HOST}"' if PH_KEY else '')+(f' data-sentry="{SENTRY_DSN}"' if SENTRY_DSN else '')
if GA_ID:LEGAL=[(i,t,LEGAL_GA(i,x)) for i,t,x in LEGAL]
if PH_KEY or SENTRY_DSN:LEGAL=[(i,t,LEGAL_TOOLS(i,x,PH_KEY and PH_HOST,SENTRY_DSN)) for i,t,x in LEGAL]
if GA_ID:LEGAL=[(i,t,LEGAL_CONSENT(i,x)) for i,t,x in LEGAL]
CAL='https://cal.com/harashyn/1-1-consulting';FOLIO='https://sergio.harashyn.com/'
slug=lambda s:re.sub(r'[^a-z0-9]+','-',s.lower())
ic=lambda n,e='':f'<svg class="ic" aria-hidden="true"{e}><use href="#i-{n}"/></svg>'
def btn(t,h,c='',arrow=False):
    ext=' target="_blank" rel="noopener"' if h.startswith('http') else ''
    return f'<a class="btn {c}".strip() href="{h}"{ext}>{t}{ic("arrow-right") if arrow else ""}</a>'.replace('".strip()','"').replace(' "','"')
row=lambda *b,c='':f'<div class="row {c}">'.replace(' "','"')+''.join(b)+'</div>'
hl=lambda h,p='':f'<div class="hl"><h2>{h}</h2>{f"<p>{p}</p>" if p else ""}</div>'
sec=lambda body,c='',i='':f'<section{f" id={chr(34)}{i}{chr(34)}" if i else ""}{f" class={chr(34)}{c}{chr(34)}" if c else ""}><div class="wrap">{body}</div></section>'
tags=lambda a:'<ul class="tags">'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
card=lambda t,p,b='',icon='',extra='':f'<article class="card"><div class="body">{ic(icon) if icon else ""}<h3>{t}</h3><p>{p}</p>{extra}{b}</div></article>'
grid=lambda n,cards:f'<div class="g{n}">'+''.join(cards)+'</div>'
final=lambda h,p,*b:f'<section id="contact"><div class="wrap"><h2>{h}</h2><p>{p}</p>{row(*b)}</div></section>'
book=btn('Book a consultation','contact.html','dark')

def hero(crumb,h,p,buttons,vis=''):
    c='<nav class="crumb" aria-label="Breadcrumb"><a href="index.html">Home</a>'+''.join(f'<span aria-hidden="true">/</span>{f"<a href={chr(34)}{u}{chr(34)}>{t}</a>" if u else f"<span>{t}</span>"}' for t,u in crumb)+'</nav>'
    t=f'<div><h1>{h}</h1><p class="lead">{p}</p>{row(*buttons)}</div>'
    return f'<section class="ih"><div class="wrap">{c}'+(f'<div class="vis">{t}{vis}</div>' if vis else t)+'</div></section>'

def shot(k):
    alt={'partner':'Client portal in the workspace: a request to the AI agents and two tasks that wait for a decision','product':'Project timeline in the workspace: client projects, stages and a team over six weeks'}[k]
    return f'<div><img class="shot" src="assets/{k}-hero.webp" width="1664" height="1316" alt="{alt}. Sample data."><p class="small" style="margin-top:10px">Illustrative UI, sample data.</p></div>'

def promo(k,t,p,b,u,alt,ui='ui2',h=1057):
    return f'<article class="promo {k}"><div class="copy"><h3>{t}</h3><p>{p}</p>{btn(b,u,"dark")}</div><picture><source media="(min-width:1001px)" srcset="assets/{k}-wide3.webp" width="1840" height="897"><img src="assets/{k}-{ui}.webp" width="1205" height="{h}" alt="{alt}" loading="lazy"></picture></article>'

def capvis(k,first=False):
    alt={'agents':'Tools screen: a product agent and the apps it works with','management':'Workflow editor: an agent with its model, memory and tools','hq':'Headquarters dashboard: revenue, workflows, agents and errors','vault':'Vaults screen: knowledge, brand, skills and business vaults','content':'Content workspace: a brief for a 12-episode series','research':'Research Automation dashboard: usage and agent performance','integration':'Icons of business apps that can be connected'}[k]
    return f'<img class="cv" src="assets/cap-{k}.webp" width="1197" height="903" alt="{alt}. Concept, sample data."'+('' if first else ' loading="lazy"')+'>'

def factory():
    st=[('Trigger','Demo request form','CRM · New form submission','file-text'),('Agent','Researcher','Researches the account and contact.','search'),('Condition','Qualified and in territory?','Routes the lead for review.','git-branch'),('Agent','Booker','Prepares a meeting with the sales team, after human approval.','calendar-check')]
    return sec(f'''<div class="fac"><div><h2>Factories bring agents, tools and people together to drive outcomes.</h2><p>Connect AI agents, business tools and human approvals into repeatable workflows. Each factory is designed around a specific business objective.</p><button class="btn lt" id="run-flow">Run demo workflow</button><p class="small" id="flow-note" role="status">Illustrative inbound lead workflow. No external actions are performed.</p></div>
<div class="board"><header>{LOGO}<div><b>Pipeline Factory</b><span>Inbound leads, demo workflow</span></div><span class="state">Ready</span></header><ol>{''.join(f'<li><i>{ic(i)}</i><div><b>{t}</b><p>{k}. {p}</p></div><em></em></li>' for k,t,p,i in st)}</ol><div class="ask" hidden><p>Sample lead qualifies. Approve the proposed booking?</p><div class="row"><button class="btn lt" id="yes">Approve</button><button class="btn" id="no">Decline</button></div></div></div></div>''','dk','factories')

def capabilities(more=False):
    cs=''.join(f'<article class="capx">{capvis(c["v"])}<div class="t"><h3>{c["n"]}</h3><p>{c["d"]}</p><a href="{c["u"]}" aria-label="Explore {c["n"]}">Explore{ic("arrow-right")}</a></div></article>' for c in CAPS)
    bars=''.join(f'<i style="height:{h}%"></i>' for h in [27,25,29,38,45,52,58,64,71,75,81,88])
    return sec(hl('Product innovation for Best Minds.','A connected toolkit for managing agents, coordinating work and building repeatable business processes.')+f'<div class="caps6">{cs}</div><p class="small" style="margin-top:16px">Illustrative UI, sample data.</p>'+('' if more else f'<div class="eval"><div><h3>Continuous improvement, built in.</h3><p>Capture team feedback, evaluate agent quality, and refine workflows over time.</p><p class="small">Illustrative evaluation trend, not measured performance.</p></div><div role="img" aria-label="Illustrative bar chart: evaluation results improve over twelve weeks"><div class="bars">{bars}</div><div class="wk"><span>Week 1</span><span>Week 12</span></div></div></div>')+(row(btn('Explore the platform','platform.html'),c='mt') if more else ''),'alt','capabilities')

def solutions(more=False):
    return sec(hl('Start with your business goal.' if more else 'Choose the challenge.','Choose the challenge you want to solve. We will identify the right approach.' if more else 'We will identify the right approach.')+'<div>'+''.join(f'<a class="sol" href="{s["u"]}">{ic(s["i"])}<div><h3>{s["n"]}</h3><p>{s["d"]}</p></div>{ic("arrow-right")}</a>' for s in SOLUTIONS)+'</div>'+(row(btn('Explore all solutions','solutions.html'),c='mt') if more else ''),'','solutions')

def work(title='Measurable results',more=False):
    cs=''.join(f'''<article class="card" data-cat="{c['cat']}"><div class="cover"><img src="assets/{c['img']}" alt="{c['alt']}" loading="lazy"></div><div class="body"><p class="small">{c['cat']} · {c['ctx']}</p><h3>{c['n']}</h3><p>{c['d']}</p><dl class="facts">{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in c['m'][:2])}</dl><a class="btn" href="{c['u']}" aria-label="View case study: {c['n']}">View case study{ic('arrow-right')}</a></div></article>''' for c in CASES)
    chips=''.join(f'<button data-f="{f}" aria-pressed="{str(f=="All").lower()}">{f}</button>' for f in ['All','Enterprise','AI','Digital product'])
    return sec(hl(title,"Explore representative projects from the founder’s experience and current studio initiatives.")+f'<div class="chips" role="group" aria-label="Filter work">{chips}</div><div class="cards work" style="margin-top:0">{cs}</div><p class="small">Reported project outcomes. AI Studio screens show demo data. Cartier photo: Cartier.</p>'+(row(btn('View all case studies','work.html'),c='mt') if more else ''),'','work')

def process(steps,h='How we work.',p='A focused process from discovery through delivery and continuous improvement.'):
    return sec(hl(h,p)+'<ol class="track">'+''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a,b in steps)+'</ol>','alt','process')

def recs():
    q=''.join(f'<li>{f}<blockquote>“{a}”</blockquote><div class="who"><p><b>{b}</b><br><span class="small">{c}</span></p><span class="co">{d}</span></div></li>' for a,b,c,d,f in QUOTES)
    return sec(f'<div class="rh"><div><h2>Relationships built on results</h2><p class="small" style="margin-top:10px">Firsthand perspectives from the people behind the products and businesses we’ve helped shape.</p></div><div class="arr"><button id="rp" aria-label="Previous recommendation">{ic("arrow-left")}</button><button id="rn" aria-label="Next recommendation">{ic("arrow-right")}</button></div></div><ul class="rail" id="rail" tabindex="0" aria-label="Recommendations">{q}</ul>','','recs')

def pricing(more=False):
    return sec(hl('Work with us your way.','Choose the level of support that fits your goals, scope and stage.')+grid(3,[card(n,d,btn('Get started','contact.html#'+slug(n)),extra=f'<ul class="ticks">{"".join(f"<li>{x}</li>" for x in [r]+it)}</ul>') for n,d,r,it in PRICING])+(row(btn('Configure your subscription','pricing.html#calculator'),c='mt') if more else ''),'','pricing')

REEL='<div><div class="reel"><video controls muted playsinline preload="none" poster="assets/showreel-poster-2.jpg" src="assets/showreel-2.mp4" aria-label="Founder’s product design showreel"></video></div><p class="small" style="margin-top:10px">Founder’s product design showreel, 56 sec, silent.</p></div>'
def founder(b): return sec(f'<div class="founder">{REEL}<div><h2>Expertise meets execution.</h2><p>Harashyn &amp; Partners brings together product strategy, design and technology to help businesses navigate complexity and build with purpose.</p><p>Founded by Sergio Harashyn, a product designer with 15+ years of experience across digital products and enterprise systems.</p>{b}</div></div>','alt','company')

def audit():
    o=lambda a:''.join(f'<option>{x}</option>' for x in a)
    ck=''.join(f'<label class="ck"><input type="checkbox" name="assets" value="{v}">{t}</label>' for v,t in [('clients','Existing customers or leads'),('expertise','Industry expertise or services'),('tech','Product or technical team'),('distribution','Sales or distribution channels'),('capital','Budget for a joint pilot')])
    goals=''.join(f'<option value="{v}">{t}</option>' for v,t in [('revenue','Generate new revenue together'),('product','Launch a joint product'),('automation','Automate operations and reduce costs'),('clients','Win new customers'),('explore','Explore potential collaboration')])
    return sec(f'''<div class="ag"><div><h2>Let’s discover what we can build together.</h2><p>Tell us about your business. Get a tailored starting point for how your company and H&amp;P could collaborate, create value, and generate new revenue together.</p><ul class="ticks"><li>Find complementary capabilities</li><li>Identify joint offers and revenue models</li><li>Plan your first collaborative pilot</li></ul><p class="small">Instant preliminary assessment. No confidential information required.</p></div>
<div class="box"><div id="audit-input" class="ph-no-capture"><h3>Explore your opportunities</h3><p>Share a few details to receive a preliminary match.</p><form id="audit-form"><div class="two2"><label class="fl">Company name<input id="f-company" name="company" required maxlength="120" pattern=".*\\S.*" placeholder="Your company"></label><label class="fl">Website (optional)<input id="f-website" name="website" maxlength="180" placeholder="company.com"></label></div>
<label class="fl">Business type<select id="f-type" name="type" required><option value="">Select business type</option>{o(['Agency or consultancy','Software or SaaS','E-commerce or retail','Professional services','Enterprise or operations','Startup or founder','Other'])}</select></label>
<label class="fl">What does your company offer?<textarea id="f-offering" name="offering" maxlength="600" required placeholder="Products, services, customers, distribution channels"></textarea></label><fieldset><legend>What can you bring to a partnership?</legend>{ck}</fieldset>
<label class="fl">Primary partnership goal<select id="f-goal" name="goal" required><option value="">Select a goal</option>{goals}</select></label><label class="fl">Additional context (optional)<textarea id="f-context" name="context" maxlength="600" placeholder="Current challenges, desired markets, or ideas for cooperation"></textarea></label>
<button class="btn dark">Generate partnership audit</button><p class="small">Rules-based recommendations, made in your browser. Your website is not visited and nothing is sent. See our <a href="legal.html#privacy">Privacy Policy</a> and <a href="legal.html#ai">AI &amp; Audit Disclaimer</a>.</p></form></div><div id="audit-result" class="ph-no-capture" hidden aria-live="polite"></div></div></div>''','audit','audit')

NAV=[('Opportunity','opportunity.html'),('Platform','platform.html'),('Solutions','solutions.html'),('Case Study','work.html'),('Partnership Audit','partnership-audit.html'),('Company','company.html')]
PAGES={}
def typeset(h):
    """Typing rules for the whole site: no full stop after a one-sentence heading, and never a single word alone on the last line."""
    def head(m):
        t=re.sub(r'<[^>]+>','',m[3])
        return m[0] if m[2] and 'keep' in m[2] or not t.endswith('.') or re.search(r'[.?!]\s',t) else f'<{m[1]}{m[2]}>{m[3][:-1]}</{m[1]}>'
    h=re.sub(r'<(h[1-4])([^>]*)>(.*?)</\1>',head,h,flags=re.S)
    def pair(m):return m[0] if len(m[1])+len(m[2])>24 else f'{m[1]}\u00a0{m[2]}{m[3]}'
    return re.sub(r'([^\s<>"=]+) ([^\s<>"=]+)((?:</(?:a|b|span)>)*</(?:p|h[34]|figcaption|li|dd|blockquote)>)',pair,h)
# version tag on css/js links, so a phone never shows new pages with an old cached style file
VER=hashlib.md5(b''.join((SRC/f).read_bytes() for f in ['system.css','site.css','site.js','connect.css','connect.js','consent/vendor.js','consent/consent.js','consent/vendor.css','consent/consent.css'])).hexdigest()[:8]
SITE='https://harashyn.com/'
ORG={'@type':'Organization','@id':SITE+'#organization','name':'Harashyn & Partners','alternateName':'H&P','legalName':'Globalsoftinvest Inc.','url':SITE,'logo':SITE+'icon-512.png','email':'sergio@harashyn.com','description':SEO['index.html'][1],'founder':{'@id':SITE+'#founder'},'sameAs':['https://www.linkedin.com/in/harashyn','https://www.instagram.com/sergio.harashyn/']}
FOUNDER={'@type':'Person','@id':SITE+'#founder','name':'Sergio Harashyn','jobTitle':'Product Designer, Founder','image':SITE+'assets/sergio-harashyn.webp','url':FOLIO,'sameAs':['https://www.linkedin.com/in/harashyn']}
def schema(f,body):
    """Structured data for search engines: only facts that the page itself shows."""
    url=SITE+('' if f=='index.html' else f);g=[]
    if f=='index.html':g=[ORG,FOUNDER,{'@type':'WebSite','@id':SITE+'#website','url':SITE,'name':'Harashyn & Partners','inLanguage':'en','publisher':{'@id':SITE+'#organization'}}]
    elif f=='company.html':g=[ORG,FOUNDER]
    elif f in('ai-partner.html','product-design.html'):g=[{'@type':'Service','name':{'ai-partner.html':'AI Partner','product-design.html':'Product Design'}[f],'description':SEO[f][1],'url':url,'provider':{'@type':'Organization','@id':SITE+'#organization','name':'Harashyn & Partners','url':SITE}}]
    m=re.search(r'<nav class="crumb".*?</nav>',body,re.S)
    if m:
        c=re.findall(r'<a href="([^"]+)">(.*?)</a>|<span>(.*?)</span>',m[0])
        g.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':html.unescape(t or n),'item':url if n else SITE+('' if u=='index.html' else u)} for i,(u,t,n) in enumerate(c)]})
    return '<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@graph':g},ensure_ascii=False).replace('<','\\u003c')+'</script>' if g else ''
def page(f,body,active=''):
    title,desc=(html.escape(x) for x in SEO[f]);url=SITE+('' if f=='index.html' else f);lost=f=='404.html'

    nav=''.join(f'<a href="{u}"{" aria-current=page" if u==(active or f) else ""}>{t}</a>' for t,u in NAV)
    fold=lambda g,l,o='':f'<details{o}><summary>{g}</summary><div>'+''.join(f'<a href="{u}"'+(' target="_blank" rel="noopener"' if u.startswith('http') else ' class="ph-no-capture" data-cookie-settings role="button"' if u.endswith('#cookie-settings') else '')+f'>{t}</a>' for t,u in l)+'</div></details>'
    groups=''.join(fold(g,l,' open') for g,l in FOOT)
    menu=''.join(fold(g,l) for g,l in MENU)
    last=body.rfind('<section id="contact">');main,close=(body[:last],body[last:]) if last>0 else (body,'')
    b=f'''<a class="btn dark skip" href="#main">Skip to content</a>
<header class="bar"><div class="wrap"><a class="name logo" href="index.html" aria-label="Harashyn &amp; Partners, home">{LOGO}<span>Harashyn<small>&amp; Partners</small></span></a><button id="menu" aria-expanded="false" aria-controls="nav">Menu</button><nav class="pills" id="nav" aria-label="Main"><div class="flat">{nav}</div><div class="fold">{menu}</div><a class="cta wide-nav" href="contact.html">Book a consultation</a><a class="cta fold-nav" href="{CAL}" target="_blank" rel="noopener">Book a call</a></nav></div></header>
<main id="main"{' class="case"' if f.startswith('case-') else ''}>{main}</main>
{close}
<footer class="foot"{'' if close else ' style="padding-top:56px"'}><div class="wrap"><nav class="fg" aria-label="Footer">{groups}</nav><div class="miss"><div><h3>Our mission</h3><p>Help companies build intelligent products, bring people and AI together, and create meaningful business outcomes through responsible technology.</p></div><div><h3>Let’s work together</h3><a href="partnership-audit.html">Explore partnership opportunities</a><a href="contact.html">Start a conversation</a></div></div><div class="end"><a class="logo" href="index.html" aria-label="Harashyn &amp; Partners, home">{LOGO}</a><span class="small">© 2027 Sergio Harashyn</span></div></div></footer>
<script src="site.js?v={VER}"></script><script src="consent.js?v={VER}" defer></script></body></html>'''
    b=typeset(b)
    used=set(re.findall(r'#i-([\w-]+)"',b))|({'play','pause'} if 'class="stage"' in b else set())
    sy=''.join(f'<symbol id="i-{n}"{ICONS[n]}</symbol>' for n in sorted(used))
    PAGES[f]=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{title}</title><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{desc}">
{'<meta name="robots" content="noindex"><base href="/">' if lost else f'<link rel="canonical" href="{url}"><meta name="robots" content="index,follow,max-image-preview:large">'}<meta property="og:type" content="website"><meta property="og:site_name" content="Harashyn &amp; Partners"><meta property="og:locale" content="en_US"><meta property="og:url" content="{url}"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{SITE}share-2.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Harashyn &amp; Partners: Build intelligent businesses"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#faf9f5">{'' if lost else schema(f,body)}
<link rel="icon" href="favicon.ico?v=2" sizes="16x16 32x32 48x48"><link rel="icon" href="favicon-96.png?v=2" type="image/png" sizes="96x96"><link rel="icon" href="favicon.svg?v=2" type="image/svg+xml"><link rel="apple-touch-icon" href="apple-touch-icon.png?v=2"><link rel="manifest" href="site.webmanifest"><link rel="stylesheet" href="system.css?v={VER}"><link rel="stylesheet" href="site.css?v={VER}"></head><body id="top"{GA_ATTR}>
<svg width="0" height="0" style="position:absolute" aria-hidden="true">{sy}</svg>
{b}'''

# Home
node=lambda i,a,b:f'<li>{ic(i)}<b>{a}</b><span>{b}</span></li>'
stage=f'''<div class="stage" role="img" aria-label="Platform concept: a trigger, an AI agent, a human review and an action connected in one workflow; then AI Partner, Product Design and Automation in one platform"><div class="scene on"><h2>Connect your business.</h2><p>People, tools and AI agents in one workflow.</p><ol class="nodes">{node('file-text','Trigger','Customer request')}{node('bot','AI Agent','Research and qualify')}{node('user-round-check','Human review','Approve next step')}{node('calendar-check','Action','Prepare meeting')}</ol></div><div class="scene"><h2>One connected platform.</h2><p>Three ways in, one place to run them.</p><ul class="nodes three">{node('sparkles','AI Partner','Operate smarter')}{node('pen-tool','Product Design','Build new products')}{node('workflow','Automation','Scale workflows')}</ul></div></div><video class="clip" id="clip" muted loop playsinline preload="none" poster="assets/hero-film-1.jpg" src="assets/hero-film-2.mp4" aria-label="Platform concept preview"></video><div class="cap small"><p>Platform concept preview.<span class="wide"> Human approval stays in control.</span></p><button class="sq" id="play"></button></div>'''
home=f'''<section id="hero"><div class="wrap"><div class="say"><h1 class="keep">Build intelligent businesses.</h1><br class="mb"> <p>H&amp;P designs and deploys <span class="nwm">AI-powered</span> products, intelligent agents, and automated workflows that help businesses grow, operate smarter, and scale faster.</p></div><div class="under"><p><b class="nw">AI,\u00a0product\u00a0and\u00a0automation</b><br><span class="small">Founded by Sergio Harashyn</span></p>{row(btn('Book a call',CAL,'dark'),btn('Find partnership opportunities','partnership-audit.html'))}</div>{stage}</div></section>
<section id="brands"><div class="wrap"><h3>Selected clients</h3><ul class="logos">{''.join(f'<li role="img" aria-label="{n}" style="--x:{i%3*50}%;--y:{i//3*50}%"></li>' for i,n in enumerate(['Cartier','Google','Renault Group','Zumasys','Dacia','Blue Trail Software','Abbott','Richemont','SalesX']))}</ul></div></section>'''
home+=sec(hl('One AI Platform for your Business','We turn complex business challenges into competitive advantages through strategy, design, artificial intelligence, and technology.')+'<div class="promos">'+promo('partner','AI Partner','Connect the tools your business needs and automate workflows across your operations.','Explore Opportunities','ai-partner.html','Command center for a client project: a request to the AI agents and two tasks that wait for a decision. Sample data.')+promo('product','Build Your Product','Turn your idea into a market-ready digital product. From strategy and design to development and launch.','Build Your Product','product-design.html','Project workspace: open tasks, booked hours and a timeline of client projects. Sample data.')+'</div>','alt','opportunity')
home+=work(more=True)+recs().replace('<section','<section style="padding-top:0"')+solutions(True).replace('<section','<section style="padding-top:0"')+factory()+capabilities(True)+process(APPROACH)+pricing(True)+founder(btn('About us','company.html'))
home+=sec(f'<h2>Good to know.</h2><div class="acc faq">'+''.join(f'<details{" open" if not i else ""}><summary><b>{q}</b></summary><p>{a}</p></details>' for i,(q,a) in enumerate(FAQ))+f'<p style="padding:24px 2px 0">Have another question? <a href="contact.html">Get in touch</a></p></div>','','faq').replace('class="wrap"','class="wrap head"')
home+=audit()+final('Let’s build what’s next.','Tell us about your business and what you want to achieve. Let’s explore the right next step together.',book,btn('Pick a time',CAL))
page('index.html',home)

# Opportunity
b=hero([('Opportunity','')],'One AI Platform for your Business','We turn complex business challenges into competitive advantages through strategy, design, artificial intelligence, and technology.',[btn('Explore AI Partner','ai-partner.html','dark'),btn('Build a product','product-design.html')])
b+=sec(hl('Two ways to work with H&amp;P','Start with your business objective.')+'<div class="promos">'+promo('partner','AI Partner','Connect the tools your business needs and automate workflows across your operations.','Explore AI Partner','ai-partner.html','Command center for a client project: a request to the AI agents and two tasks that wait for a decision. Sample data.','ui3',1240)+promo('product','Build Your Product','Turn your idea into a market-ready digital product. From strategy and design to development and launch.','Explore Product Design','product-design.html','Project workspace with a timeline of client projects. Sample data.','ui3')+'</div>','alt')
b+=sec(hl('Find your opportunity','If you already have clients, products or capabilities, explore a collaboration.')+grid(2,[card('Partnership Audit','Get a preliminary list of complementary services and potential joint pilots.',btn('Start audit','partnership-audit.html'),'search'),card('Business Solutions','Identify the capabilities that match your current priorities.',btn('Explore solutions','solutions.html'),'target')]))
page('opportunity.html',b+final('Ready to explore?','Tell us what you want to achieve and let’s plan the next step.',book))

# AI Partner, Product Design
ai=btn('Discuss AI Partner','contact.html#ai-partner','dark')
b=hero([('Opportunity','opportunity.html'),('AI Partner','')],'Your intelligent business partner.','Connect the tools your business needs and automate workflows across your operations.',[ai,btn('Explore platform','platform.html')],shot('partner'))
b+=sec(hl('What we connect','An operating layer designed around your workflow, not a one-size-fits-all deployment.')+grid(3,[card('People','Human review, ownership, escalations and work assignment.',icon='users-round'),card('AI agents','Specialized agents for repeatable, bounded business tasks.',icon='bot'),card('Business tools','Integrations scoped around the tools and data your team already uses.',icon='cable')]),'alt')+factory()
b+=sec(hl('Choose your engagement','Start small, validate value, then expand.')+grid(3,[card('AI readiness audit','Map workflows, risk, data and success measures.',btn('Book discovery','contact.html#ai-partner')),card('Workflow pilot','Implement one defined, human-supervised workflow.',btn('Explore Factories','platform.html#factories')),card('Ongoing partnership','Support, review and improve a growing portfolio of workflows.',btn('Configure plan','pricing.html#calculator'))]))
page('ai-partner.html',b+final('Build an intelligent operating layer.','Start with a workflow that matters to your business.',ai),'opportunity.html')
pd='contact.html#product-development'
b=hero([('Opportunity','opportunity.html'),('Product Design','')],'Turn ambitious ideas into digital products.','From discovery and product strategy to UX, systems and implementation. Build around measurable user and business outcomes.',[btn('Discuss your product',pd,'dark'),btn('View case studies','work.html')],shot('product'))
b+=sec(hl('What we deliver','A flexible product development capability.')+grid(3,[card(*x[:2],icon=x[2]) for x in DELIVER]),'alt')
b+=work()+process([('Discover','Align stakeholders and validate the problem.'),('Design','Prototype, test and refine essential journeys.'),('Build','Implement the agreed scope with your team.'),('Optimize','Measure outcomes and iterate.')],'From concept to launch','A phased approach with clear milestones.')
page('product-design.html',b+final('Build your product.','Tell us what you want to launch.',btn('Discuss product development',pd,'dark')),'opportunity.html')

# Platform
b=hero([('AI Platform','')],'One connected workspace for intelligent business.','Coordinate agents, knowledge, workflows and human decisions in a single proposed operating environment.',[btn('Explore capabilities','#capabilities','dark'),btn('Discuss AI platform','contact.html#ai-partner')],shot('partner'))+factory()+capabilities()
page('platform.html',b+final('Start with one workflow.','Validate the right capability and build toward a connected operating system.',ai,btn('Explore pricing','pricing.html')))
for c in CAPS:
    b=hero([('AI Platform','platform.html'),(c['n'],'')],c['n'],c['long'],[btn('Discuss this capability','contact.html#ai-partner','dark'),btn('All capabilities','platform.html#capabilities')],f'<div>{capvis(c["v"],True)}<p class="small" style="margin-top:10px">Illustrative UI, sample data.</p></div>')
    b+=sec(hl('What this capability supports','Concept scope. Exact features depend on implementation.')+grid(3,[card('Core workflow',c['core'],icon='workflow'),card('Human oversight','Maintain clear ownership, review points and escalation rules.',icon='user-round-check'),card('Evaluation','Define expected outcomes and test quality with relevant examples.',icon='gauge')]),'alt')
    b+=sec(hl('First pilot','A practical starting point.')+f'<dl class="ov"><div><dt>Objective</dt><dd>{c["pilot"]}</dd></div><div><dt>Review</dt><dd>Determine data access, effort, constraints, success criteria and rollout plan.</dd></div></dl>').replace('class="wrap"','class="wrap case" style="padding-block:0"')
    page(c['u'],b+final('Explore this capability together.','We can define the right integration or workflow for your business.',book),'platform.html')

# Solutions
b=hero([('Solutions','')],'Start with your business goal.','Choose the outcome you need and explore an approach built around the specific challenge.',[btn('Find partnership opportunities','partnership-audit.html','dark'),btn('Book a consultation','contact.html')])+solutions().replace('<section','<section style="padding-top:0"')
b+=sec(hl('Related services')+grid(3,[card('AI Partner','Intelligent agents and business workflow automation.',btn('Explore AI Partner','ai-partner.html'),'bot'),card('Product Design','Product strategy, design and delivery.',btn('Explore Product Design','product-design.html'),'pen-tool'),card('Content &amp; research','Repeatable workflows that support creative and knowledge work.',btn('Explore capabilities','platform.html#capabilities'),'book-open')]),'alt','automation')
page('solutions.html',b+final('Ready to explore?','Tell us what you want to achieve and let’s plan the next step.',book))
for s in SOLUTIONS:
    u='contact.html#'+slug(s['to']);a=s['steps']
    vis='<ol class="sf">'+''.join(f'<li>{ic(i)}{t}</li>' for t,i in zip(a,['search','pen-tool','circle-check']))+'</ol>'
    b=hero([('Solutions','solutions.html'),(s['n'],'')],s['n'],s['long'],[btn('Discuss this solution',u,'dark'),btn('All solutions','solutions.html')],vis)
    b+=process(list(zip(a,['Understand the current situation, users and constraints.','Create a focused plan and validate the most important assumptions.','Deliver an agreed increment and define evaluation criteria.'])),'Approach','We tailor scope to your goals, existing systems and capacity.').replace('class="track"','class="track" style="grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr))"')
    b+=sec(hl('How we can collaborate','Choose the engagement that fits your stage.')+grid(3,[card('Consulting','Focused guidance and a proposed solution.',btn('Explore pricing','pricing.html')),card('Pilot project','A defined scope with milestones and agreed deliverables.',btn('Discuss a pilot','contact.html#custom-project')),card('Subscription','Ongoing improvement and delivery capacity.',btn('Configure a subscription','pricing.html#calculator'))]))
    page(s['u'],b+final('Let’s explore the right next step.',s['long'],btn('Book a consultation',u,'dark')),'solutions.html')

# Work and cases
b=hero([('Work','')],'Measurable results','Representative projects from the founder’s experience and current studio initiatives. Explore the problem, design approach and evidence for each case.',[btn('Explore services','opportunity.html','dark')])+work('Selected work').replace('<section','<section style="padding-top:0"')
page('work.html',b+recs()+final('Have a similar challenge?','Let’s explore how the experience can inform your project.',book))
for i,c in enumerate(CASES):
    n=CASES[(i+1)%len(CASES)];nums=''.join(f'<div><dt>{a}</dt><dd>{v}</dd></div>' for a,v in c['m'])
    b=f'''<section class="cs chero"><div class="wrap"><a class="back" href="work.html">{ic('arrow-left')}All case studies</a><h1>{c['n']}</h1><div class="intro"><p class="lead">{c['lead']}</p>{row(btn('Discuss a similar project',pd,'dark'),btn('Full case study',FOLIO+c['full'],arrow=True))}</div><img class="hero-img" src="assets/{c['img']}" alt="{c['alt']}"><dl class="cn {'three' if len(c['m'])==3 else 'pair2'}">{nums}</dl><p class="small note">{c['src']}</p></div></section>'''
    b+=f'<section class="cs tint"><div class="wrap"><div class="ch"><h2>Project overview</h2></div><dl class="ov">'+''.join(f'<div><dt>{a}</dt><dd>{v}</dd></div>' for a,v in c['ov'])+'</dl></div></section>'
    b+=f'<section class="cs"><div class="wrap"><div class="ch"><h2>{c["ch"]}</h2></div><div class="txt">{"".join(f"<p>{x}</p>" for x in c["txt"])}</div></div></section>'
    b+=f'<section class="cs tint"><div class="wrap"><div class="ch"><h2>Design exploration</h2></div>{c["pics"](ic)}</div></section>'
    b+=f'<section class="cs"><div class="wrap"><div class="ch"><h2>{c["ah"]}</h2></div><ol class="dec">'+''.join(f'<li><span>{k+1}</span><h3>{a}</h3><div><p>{v}</p></div></li>' for k,(a,v) in enumerate(c['dec']))+f'</ol><div class="next"><a class="btn" href="work.html">All work</a><a class="btn" href="{n["u"]}">Next: {n["n"]}{ic("arrow-right")}</a></div></div></section>'
    page(c['u'],b+final('Explore a similar opportunity.','Tell us about your product or workflow challenge.',btn('Discuss your project',pd,'dark')),'work.html')

# Pricing
rate=lambda t,i:f'<label class="ck rate"><input type="checkbox" id="m{i}" value="{t}">{t}</label>'
b=hero([('Pricing','')],'Choose how we work together.','Advisory, ongoing support or a scoped project. Choose the right level of collaboration for your business.',[btn('Configure a subscription','#calculator','dark'),btn('Book a consultation','contact.html')])+pricing().replace('<section','<section style="padding-top:0"')
b+=sec(hl('Build your subscription','Choose the services you need. We will come back with scope and terms.')+f'''<div class="calc"><form class="box ph-no-capture" id="calc"><h3>Configure your monthly engagement</h3><p>Every subscription includes recurring delivery capacity, a prioritized backlog and continuous improvement.</p><fieldset style="grid-template-columns:minmax(0,1fr);gap:0"><legend>Add services</legend>{''.join(rate(t,i) for i,t in enumerate(MODULES))}</fieldset><button class="btn dark" style="justify-self:start;margin-top:22px">Request a proposal</button></form><div class="total"><h3>Your subscription</h3><p>Monthly engagement</p><ul class="ticks" id="mods" aria-live="polite"><li>No services selected yet</li></ul><p class="small">Fees, capacity, scope, taxes and third-party costs are confirmed in an agreement.</p></div></div>''','alt','calculator')
b+=sec(hl('What happens next?','Before making a commitment, agree on scope, priorities and delivery.')+'<ol class="track">'+''.join(f'<li><h3>{a}</h3><p>{v}</p></li>' for a,v in [('Discovery','Clarify the business need.'),('Scope','Choose modules and capacity.'),('Proposal','Confirm cost and commercial terms.'),('Start','Agree milestones and kickoff.')])+'</ol>','','process')
page('pricing.html',b+final('Get a tailored proposal.','Actual scope and terms are agreed directly with you.',book))

# Audit, company
b=hero([('Partnership Audit','')],'Find ways to build and earn together.','Explore complementary capabilities and potential commercial models based on your company’s offering, resources, and goals.',[btn('Start your audit','#audit','dark'),btn('Explore opportunity','opportunity.html')])+audit()
b+=sec(hl('From insight to action','The audit is a starting point for a joint conversation.')+grid(3,[card('White-label delivery','Complement existing client relationships and delivery capabilities.',icon='package'),card('Joint products','Validate a shared product or packaged service opportunity.',icon='blocks'),card('Co-selling','Agree on referrals, shared customer profiles and commercial terms.',icon='arrow-right-left')]))
page('partnership-audit.html',b+final('Discuss your collaboration.','Review the audit together and define a practical first pilot.',btn('Discuss partnership','contact.html#partnership-audit','dark')))
b=hero([('Company','')],'Expertise meets execution.','Harashyn &amp; Partners combines product strategy, experience design and technology to support AI adoption and the development of intelligent businesses.',[btn('Explore our work','work.html','dark'),btn('Book a consultation','contact.html')],REEL)
b+=sec(f'<img class="portrait" src="assets/sergio-harashyn.webp" width="1212" height="1281" alt="Sergio Harashyn, founder of Harashyn &amp; Partners" loading="lazy"><div><h2>Founded by Sergio Harashyn.</h2><p class="lead">A product designer with 15+ years of experience across digital products and enterprise systems. H&amp;P brings together product strategy, design and technology to help businesses navigate complexity and build with purpose.</p>{row(btn("Founder’s portfolio",FOLIO,arrow=True),btn("LinkedIn","https://www.linkedin.com/in/harashyn/"),c="mt")}</div>','alt','founder').replace('class="wrap"','class="wrap person"')
b+=process(APPROACH).replace('class="alt"','class="alt" style="padding-top:0"')+sec(hl('Our commitments','Principles that guide our work.')+grid(3,[card('Human-centered','Design tools and workflows that support people and clear decisions.',icon='heart'),card('Outcome-oriented','Agree on measurable goals and evaluation criteria.',icon='target'),card('Responsible technology','Define data access, oversight and review before implementation.',icon='shield-check')]))+recs()
page('company.html',b+final('Let’s find the right opportunity.','Start with a practical business challenge.',book,btn('Partnership Audit','partnership-audit.html')))

# Contact
opts=''.join(f'<option>{x}</option>' for x in ['AI Partner','AI Services','Product Development','Business Automation','Launch a new product','Automate your operations','Integrate AI','Scale your business','Consulting','Subscription','Custom project','Partnership Audit','Other'])
b=hero([('Contact','')],'Let’s build what’s next.','Tell us about your business and what you want to achieve.',[btn('Pick a time in the calendar',CAL,'dark'),btn('sergio@harashyn.com','mailto:sergio@harashyn.com')])
b+=sec(f'''<div class="ag"><div><h2>What to expect.</h2><p>We’ll explore your business objectives, clarify the challenges and discuss possible next steps.</p><ul class="ticks"><li>Initial discovery<br><span class="small" style="font-weight:400">Clarify objectives, existing workflows and key constraints.</span></li><li>Possible next steps<br><span class="small" style="font-weight:400">Identify an appropriate audit, advisory engagement or pilot proposal.</span></li></ul>{btn('Start Partnership Audit','partnership-audit.html')}</div>
<div class="box"><div><h3>Book a consultation</h3><p>Tell us what you need. Your request goes straight to our inbox.</p><form id="lead" class="ph-no-capture" data-key="{FORM_KEY}"><div class="trap" aria-hidden="true"><label>Leave this empty<input name="website" tabindex="-1" autocomplete="off"></label></div><div class="two2"><label class="fl">Name<input id="l-name" name="name" autocomplete="name" required placeholder="Your name"></label><label class="fl">Work email<input id="l-email" name="email" type="email" autocomplete="email" required placeholder="you@company.com"></label></div><label class="fl">Company<input id="l-company" name="company" autocomplete="organization" placeholder="Company name"></label><label class="fl">Interested in<select id="l-interest" name="interest"><option value="">Select an option</option>{opts}</select></label><label class="fl">What would you like to achieve?<textarea id="l-message" name="message" required placeholder="Tell us about your goals and context"></textarea></label><button class="btn dark">Send request</button><p class="small" id="lead-status" role="status"></p><p class="small">We use your details only to answer your request. See our <a href="legal.html#privacy">Privacy Policy</a> and <a href="legal.html#terms">Terms of Service</a>.</p></form></div>
<div id="lead-sent" class="ph-no-capture" hidden><h3 tabindex="-1">Your request is sent.</h3><p>Thank you. We will reply to <b id="lead-to"></b>. You can also pick a time for a call now.</p><div class="row" style="margin-top:16px">{btn('Pick a time in the calendar',CAL,'dark')}</div></div>
<div id="lead-done" class="ph-no-capture" hidden><h3 tabindex="-1">Your request was not sent.</h3><p>Something went wrong on the way, but your text is safe. Open it in your email app, or copy it and write to sergio@harashyn.com.</p><textarea id="lead-text" readonly aria-label="Request text"></textarea><div class="row" style="margin-top:16px"><a class="btn dark" id="lead-mail" href="mailto:sergio@harashyn.com">Open in email</a><button class="btn" id="lead-copy">Copy text</button><button class="btn" id="lead-edit">Edit</button></div><p class="small" id="lead-note" role="status" style="margin-top:10px"></p></div></div></div>''','alt')
b+=sec(hl('Not sure where to start?')+grid(2,[card('Explore services','See the two main ways to work with H&amp;P.',btn('Opportunity','opportunity.html')),card('Explore partnership','Discover potential collaboration models.',btn('Partnership Audit','partnership-audit.html'))]))
page('contact.html',b)

# Legal, site map
b=hero([('Legal &amp; Trust','')],'Legal &amp; Trust','Policies and disclosures for this website. Updated '+('December 30' if GA_ID else 'December 28')+', 2026.',[])
b+=sec('<div class="lg"><nav aria-label="Legal">'+''.join(f'<a href="#{i}">{t}</a>' for i,t,_ in LEGAL)+'</nav><div>'+''.join(f'<section id="{i}"><h2>{t}</h2>{x}</section>' for i,t,x in LEGAL)+'</div></div>').replace('<section>','<section style="padding-top:0">',1)
page('legal.html',b)
sm=[('Core pages',[('Home','index.html'),('Opportunity','opportunity.html'),('AI Partner','ai-partner.html'),('Product Design','product-design.html'),('Company','company.html'),('Pricing','pricing.html'),('Partnership Audit','partnership-audit.html'),('Contact','contact.html')]),('AI Platform',[('Platform overview','platform.html'),('Factories','platform.html#factories')]+[(c['n'],c['u']) for c in CAPS]),('Solutions',[('Solutions overview','solutions.html')]+[(s['n'],s['u']) for s in SOLUTIONS]),('Selected work',[('Case study catalog','work.html')]+[(c['n'],c['u']) for c in CASES]),('Legal &amp; trust',[(t,'legal.html#'+i) for i,t,_ in LEGAL])]
b=hero([('Site map','')],'Explore the website.','All pages and key flows.',[])+sec(grid(3,[f'<article class="card"><div class="body"><h2>{g}</h2><ul class="ticks">'+''.join(f'<li><a href="{u}">{t}</a></li>' for t,u in l)+'</ul></div></article>' for g,l in sm])).replace('<section>','<section style="padding-top:0">')
page('sitemap.html',b)

# Page not found
page('404.html',hero([],'This page does not exist','It may have moved. Start again from the home page or tell us what you were looking for.',[btn('Go to the home page','index.html','dark'),btn('Explore services','opportunity.html'),btn('Contact us','contact.html')]).replace('</a></nav>','</a></nav>',1))

# Link page for social profiles: harashyn.com/connect
PAGES['connect.html']=connect(*SEO['connect.html'],LOGO,GA_ATTR,VER,SITE)

def size(p):
    b=p.read_bytes();k=b[12:16]
    if k==b'VP8X':return 1+int.from_bytes(b[24:27],'little'),1+int.from_bytes(b[27:30],'little')
    if k==b'VP8L':v=int.from_bytes(b[21:25],'little');return (v&0x3fff)+1,(v>>14&0x3fff)+1
    return int.from_bytes(b[26:28],'little')&0x3fff,int.from_bytes(b[28:30],'little')&0x3fff
def sized(m):
    if 'width=' in m[0]:return m[0]
    w,h=size(OUT/m[1]);return m[0][:-1]+f' width="{w}" height="{h}">'
PAGES={f:re.sub(r'<img [^>]*?src="(assets/[^"]+\.webp)"[^>]*>',sized,h) for f,h in PAGES.items()}
# date of the last real change of each page, for the sitemap
bare=lambda h:re.sub(r'\?v=\w+','',h);old=dict(re.findall(r'<loc>'+SITE+r'([^<]*)</loc><lastmod>([^<]*)',(OUT/'sitemap.xml').read_text()));today=datetime.date.today().isoformat()
MOD={f:old.get({'index.html':'','connect.html':'connect'}.get(f,f),today) if (OUT/f).exists() and bare((OUT/f).read_text())==bare(h) else today for f,h in PAGES.items()}
for f,h in PAGES.items():(OUT/f).write_text(h)
for f in ['consent.js','consent.css']:(OUT/f).write_text((SRC/'consent'/f.replace('consent','vendor')).read_text().rstrip()+'\n'+(SRC/'consent'/f).read_text())
for f in ['system.css','site.css','site.js','connect.css','connect.js']:(OUT/f).write_text((SRC/f).read_text())
for f in (SRC/'icons').iterdir():(OUT/f.name).write_bytes(f.read_bytes())
(OUT/'site.webmanifest').write_text(json.dumps({'name':'Harashyn & Partners','short_name':'Harashyn','start_url':'/','display':'browser','background_color':'#faf9f5','theme_color':'#faf9f5','icons':[{'src':f'icon-{n}.png','sizes':f'{n}x{n}','type':'image/png'} for n in (192,512)]}))
(OUT/'CNAME').write_text('harashyn.com\n');(OUT/'.nojekyll').write_text('')
# docs/design-system/ is built in the design system repository, see README; the build only lists it in the sitemap
DS='2026-12-30'
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>https://harashyn.com/{"" if f=="index.html" else "connect" if f=="connect.html" else f}</loc><lastmod>{MOD[f]}</lastmod></url>' for f in PAGES if f!='404.html')+f'<url><loc>https://harashyn.com/design-system/</loc><lastmod>{DS}</lastmod></url>'+'</urlset>')
(OUT/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: https://harashyn.com/sitemap.xml\n')
ids={f:set(re.findall(r'\bid="([^"]+)"',h)) for f,h in PAGES.items()};bad=0
for f,h in PAGES.items():
    for u in re.findall(r'(?:href|src)="([^"]+)"',h):
        if u.startswith(('http','mailto')) or u.startswith('#i-'):continue
        if u=='/':continue
        p,_,a=u.partition('#');p=p.split('?')[0] or f
        if not (OUT/p).exists() or (a and p in ids and a not in ids[p] and p!='contact.html'):print('broken',f,u);bad+=1
print(len(PAGES),'pages,',bad,'broken links')
for i,(lo,hi) in enumerate([(12,60),(110,160)]):
    v=[x[i] for x in SEO.values()]
    for f,x in SEO.items():
        if not lo<=len(x[i])<=hi or v.count(x[i])>1:print('SEO: check',('title','description')[i],f,len(x[i]))
