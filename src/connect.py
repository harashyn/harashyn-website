"""The link page harashyn.com/connect: one card per destination. Its markup and styles stand apart from the rest of the site.
Every link has a short id: it is the name of its analytics event, connect_<id>. Keep an id when you change an address, or its history breaks."""
import html
CAL='https://cal.com/harashyn/1-1-consulting'
# id, title, text, button, address, picture
MAIN=[
('product','Build Your Product','From idea to launch','Explore Opportunities','product-design.html'),
('partner','AI Partner','AI agents, connected tools<br>and automated businesses','Explore AI opportunities','ai-partner.html'),
('sola','Explore human potential','Neuroscience and human<br>state research','Discover SOLA Method','https://solamethod.com/'),
]
# id, client, text, result, address. The Cartier name is in the picture
CASES=[
('cartier','Cartier','AR Try-On<br>Experience','+21% Assisted sales','case-ar-commerce.html'),
('castle','Castle Funds','Navigate complex portfolios,<br>and financial data','+32% Faster review','https://www.behance.net/gallery/199507/Castle-Funds'),
('auto','Automotive Partners','AI Car Management<br>Platform','−60% Design rework','https://www.behance.net/gallery/199821/Dacia-Car-Management'),
]
STROKE='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="%s"/></svg>'
FILL='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="%s"/></svg>'
SOCIAL=[
('website','Website','index.html',STROKE%'M12 2.500a9.500 9.500 0 1 0 0 19 9.500 9.500 0 0 0 0-19zM2.500 12h19M12 2.500c2.600 2.700 3.900 5.900 3.900 9.500s-1.300 6.800-3.900 9.500c-2.600-2.700-3.900-5.900-3.900-9.500S9.400 5.200 12 2.500z'),
('linkedin','LinkedIn','https://www.linkedin.com/in/harashyn',FILL%'M5.2 8.6h3.6V20H5.2zM7 3a2.1 2.1 0 1 1 0 4.2A2.1 2.1 0 0 1 7 3zM11 8.6h3.4v1.6c.5-.9 1.7-1.9 3.4-1.9 3.6 0 4.2 2.4 4.2 5.4V20h-3.6v-5.6c0-1.3 0-3-1.9-3s-2.1 1.4-2.1 2.9V20H11z'),
('instagram','Instagram','https://www.instagram.com/sergio.harashyn/',FILL%'M12 0C8.74 0 8.333.015 7.053.072 5.775.132 4.905.333 4.14.63c-.789.306-1.459.717-2.126 1.384S.935 3.35.63 4.14C.333 4.905.131 5.775.072 7.053.012 8.333 0 8.74 0 12s.015 3.667.072 4.947c.06 1.277.261 2.148.558 2.913.306.788.717 1.459 1.384 2.126.667.666 1.336 1.079 2.126 1.384.766.296 1.636.499 2.913.558C8.333 23.988 8.74 24 12 24s3.667-.015 4.947-.072c1.277-.06 2.148-.262 2.913-.558.788-.306 1.459-.718 2.126-1.384.666-.667 1.079-1.335 1.384-2.126.296-.765.499-1.636.558-2.913.06-1.28.072-1.687.072-4.947s-.015-3.667-.072-4.947c-.06-1.277-.262-2.149-.558-2.913-.306-.789-.718-1.459-1.384-2.126C21.319 1.347 20.651.935 19.86.63c-.765-.297-1.636-.499-2.913-.558C15.667.012 15.26 0 12 0zm0 2.16c3.203 0 3.585.016 4.85.071 1.17.055 1.805.249 2.227.415.562.217.96.477 1.382.896.419.42.679.819.896 1.381.164.422.36 1.057.413 2.227.057 1.266.07 1.646.07 4.85s-.015 3.585-.074 4.85c-.061 1.17-.256 1.805-.421 2.227-.224.562-.479.96-.899 1.382-.419.419-.824.679-1.38.896-.42.164-1.065.36-2.235.413-1.274.057-1.649.07-4.859.07-3.211 0-3.586-.015-4.859-.074-1.171-.061-1.816-.256-2.236-.421-.569-.224-.96-.479-1.379-.899-.421-.419-.69-.824-.9-1.38-.165-.42-.359-1.065-.42-2.235-.045-1.26-.061-1.649-.061-4.844 0-3.196.016-3.586.061-4.861.061-1.17.255-1.814.42-2.234.21-.57.479-.96.9-1.381.419-.419.81-.689 1.379-.898.42-.166 1.051-.361 2.221-.421 1.275-.045 1.65-.06 4.859-.06l.045.03zm0 3.678c-3.405 0-6.162 2.76-6.162 6.162 0 3.405 2.76 6.162 6.162 6.162 3.405 0 6.162-2.76 6.162-6.162 0-3.405-2.76-6.162-6.162-6.162zM12 16c-2.21 0-4-1.79-4-4s1.79-4 4-4 4 1.79 4 4-1.79 4-4 4zm7.846-10.405c0 .795-.646 1.44-1.44 1.44-.795 0-1.44-.646-1.44-1.44 0-.794.646-1.439 1.44-1.439.793-.001 1.44.645 1.44 1.439z'),
('behance','Behance','https://www.behance.net/harashyn',FILL%'M16.969 16.927a2.561 2.561 0 0 0 1.901.677 2.501 2.501 0 0 0 1.531-.475c.362-.235.636-.584.779-.99h2.585a5.091 5.091 0 0 1-1.9 2.896 5.292 5.292 0 0 1-3.091.88 5.839 5.839 0 0 1-2.284-.433 4.871 4.871 0 0 1-1.723-1.211 5.657 5.657 0 0 1-1.08-1.874 7.057 7.057 0 0 1-.383-2.393c-.005-.8.129-1.595.396-2.349a5.313 5.313 0 0 1 5.088-3.604 4.87 4.87 0 0 1 2.376.563c.661.362 1.231.87 1.668 1.485a6.2 6.2 0 0 1 .943 2.133c.194.821.263 1.666.205 2.508h-7.699c-.063.79.184 1.574.688 2.187ZM6.947 4.084a8.065 8.065 0 0 1 1.928.198 4.29 4.29 0 0 1 1.49.638c.418.303.748.711.958 1.182.241.579.357 1.203.341 1.83a3.506 3.506 0 0 1-.506 1.961 3.726 3.726 0 0 1-1.503 1.287 3.588 3.588 0 0 1 2.027 1.437c.464.747.697 1.615.67 2.494a4.593 4.593 0 0 1-.423 2.032 3.945 3.945 0 0 1-1.163 1.413 5.114 5.114 0 0 1-1.683.807 7.135 7.135 0 0 1-1.928.259H0V4.084h6.947Zm-.235 12.9c.308.004.616-.029.916-.099a2.18 2.18 0 0 0 .766-.332c.228-.158.411-.371.534-.619.142-.317.208-.663.191-1.009a2.08 2.08 0 0 0-.642-1.715 2.618 2.618 0 0 0-1.696-.505h-3.54v4.279h3.471Zm13.635-5.967a2.13 2.13 0 0 0-1.654-.619 2.336 2.336 0 0 0-1.163.259 2.474 2.474 0 0 0-.738.62 2.359 2.359 0 0 0-.396.792c-.074.239-.12.485-.137.734h4.769a3.239 3.239 0 0 0-.679-1.785l-.002-.001Zm-13.813-.648a2.254 2.254 0 0 0 1.423-.433c.399-.355.607-.88.56-1.413a1.916 1.916 0 0 0-.178-.891 1.298 1.298 0 0 0-.495-.533 1.851 1.851 0 0 0-.711-.274 3.966 3.966 0 0 0-.835-.073H3.241v3.631h3.293v-.014ZM21.62 5.122h-5.976v1.527h5.976V5.122Z'),
('telegram','Telegram','https://t.me/sergioharashyn',FILL%'M21.9 3.6 18.8 19.4c-.2 1.1-.9 1.4-1.8.9l-4.9-3.6-2.4 2.3c-.3.3-.5.5-1 .5l.4-5 9.1-8.2c.4-.4-.1-.6-.6-.2L6.300 13.100l-4.800-1.500c-1.100-.3-1.100-1 .2-1.500L20.500 2.400c.9-.3 1.700.2 1.400 1.200z'),
('email','Email','mailto:sergio@harashyn.com',STROKE%'M3.500 5h17A1.500 1.500 0 0 1 22 6.500v11a1.500 1.500 0 0 1-1.500 1.500h-17A1.500 1.500 0 0 1 2 17.500v-11A1.500 1.500 0 0 1 3.500 5zM2.500 6.500 12 13.500l9.500-7'),
]
def go(i,u,c,body,label=''):
    ext=' target="_blank" rel="noopener"' if u.startswith('http') else ''
    return f'<a class="{c}" href="{u}" data-link="{i}"{ext}{f" aria-label={chr(34)}{label}{chr(34)}" if label else ""}>{body}</a>'
pic=lambda i,lazy='':f'<img src="assets/connect-{i}.webp" width="1476" height="464" alt=""{lazy}>'
def connect(title,desc,logo,attrs,ver,site):
    t,d=html.escape(title),html.escape(desc)
    main=''.join(go(i,u,'card',f'{pic(i)}<span class="copy"><b>{h}</b><span>{p}</span><em>{b}</em></span>') for i,h,p,b,u in MAIN)
    cases=''.join('<li>'+go('case_'+i,u,f'card case {i}',f'{pic(i," loading=lazy")}<span class="copy"><b>{h}</b><span>{p}</span></span><em>{m}</em>')+'</li>' for i,h,p,m,u in CASES)
    soc=''.join('<li>'+go(i,u,'',s,n)+'</li>' for i,n,u,s in SOCIAL)
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>{t}</title><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{d}">
<link rel="canonical" href="{site}connect"><meta name="robots" content="index,follow,max-image-preview:large"><meta property="og:type" content="profile"><meta property="og:site_name" content="Harashyn &amp; Partners"><meta property="og:url" content="{site}connect"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:image" content="{site}share-2.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#faf9f5">
<link rel="icon" href="favicon.ico?v=2" sizes="16x16 32x32 48x48"><link rel="icon" href="favicon.svg?v=2" type="image/svg+xml"><link rel="apple-touch-icon" href="apple-touch-icon.png?v=2"><link rel="preload" href="assets/inter.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="connect.css?v={ver}"></head><body{attrs}>
<main><a class="logo" href="index.html" data-link="logo" aria-label="Harashyn &amp; Partners, home">{logo}</a>
<header><p>Sergio Harashyn</p><h1>Human &amp; Artificial Intelligence</h1><p class="lead">Exploring human potential, building intelligent products and designing the future.</p></header>
<nav class="stack" aria-label="Main links">{main}{go('call',CAL,'card plain','<span class="copy"><b>Let’s talk</b><span>Ideas, opportunities and<br>meaningful collaborations.</span></span><em>Book a Call</em>')}</nav>
<section><h2>Case Study</h2><ul class="rail" tabindex="0" aria-label="Case studies">{cases}</ul>{go('audit','partnership-audit.html','card plain','<span class="copy"><b>Discover new opportunities</b><span>Find out how AI can<br>transform your business</span></span><em>Get a Free AI Audit</em>')}</section>
<section class="follow"><h2>Follow Me</h2><ul>{soc}</ul></section>
<footer><a href="legal.html#privacy">Privacy Policy</a><a class="ph-no-capture" href="legal.html#cookie-settings" data-cookie-settings role="button">Cookie Settings</a></footer></main>
<script src="connect.js?v={ver}"></script><script src="consent.js?v={ver}" defer></script></body></html>'''
